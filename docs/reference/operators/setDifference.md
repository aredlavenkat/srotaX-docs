# $setDifference

## Definition

Returns values from the first set absent from the second.

**Expression operator** · Sets · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$setDifference": [ <array>, <other> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `array` | Yes | Expression supplying the source array. |
| `other` | Yes | Expression supplying the other array for the set operation. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Tested null/missing operands return null; valid arrays retain set equality behavior. Set-result ordering remains excluded from actionable parity counts.

For the `array` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| empty array | [] | [] |
| numeric array | [1,2,3] | [1] |
| object | {"x":1} | Error — Expected array. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$setDifference":[]} | Error — $setDifference requires exactly two arrays. |
| {"$setDifference":{"unexpected":1}} | Error — $setDifference requires exactly two arrays. |

## Examples

Expression:
```json
{
  "$setDifference": [
    [
      1,
      2
    ],
    [
      2,
      3
    ]
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [1].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `array[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — Expected array. |
| negative | -2 | Error — Expected array. |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| empty string | "" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| false | false | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected array. |
| empty array | [] | [] |
| numeric array | [1,2,3] | [1] |
| mixed array | [1,null,"x",3] | [1,null,"x"] |
| nested array | [[1,2],[3]] | [[1,2],[3]] |
| empty object | {} | Error — Expected array. |
| object | {"x":1} | Error — Expected array. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Expected array. |

**Argument: `other[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — Expected array. |
| negative | -2 | Error — Expected array. |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| empty string | "" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| false | false | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected array. |
| empty array | [] | [1,2] |
| numeric array | [1,2,3] | [] |
| mixed array | [1,null,"x",3] | [2] |
| nested array | [[1,2],[3]] | [1,2] |
| empty object | {} | Error — Expected array. |
| object | {"x":1} | Error — Expected array. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Expected array. |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **41 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/setDifference.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **13 exact BSON matches**, **28 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/setDifference.json).

<!-- END MONGO PARITY -->
