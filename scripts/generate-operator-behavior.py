"""Generate engineer-facing operator pages from executed cases. Mongo sections are removable."""
import argparse,json,collections
from operator_prose import parameter_description, syntax as operator_syntax
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--report',type=Path,required=True);p.add_argument('--without-mongo',action='store_true');a=p.parse_args()
report=json.loads(a.report.read_text());catalog=json.loads((root/'reference/operator-catalog.json').read_text())
visual={x['value'] for x in catalog['expressions']};by=collections.defaultdict(list)
for c in report['cases']:by[c['operator']].append(c)
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def cell(x):return str(x).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('|','&#124;').replace('\n',' ')
def plain(v):
 if isinstance(v,list):return [plain(x) for x in v]
 if isinstance(v,dict):
  if len(v)==1:
   tag=next(iter(v))
   if tag in ['$numberInt','$numberLong']:return int(v[tag])
   if tag == '$numberDecimal':return v
   if tag == '$numberDouble':
    try:return float(v[tag])
    except ValueError:return v[tag]
  return {k:plain(x) for k,x in v.items()}
 return v
def describe(v):
 if 'error' in v:return 'Error'+(' '+str(v['code']) if 'code' in v else '')+' — '+v.get('message',v['error'])[:180]
 if not v.get('present'):return 'Missing (field omitted)'
 raw=json.loads(v['bson'])['v']
 if isinstance(raw,dict) and len(raw)==1:
  tag=next(iter(raw));types={'$numberInt':'int32','$numberLong':'int64','$numberDouble':'double','$numberDecimal':'decimal128','$date':'date','$timestamp':'timestamp','$oid':'ObjectId','$undefined':'undefined'}
  if tag in types:return str(raw[tag])+' ('+types[tag]+')'
 return compact(plain(raw))
