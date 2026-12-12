"""Merge executed Core results with archived Mongo evidence; never imply a fresh server run."""
import argparse
import collections
import decimal
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SET_OPERATORS = {'$setUnion', '$setIntersection', '$setDifference'}


def equivalent(left, right, unordered=False):
    """Retain BSON types; ignore only the documented representation differences."""
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        if left.keys() != right.keys():
            return False
        if set(left) == {'$numberDecimal'}:
            a, b = decimal.Decimal(left['$numberDecimal']), decimal.Decimal(right['$numberDecimal'])
            return a == b or a.is_nan() and b.is_nan()
        if set(left) == {'$numberDouble'}:
            a, b = float(left['$numberDouble']), float(right['$numberDouble'])
            return (a == b or math.isnan(a) and math.isnan(b) or
                    math.isfinite(a) and math.isfinite(b) and abs(a-b) <= 4*math.ulp(b))
        return all(equivalent(left[k], right[k], unordered and k == 'v') for k in left)
    if isinstance(left, list):
        if len(left) != len(right):
            return False
        if unordered:
            remaining = list(right)
            for item in left:
                for i, candidate in enumerate(remaining):
                    if equivalent(item, candidate):
                        remaining.pop(i)
                        break
                else:
                    return False
            return True
        return all(equivalent(a, b) for a, b in zip(left, right))
    return left == right


def classify(case):
    actual, expected = case['srotax'], case.get('mongo')
    if expected is None:
        return 'NOT_COMPARABLE_EXPRESSION', 'NOT_COMPARED'
    # Accepted exception: preserve runtime short-circuiting for this exact recorded case.
    if (case.get('id') == 'mongodb-9-boundary-cases.json:14'
            and case.get('operator') == '$cond'
            and case.get('expression') == {'$cond': [1, 'yes', {'$divide': [1, 0]}]}
            and case.get('input') == {}
            and actual.get('present') is True
            and json.loads(actual.get('bson', '{}')) == {'v': 'yes'}
            and expected.get('code') == 2
            and expected.get('message', '').endswith("can't $divide by zero")):
        return 'DIFFERENCE', 'IGNORED_DIFFERENCE'
    if 'error' in actual and 'error' in expected:
        return 'BOTH_REJECTED', 'MATCH'
    if actual == expected:
        return 'EXACT_MATCH', 'MATCH'
    if 'bson' in actual and 'bson' in expected and actual.get('present') == expected.get('present'):
        a, b = json.loads(actual['bson']), json.loads(expected['bson'])
        raw = 'FIELD_ORDER_DIFFERENCE' if a == b else 'DIFFERENCE'
        return raw, 'IGNORED_DIFFERENCE' if equivalent(a, b, case['operator'] in SET_OPERATORS) else 'ACTIONABLE_DIFFERENCE'
    if case['operator'] in {'$tsSecond', '$tsIncrement'}:
        return 'DIFFERENCE', 'OUT_OF_SCOPE'
    return 'DIFFERENCE', 'ACTIONABLE_DIFFERENCE'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine-report', type=Path, required=True)
    parser.add_argument('--engine-root', type=Path, required=True)
    parser.add_argument('--catalog', type=Path, required=True)
    parser.add_argument('--date', required=True, help='Date of the verified engine run, YYYY-MM-DD')
    args = parser.parse_args()
    destination = ROOT/'verification/all-operator-behavior.json'
    archive = ROOT/'verification/archive/all-operator-behavior-2026-10-25.json'
    if not archive.exists():
        old = json.loads(destination.read_text())
        if old.get('executionDate') != '2026-10-25':
            raise ValueError('Expected the original MongoDB run before creating its archive')
        archive.parent.mkdir(parents=True, exist_ok=True)
        archive.write_bytes(destination.read_bytes())
    original = json.loads(archive.read_text())
    executed = json.loads(args.engine_report.read_text())
    reference = {c['id']: c for c in original['cases']}
    if len(executed['cases']) != len(reference) or {c['id'] for c in executed['cases']} != set(reference):
        raise ValueError('Case IDs changed; obtain MongoDB evidence for changed cases first')
    for key in ['timezone', 'locale']:
        if original[key] != executed[key]:
            raise ValueError(f'Incompatible {key}')
    rows = []
    for current in executed['cases']:
        old = reference[current['id']]
        for key in ['operator', 'expression', 'input']:
            if old[key] != current[key]:
                raise ValueError(f"Changed {key}: {current['id']}")
        row = {k: v for k, v in current.items() if k != 'status'}
        if 'mongo' in old:
            row['mongo'] = old['mongo']
        row['status'], row['actionableStatus'] = classify(row)
        if row['status'] == 'BOTH_REJECTED':
            a, b = row['srotax'], row['mongo']
            row['errorParity'] = ('CODE_MESSAGE_MATCH' if a.get('code') == b.get('code') and
                                 a.get('message') == b.get('message', '').split('caused by :: ')[-1]
                                 else 'NOT_ESTABLISHED')
        rows.append(row)
    catalog = json.loads(args.catalog.read_text())
    if {x['name'] for x in catalog['engineOperators']} != {c['operator'] for c in rows}:
        raise ValueError('Catalog and report operator coverage differ')
    digest = hashlib.sha256()
    files = [args.engine_root/'pom.xml', *sorted((args.engine_root/'src/main').rglob('*'))]
    for path in files:
        if path.is_file():
            digest.update(path.relative_to(args.engine_root).as_posix().encode()+b'\0'+path.read_bytes()+b'\0')
    report = {k: v for k, v in original.items() if k not in ['cases', 'engineSourceSha256', 'executionDate']}
    report.update({
        'executionDate': args.date, 'engineVersion': '0.1.7-SNAPSHOT',
        'mongoExecutionDate': original['executionDate'], 'comparisonMode': 'CURRENT_ENGINE_VS_RECORDED_MONGO',
        'engineSourceSha256': digest.hexdigest(),
        'engineSourceHashMethod': 'SHA-256 of pom.xml then sorted src/main files: relative POSIX path, NUL, bytes, NUL',
        'engineReportSha256': hashlib.sha256(args.engine_report.read_bytes()).hexdigest(),
        'mongoReference': {'path': archive.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(archive.read_bytes()).hexdigest(),
                           'engineSourceSha256': original['engineSourceSha256']},
        'actionablePolicy': 'Ignore object field order, set-result ordering, decimal scale alone, and at most four ULPs of finite double variation. Also ignore the explicitly accepted constant-division-in-unused-branch $cond case mongodb-9-boundary-cases.json:14, preserving Java short-circuit behavior. Exclude $tsSecond/$tsIncrement mismatches as OUT_OF_SCOPE: BSON timestamp operators are outside supported business-pipeline scope. Retain other numeric types, presence and acceptance differences. Both rejected is equivalent for broad counts; inspect errorParity separately.',
        'summary': dict(collections.Counter(c['status'] for c in rows)),
        'actionableSummary': dict(collections.Counter(c['actionableStatus'] for c in rows)),
        'actionableOperators': len({c['operator'] for c in rows if c['actionableStatus'] == 'ACTIONABLE_DIFFERENCE'}),
        'cases': rows,
    })
    destination.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n')
    (ROOT/'reference/operator-catalog.json').write_bytes(args.catalog.read_bytes())
    print(report['summary'], report['actionableSummary'], 'actionable operators', report['actionableOperators'])


if __name__ == '__main__':
    main()
