# $range

## Definition

Generates int32 values from an inclusive start to an exclusive end; operands must be exactly representable as int32.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$range": [ <start>, <end>, <step> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `start` | Yes | Inclusive starting integer. |
| `end` | Yes | Exclusive ending integer. |
| `step` | No | Nonzero numeric increment exactly representable as int32; defaults to 1. Negative values generate descending ranges. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–3 arguments.

Start, end and step must be numeric values exactly representable as int32; fractional and out-of-range operands are rejected. Integral numeric values of other widths are accepted. Results contain int32 elements, with an exclusive end. Step defaults to 1 and must be nonzero. Iteration avoids int32 wraparound.

**Resource limit:** very large ranges can exhaust engine memory. Bound range sizes before execution; an extreme-endpoint probe exhausted the test JVM and is excluded from the bounded tables below.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `start` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 34443 — $range requires a numeric starting value, found value of type: null |
| missing | Field absent | Error 34443 — $range requires a numeric starting value, found value of type: missing |
| decimal | 2.5 | Error 34444 — $range requires a starting value that can be represented as a 32-bit integer, found value: 2.5 |
| numeric string | "12" | Error 34443 — $range requires a numeric starting value, found value of type: string |
| text | "hello" | Error 34443 — $range requires a numeric starting value, found value of type: string |
| boolean | true | Error 34443 — $range requires a numeric starting value, found value of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 34443 — $range requires a numeric starting value, found value of type: date |
| empty array | [] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| numeric array | [1,2,3] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| object | {"x":1} | Error 34443 — $range requires a numeric starting value, found value of type: object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$range":[]} | Error 28667 — Expression $range takes at least 2 arguments, and at most 3, but 0 were passed in. |
| {"$range":{"unexpected":1}} | Error 28667 — Expression $range takes at least 2 arguments, and at most 3, but 1 were passed in. |

## Examples

Expression:
```json
{
  "$range": [
    0,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [0,1,2].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `start[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 34443 — $range requires a numeric starting value, found value of type: null |
| missing | Field absent | Error 34443 — $range requires a numeric starting value, found value of type: missing |
| zero | 0 | [0,1,2] |
| negative | -2 | [-2,-1,0,1,2] |
| decimal | 2.5 | Error 34444 — $range requires a starting value that can be represented as a 32-bit integer, found value: 2.5 |
| numeric string | "12" | Error 34443 — $range requires a numeric starting value, found value of type: string |
| text | "hello" | Error 34443 — $range requires a numeric starting value, found value of type: string |
| empty string | "" | Error 34443 — $range requires a numeric starting value, found value of type: string |
| boolean | true | Error 34443 — $range requires a numeric starting value, found value of type: bool |
| false | false | Error 34443 — $range requires a numeric starting value, found value of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 34443 — $range requires a numeric starting value, found value of type: date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 34444 — $range requires a starting value that can be represented as a 32-bit integer, found value: 1.25 |
| empty array | [] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| numeric array | [1,2,3] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| mixed array | [1,null,"x",3] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| nested array | [[1,2],[3]] | Error 34443 — $range requires a numeric starting value, found value of type: array |
| empty object | {} | Error 34443 — $range requires a numeric starting value, found value of type: object |
| object | {"x":1} | Error 34443 — $range requires a numeric starting value, found value of type: object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 34443 — $range requires a numeric starting value, found value of type: string |

**Argument: `end[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 34445 — $range requires a numeric ending value, found value of type: null |
| missing | Field absent | Error 34445 — $range requires a numeric ending value, found value of type: missing |
| zero | 0 | [] |
| negative | -2 | [] |
| decimal | 2.5 | Error 34446 — $range requires an ending value that can be represented as a 32-bit integer, found value: 2.5 |
| numeric string | "12" | Error 34445 — $range requires a numeric ending value, found value of type: string |
| text | "hello" | Error 34445 — $range requires a numeric ending value, found value of type: string |
| empty string | "" | Error 34445 — $range requires a numeric ending value, found value of type: string |
| boolean | true | Error 34445 — $range requires a numeric ending value, found value of type: bool |
| false | false | Error 34445 — $range requires a numeric ending value, found value of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 34445 — $range requires a numeric ending value, found value of type: date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 34446 — $range requires an ending value that can be represented as a 32-bit integer, found value: 1.25 |
| empty array | [] | Error 34445 — $range requires a numeric ending value, found value of type: array |
| numeric array | [1,2,3] | Error 34445 — $range requires a numeric ending value, found value of type: array |
| mixed array | [1,null,"x",3] | Error 34445 — $range requires a numeric ending value, found value of type: array |
| nested array | [[1,2],[3]] | Error 34445 — $range requires a numeric ending value, found value of type: array |
| empty object | {} | Error 34445 — $range requires a numeric ending value, found value of type: object |
| object | {"x":1} | Error 34445 — $range requires a numeric ending value, found value of type: object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 34445 — $range requires a numeric ending value, found value of type: string |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **41 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/range.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **5 exact BSON matches**, **36 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

36 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/range.json).

<!-- END MONGO PARITY -->