def code(value):return ['```json',json.dumps(value,indent=2,ensure_ascii=False),'```']
def result(v):return cell(describe(v))
index=['# Operator behavior reference','',f"**{len(by)} registered expression operators**, documented from {report['caseCount']:,} executed cases.",'','[Read the coverage and testing methodology](operator-parity.md).', '', 'Each page separates SrotaX behavior from an optional MongoDB comparison section. The input tables are concrete regression cases, not a claim that every possible combination has been tested.','', '| Operator | Purpose | Cases |','| --- | --- | --- |']
for d in catalog['engineOperators']:
 op=d['name'];slug=op[1:];cases=by[op];baseline=next(c for c in cases if c['kind']=='baseline')
 index.append(f"| [{op}](operators/{slug}.md) | {cell(d['description'])} | {len(cases)} |")
 lines=[f'# {op}', '', '## Definition', '', d['description'].replace('Mongo 6 numeric format tokens','supported numeric format tokens').replace('Mongo-style','JSON-style'), '', f"**Expression operator** · {d['category']} · Studio Visual: {'available' if op in visual else 'not exposed'}. Studio validates the complete expression separately.", '', '## Syntax', '', '```text', operator_syntax(d), '```', '', 'Replace angle-bracket placeholders with expressions or values.']
 syntax=d['argumentSyntax']
 if syntax=='SINGLE':
  lines+=['',parameter_description(op,d['operands'][0]), '', 'The value goes directly after the operator name; do not add an `input` wrapper.']
 else:
  lines+=['','Optional parameters may be omitted.','','## Parameters','','| Parameter | Required | Description |','| --- | --- | --- |']
  for arg in d['operands']:
   requirement='Yes' if arg['required'] else 'No'
   if d['maxArguments']<0:requirement='See argument count below'
   if op=='$dateFromParts' and arg['name'] in ['year','isoWeekYear']:requirement='One year form'
   lines.append(f"| `{arg['name']}` | {requirement} | {parameter_description(op,arg)} |")
  if syntax=='POSITIONAL':
   lines+=['',f"Arguments are positional: keep the order shown. Supply {d['minArguments']} or more arguments." if d['maxArguments']<0 else f"Arguments are positional: keep the order shown. The authoring signature accepts {d['minArguments']}–{d['maxArguments']} arguments."]
 if op=='$zip':lines+=['','The `inputs` option must be a literal array of input expressions; a field-path string in its place is rejected with code 34461. Full computed-input and custom `defaults` behavior is not verified for the registered implementation.']
 if op=='$topN':lines+=['','Null/missing input or count returns null. Zero count returns an empty array. Omitted `sortBy` defaults to ascending order. These rules describe the tested Core expression form.']
 if op in {'$reverseArray','$arrayToObject'}:lines+=['','An argument list must contain exactly one expression (code 16020 otherwise). Use `[[]]` or `{ "$literal": [] }` to supply an empty array value; bare `[]` supplies no arguments.']
 if op=='$ifNull':lines+=['','At least two positional arguments are required (code 1257300 otherwise). Evaluation stops at the first non-null/non-missing value; the final argument is the fallback.']
 if op=='$toBool':lines+=['','A positional argument list must contain exactly one expression (code 50723 otherwise). An empty array value supplied through `$literal` is truthy; a bare empty argument list is invalid.']
 if op in ['$sum','$avg','$min','$max']:
  lines+=['','A single array-valued expression is also supported, for example `{"'+op+'": "$items"}`. With multiple operands, array arguments are not recursively flattened.']
 if op=='$split':lines+=['','Null/missing input or delimiter returns null in the recorded cases. Non-null operands must be strings, and the delimiter is literal, not a regular expression.']
 if op in {'$indexOfBytes','$objectToArray'}:lines+=['','Null/missing input returns null in the recorded cases. This does not certify all optional arguments or error behavior.']
 if op in {'$replaceOne','$replaceAll'}:lines+=['','Required options `input`, `find`, and `replacement` must be present, even when an operand evaluates to null. Omitted options fail with codes 51749, 51748, and 51747 respectively; unknown options fail with 51750. Validation precedes operand evaluation. A present null/missing field value still returns null for the tested inputs.']
 if op in {'$tsSecond','$tsIncrement'}:lines+=['','**Out of scope for supported business pipelines.** These operators remain registered, but BSON timestamp semantics are not a supported compatibility contract. Their eight recorded mismatches are excluded from actionable totals, not fixed. Ordinary business dates use Java Date/Instant. Runtime and Studio availability are unchanged.']
 if op=='$cond':lines+=['','**Accepted optimizer difference:** for `{"$cond":[1,"yes",{"$divide":[1,0]}]}`, Core returns `"yes"` by short-circuiting. Recorded MongoDB 9.0.4 fails during optimization with code 2. This specific case is intentionally excluded from actionable counts; runtime behavior is unchanged. Other conditional differences remain actionable.']
 if op=='$range':lines+=['','Start, end and step must be numeric values exactly representable as int32; fractional and out-of-range operands are rejected. Integral numeric values of other widths are accepted. Results contain int32 elements, with an exclusive end. Step defaults to 1 and must be nonzero. Iteration avoids int32 wraparound.']
 if op=='$range':
  lines+=['','**Resource limit:** very large ranges can exhaust engine memory. Bound range sizes before execution; an extreme-endpoint probe exhausted the test JVM and is excluded from the bounded tables below.']
 if op=='$convert':
  lines+=['','Supported `to` target names: `array`, `object`, `bool`, `double`, `string`, `date`, `int`, `long`, `decimal`. Array/object conversion parses a JSON string with the matching root. `onError` supplies a conversion-failure fallback; `onNull` supplies a null/missing fallback. Native ObjectId and UUID authoring remain outside the supported SrotaX scope.']
  lines+=['','## Supported values','','`to` accepts a **numeric BSON type code or a string type name**. Names are case-sensitive: use `"int"` or `"string"`, not `"INT"` or `"STRING"`.','','| String target | Numeric code | Result |','| --- | ---: | --- |','| `"double"` | `1` | Floating-point number |','| `"string"` | `2` | String |','| `"object"` | `3` | Object parsed from a JSON object string, existing object inputs are rejected |','| `"array"` | `4` | Array parsed from a JSON array string, existing array inputs are rejected |','| `"bool"` | `8` | Boolean |','| `"date"` | `9` | Date |','| `"int"` | `16` | Signed 32-bit integer |','| `"long"` | `18` | Signed 64-bit integer |','| `"decimal"` | `19` | Decimal number |','','Core additionally implements `"objectId"` / `7`, but native ObjectId authoring is outside SrotaX product scope. UUID is not a supported target.','','For example, these first two expressions both convert `"42"` to an integer; the third converts `42` to a string:',*code({'$convert':{'input':'42','to':'int'}}),'',*code({'$convert':{'input':'42','to':16}}),'',*code({'$convert':{'input':42,'to':'string'}}),'','With a non-null input, an unsupported string target throws unless `onError` is supplied. Unsupported numeric codes throw before `onError` is evaluated. A null input returns `onNull` (or null) before checking the target; a null target with non-null input returns null.']

 if any(x['name']=='unit' for x in d['operands']):
  lines+=['','## Supported values','','`unit`: `"year"`, `"quarter"`, `"month"`, `"week"`, `"day"`, `"hour"`, `"minute"`, `"second"`, `"millisecond"`. Names are case-sensitive. An omitted timezone defaults to UTC for these named date operators. Where supported, `startOfWeek` defaults to Sunday and accepts full weekday names or three-letter abbreviations, case-insensitively.']
 if op in ['$regexFind','$regexFindAll','$regexMatch']:
  lines+=['','## Supported values','','`options` accepts any combination of `i` (case-insensitive), `m` (multiline anchors), `s` (dot matches newlines), and `x` (ignore pattern whitespace/comments). Omit it or use `""` for no flags. Patterns use Java regular-expression behavior.']
 if op in ['$median','$percentile']:
  lines+=['','## Supported values','','`method` must be the literal `"approximate"`. See the results below for the engine’s numeric behavior.']
 if op=='$function':
  lines+=['','Ordinary JavaScript Number results become Java Double/BSON double, including whole numbers, NaN, infinities and negative zero. Conversion applies recursively inside arrays and plain objects while preserving strings, booleans and null. Results are copied before the JavaScript context closes. BigInt, callable results and special objects are explicitly unsupported; cyclic or more than 100-level nested results fail. The recorded scalar numeric case matches MongoDB; nested/special-value coverage is Java regression evidence, not a fresh Mongo certification. The recorded numeric-body case now matches: `body: "12"` returns double 12.0.']
  lines+=['','## Supported values','','`lang` must be `"js"` (case-insensitive). `body` is a literal JavaScript function definition (including named functions and arrows) or a single expression, such as `"12"` or `"1 + 2"`. Syntax is parsed without execution; a function is invoked directly and an expression is wrapped in a function returning its value. Bare statement bodies such as `"return 12;"` and multiple statements are unsupported. Runtime failures are not retried under another interpretation. `args` is evaluated once and must resolve to an array: literal arrays, field references and computed arrays are accepted. Nested lists/maps are copied into JavaScript arrays/objects without enabling host access or mutating the input document. Null, missing and non-array argument results are rejected. The engine applies a two-second execution timeout.']
 if op in ['$dateToString','$dateFromString']:
  tokens=['%Y','%m','%d','%H','%M','%S','%L','%j','%G','%V','%u','%z','%%']
  if op=='$dateToString':tokens+=['%w','%U','%Z']
  lines+=['','## Supported values','','Supported `format` tokens: '+', '.join('`'+t+'`' for t in tokens)+'. Unsupported tokens raise an error. For example, `%Y-%m-%d` represents year-month-day.']
 lines+=['','## Behavior','','The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.']
 if op in '$log $atan2 $exp $ln $log10 $sqrt $sin $cos $tan $asin $acos $atan $sinh $cosh $tanh $asinh $acosh $atanh $degreesToRadians $radiansToDegrees'.split():
  lines+=['','Null/missing numeric operands return null. Finite decimal operands use decimal arithmetic and retain Decimal128-compatible results; nondecimal operands use the double calculation path. For binary operators, either decimal operand selects decimal calculation. Special values and all extreme exponents remain outside full parity certification. See [the mathematical fix batch](../operator-parity.md#further-mathematical-operators-61-fixes).']
 if op in ['$regexFind', '$regexFindAll']:
  lines+=['','Null/missing input or pattern returns '+('null' if op=='$regexFind' else 'an empty array')+'. Null/missing options act as omitted options. Required arguments and invalid types, flags and patterns remain validated. Java regex is not full MongoDB PCRE compatibility.']
  if op=='$regexFindAll':lines+=['','Empty matches advance by a Unicode code point. The search stops once the previous match exhausts the input, but empty input is searched once. For `"abc"` with an empty pattern, the returned indexes are 0, 1 and 2.']
 if op in ['$setUnion', '$setDifference']:
  lines+=['','Tested null/missing operands return null; valid arrays retain set equality behavior. Set-result ordering remains excluded from actionable parity counts.']
 if op in ['$bitAnd', '$bitOr', '$bitXor']:
  lines+=['','Accepts int32/int64 operands only; decimal/double inputs fail with code 14. Null/missing operands return null. Results stay int32 unless an operand is int64. Empty arguments return '+('int32 -1' if op=='$bitAnd' else 'int32 0')+'.']
 if op in ['$strcasecmp', '$toLower', '$toUpper', '$substr', '$substrBytes', '$substrCP']:
  lines+=['','Tested numeric and date inputs are converted to strings. Null/missing becomes an empty string; boolean and container inputs remain rejected. Full locale/collation and numeric-format edge parity is not certified.']
  if op=='$strcasecmp':lines+=['','The comparison result is exactly -1, 0 or 1.']
  if op in ['$substr', '$substrBytes']:lines+=['','Uses UTF-8 byte positions. Negative start fails; negative length selects the remaining bytes. A range that splits a UTF-8 character fails. `$substr` is the byte-based alias.']
  if op=='$substrCP':lines+=['','Uses Unicode code-point positions. Start and length must be nonnegative, exactly representable int32 values; fractional or out-of-range values fail.']
 if op=='$dateFromParts':
  lines+=['','Mixing calendar year/month/day names with ISO week-year/week/day names fails with code 40489 before evaluating argument values. Null/missing mixed arguments do not bypass this validation.']
 if op in '$year $month $dayOfMonth $hour $minute $second $millisecond $dayOfWeek $dayOfYear $week $isoDayOfWeek $isoWeek $isoWeekYear'.split():
  lines+=['','Defaults to UTC independently of the host timezone/locale. Core also accepts `{date: <expression>, timezone: <expression>}`. A null/missing date, or a timezone expression that resolves to null/missing, returns null. Strings and numbers are not implicitly converted to dates; use `$toDate` explicitly.']
  if op=='$week':lines+=['','Sunday starts a week; days before the first Sunday are week zero.']
  if op=='$isoWeekYear':lines+=['','Returns the ISO week-based year as int64 in the recorded reference cases.']
 if op in ['$dateAdd', '$dateSubtract', '$dateDiff', '$dateTrunc', '$dateToParts']:
  lines+=['','Omitted required argument names and unknown options fail before value evaluation. Supplied null/missing values follow the results below. Date operands must already be supported date values; use `$toDate` for strings.']
  if op=='$dateTrunc':lines+=['','`startOfWeek` affects week truncation only; null/missing `startOfWeek` does not nullify a non-week truncation.']
  if op=='$dateToParts':lines+=['','An explicitly null/missing `iso8601` expression returns null. Omitting the option selects calendar parts.']
 if op in ['$setField', '$unsetField']:
  lines+=['','The field name must be a constant string expression. A document field-path reference such as `"$probe"` is rejected with code 4161108 before input evaluation. Use `{"$literal":"$price"}` to name a field literally `$price`. Null/missing input returns null.']
 if op=='$toString':
  lines+=['','Tested arrays and objects convert to compact JSON strings. An empty argument list is invalid; to supply an empty array value, use a field reference or `$literal`.']
 if op=='$toDate':
  lines+=['','The recorded MongoDB 9.0.4 contract rejects int32 input with code 241; int64 millisecond input remains supported. Numeric widths are preserved during BSON unwrapping.']
 if op=='$convert':
  lines+=['','Fractional numeric target codes fail with code 9 before `onError`. For string-to-int/long conversion, optional `base` selects radix 2–36; `"ff"` with base 16 becomes 255. Tested array/object-to-string conversion produces compact JSON. Document-to-binary conversion supports the target object `{"type":"binData","subtype":0}` and preserves BSON numeric types; other binary modes remain outside the verified subset. Int32-to-date fails under the recorded 9.0.4 contract, while int64 milliseconds remain supported.']
 if d['category'].lower().find('date')>=0:
  lines+=['','Date cases use JVM timezone `America/Toronto` and locale `en-IN`. Updated date extraction and named date operators default to UTC unless an explicit timezone is supplied.']
 primary=d['operands'][0]['name']
 summary=[c for c in cases if c['kind'] in ['null','missing','decimal','numeric string','text','boolean','typed date','empty array','numeric array','object'] and c['operand'].split('[')[0]==primary]
 if summary:
  lines+=['','For the `'+primary+'` argument:','','| Input case | Supplied value | Result |','| --- | --- | --- |']
  for c in summary:lines.append('| '+cell(c['kind'])+' | '+('Field absent' if c['kind']=='missing' else cell(compact(c['input'].get('probe',c['expression'][op]))))+' | '+result(c['srotax'])+' |')
 lines+=['','### Argument handling','','| Invocation | Result |','| --- | --- |']
 for c in cases:
  if c['kind'] in ['empty arguments','unknown option']:lines.append('| '+cell(compact(c['expression']))+' | '+result(c['srotax'])+' |')
 lines+=['','## Examples' ,'', 'Expression:',*code(baseline['expression']),'','Input document:',*code(baseline['input']),'', '**Observed SrotaX result:** '+result(baseline['srotax'])+'.']
 if 'error' in baseline['srotax']:
  lines+=['','This baseline is rejected by the engine. Registration does not imply this combination works.']
 lines+=['','## Detailed input cases','','<details markdown="1">','<summary>Expand the complete argument-by-argument test matrix</summary>','','','Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.','']
 groups=collections.defaultdict(list)
 for c in cases:
  if c['kind'] not in ['baseline','boundary example','empty arguments','unknown option']:groups[c['operand']].append(c)
 for operand,rows in groups.items():
  lines+=['**Argument: `'+operand+'`**','','| Input case | Supplied value | SrotaX result |','| --- | --- | --- |']
  for c in rows:
   if c['kind']=='omitted named argument':supplied='Argument removed'
   elif 'missing' in c['kind']:supplied='Field absent'
   elif 'probe' in c['input']:supplied=compact(c['input']['probe'])
   else:
    argname=operand.split('[')[0];args=c['expression'][op]
    supplied=compact(args.get(argname)) if isinstance(args,dict) else compact(args)
   lines.append('| '+cell(c['kind'])+' | '+cell(supplied)+' | '+result(c['srotax'])+' |')
  lines.append('')
 lines+=['','</details>']
 extra=[c for c in cases if c['kind']=='boundary example']
 if extra:
  lines+=['','## Additional boundary examples','','<details markdown="1">','<summary>Show '+str(len(extra))+' tested examples</summary>','']
  for c in extra:lines+=['Expression:',*code(c['expression']),'','Input:',*code(c['input']),'','**SrotaX:** '+result(c['srotax'])+'.','']
  lines+=['</details>']
 lines+=['','## Verification','',f"Engine evidence: **{report['executionDate']}**, Core **{report.get('engineVersion', 'recorded snapshot')}**. This is tested source behavior, not confirmation of deployment.",'',f'This page records **{len(cases)} executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.','',f'[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/{slug}.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.']
 downloads=root/'docs/downloads/operator-behavior';downloads.mkdir(parents=True,exist_ok=True)
 (downloads/(slug+'.json')).write_text(json.dumps([{k:v for k,v in c.items() if k not in ['mongo','status','actionableStatus','errorParity']} for c in cases],indent=2)+'\n')
 if not a.without_mongo:
  lines+=['','<!-- BEGIN MONGO PARITY -->','## MongoDB differences','']
  if cases[0]['status']=='NOT_COMPARABLE_EXPRESSION':lines+=['This name is a SrotaX extension or belongs to another MongoDB context. It is **not compared as a MongoDB aggregation expression**. This is not a missing implementation failure.']
  elif report['mongoVersion']=='not run':lines+=['Live MongoDB comparison has not run for these cases.']
  else:
   counts=collections.Counter(c['status'] for c in cases)
   lines += [f"Compared with recorded **MongoDB {report['mongoVersion']}** results from **{report.get('mongoExecutionDate', report['executionDate'])}**: **{counts['EXACT_MATCH']} exact BSON matches**, **{counts['BOTH_REJECTED']} both rejected**, **{counts['DIFFERENCE']} value/type/acceptance differences**, **{counts['FIELD_ORDER_DIFFERENCE']} object-field-order differences**.",'','“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.']
   diff=[c for c in cases if c.get('actionableStatus')=='ACTIONABLE_DIFFERENCE']
   ignored=[c for c in cases if c.get('actionableStatus')=='IGNORED_DIFFERENCE']
   lines+=['',f'**{len(diff)} actionable differences; {len(ignored)} intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.']
   outside=[c for c in cases if c.get('actionableStatus')=='OUT_OF_SCOPE']
   if outside:
    lines+=['',f'**{len(outside)} out-of-scope timestamp differences:** excluded by scope decision, not matching results.','','| Tested case | SrotaX | MongoDB |','| --- | --- | --- |']
    for c in outside:lines.append('| '+cell(c['operand']+' / '+c['kind'])+' | '+result(c['srotax'])+' | '+result(c['mongo'])+' |')
   matched_errors=sum(c.get('errorParity')=='CODE_MESSAGE_MATCH' for c in cases)
   if matched_errors:lines+=['',f'{matched_errors} rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.']
   if diff:
    lines+=['','<details markdown="1">','<summary>Show observed differences</summary>','','| Tested case | SrotaX | MongoDB |','| --- | --- | --- |']
    for c in diff:lines.append('| '+cell(c['operand']+' / '+c['kind'])+' | '+result(c['srotax'])+' | '+result(c['mongo'])+' |')
    lines+=['','</details>']
   else:lines+=['','No actionable differences were observed in the compared cases.']
   if ignored:
    lines+=['','<details markdown="1">','<summary>Show intentionally ignored differences</summary>','','| Tested case | SrotaX | MongoDB |','| --- | --- | --- |']
    for c in ignored:lines.append('| '+cell(c['operand']+' / '+c['kind'])+' | '+result(c['srotax'])+' | '+result(c['mongo'])+' |')
    lines+=['','</details>']
   parity=root/'docs/downloads/operator-parity';parity.mkdir(parents=True,exist_ok=True)
   (parity/(slug+'.json')).write_text(json.dumps(cases,indent=2)+'\n')
   lines+=['',f'[Download full comparison evidence](../../downloads/operator-parity/{slug}.json).']
  lines+=['','<!-- END MONGO PARITY -->']
 (root/'docs/reference/operators'/f'{slug}.md').write_text('\n'.join(lines)+'\n')
(root/'docs/reference/operators.md').write_text('\n'.join(index)+'\n')
print('Generated',len(by),'pages; Mongo section', 'omitted' if a.without_mongo else 'included')
