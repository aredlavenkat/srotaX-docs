# $tsIncrement

## Definition

Reads increment from a Fluxion timestamp map.

**Expression operator** · Dates · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$tsIncrement": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

**Out of scope for supported business pipelines.** These operators remain registered, but BSON timestamp semantics are not a supported compatibility contract. Their eight recorded mismatches are excluded from actionable totals, not fixed. Ordinary business dates use Java Date/Instant. Runtime and Studio availability are unchanged.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Date cases use JVM timezone `America/Toronto` and locale `en-IN`. Updated date extraction and named date operators default to UTC unless an explicit timezone is supplied.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $tsSecond expects a timestamp object |
| numeric string | "12" | Error — $tsSecond expects a timestamp object |
| text | "hello" | Error — $tsSecond expects a timestamp object |
| boolean | true | Error — $tsSecond expects a timestamp object |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $tsSecond expects a timestamp object |
| empty array | [] | Error — $tsSecond expects a timestamp object |
| numeric array | [1,2,3] | Error — $tsSecond expects a timestamp object |
| object | {"x":1} | null |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$tsIncrement":[]} | Error — $tsSecond expects a timestamp object |
| {"$tsIncrement":{"unexpected":1}} | null |

## Examples

Expression:
```json
{
  "$tsIncrement": {
    "t": 10,
    "i": 2
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 2 (int64).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $tsSecond expects a timestamp object |
| negative | -2 | Error — $tsSecond expects a timestamp object |
| decimal | 2.5 | Error — $tsSecond expects a timestamp object |
| numeric string | "12" | Error — $tsSecond expects a timestamp object |
| text | "hello" | Error — $tsSecond expects a timestamp object |
| empty string | "" | Error — $tsSecond expects a timestamp object |
| boolean | true | Error — $tsSecond expects a timestamp object |
| false | false | Error — $tsSecond expects a timestamp object |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $tsSecond expects a timestamp object |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $tsSecond expects a timestamp object |
| empty array | [] | Error — $tsSecond expects a timestamp object |
| numeric array | [1,2,3] | Error — $tsSecond expects a timestamp object |
| mixed array | [1,null,"x",3] | Error — $tsSecond expects a timestamp object |
| nested array | [[1,2],[3]] | Error — $tsSecond expects a timestamp object |
| empty object | {} | null |
| object | {"x":1} | null |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $tsSecond expects a timestamp object |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **22 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/tsIncrement.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **2 exact BSON matches**, **16 both rejected**, **4 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

**4 out-of-scope timestamp differences:** excluded by scope decision, not matching results.

| Tested case | SrotaX | MongoDB |
| --- | --- | --- |
| all / baseline | 2 (int64) | Error 5687302 — Failed to optimize pipeline :: caused by ::  Argument to $tsIncrement must be a timestamp, but is object |
| input / empty object | null | Error 5687302 — Executor error during aggregate command on namespace: fluxion_operator_parity_disposable.$cmd.aggregate :: caused by ::  Argument to $tsIncrement must be a timestamp, but is object |
| input / object | null | Error 5687302 — Executor error during aggregate command on namespace: fluxion_operator_parity_disposable.$cmd.aggregate :: caused by ::  Argument to $tsIncrement must be a timestamp, but is object |
| all / unknown option | null | Error 5687302 — Failed to optimize pipeline :: caused by ::  Argument to $tsIncrement must be a timestamp, but is object |

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/tsIncrement.json).

<!-- END MONGO PARITY -->
