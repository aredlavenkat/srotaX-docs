# $round

## Definition

Rounds a number to the specified decimal place using ties-to-even rounding (HALF_EVEN); the place defaults to zero.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$round": [ <number>, <place> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `number` | Yes | Numeric expression. Repeat the argument when the syntax accepts multiple operands. |
| `place` | No | Decimal position for rounding or truncation. Defaults to `0`; negative positions act to the left of the decimal point. |

Arguments are positional: keep the order shown. The authoring signature accepts 1–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `number` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 2.0 (double) |
| numeric string | "12" | Error 51081 — $round only supports numeric types, not string |
| text | "hello" | Error 51081 — $round only supports numeric types, not string |
| boolean | true | Error 51081 — $round only supports numeric types, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 51081 — $round only supports numeric types, not date |
| empty array | [] | Error 51081 — $round only supports numeric types, not array |
| numeric array | [1,2,3] | Error 51081 — $round only supports numeric types, not array |
| object | {"x":1} | Error 51081 — $round only supports numeric types, not object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$round":[]} | Error 28667 — Expression $round takes at least 1 arguments, and at most 2, but 0 were passed in. |
| {"$round":{"unexpected":1}} | Error 51081 — $round only supports numeric types, not object |

## Examples

Expression:
```json
{
  "$round": [
    2.5
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 2.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `number[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (int32) |
| negative | -2 | -2 (int32) |
| decimal | 2.5 | 2.0 (double) |
| numeric string | "12" | Error 51081 — $round only supports numeric types, not string |
| text | "hello" | Error 51081 — $round only supports numeric types, not string |
| empty string | "" | Error 51081 — $round only supports numeric types, not string |
| boolean | true | Error 51081 — $round only supports numeric types, not bool |
| false | false | Error 51081 — $round only supports numeric types, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 51081 — $round only supports numeric types, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 1 (decimal128) |
| empty array | [] | Error 51081 — $round only supports numeric types, not array |
| numeric array | [1,2,3] | Error 51081 — $round only supports numeric types, not array |
| mixed array | [1,null,"x",3] | Error 51081 — $round only supports numeric types, not array |
| nested array | [[1,2],[3]] | Error 51081 — $round only supports numeric types, not array |
| empty object | {} | Error 51081 — $round only supports numeric types, not object |
| object | {"x":1} | Error 51081 — $round only supports numeric types, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 51081 — $round only supports numeric types, not string |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 2 tested examples</summary>

Expression:
```json
{
  "$round": [
    2.345,
    2
  ]
}
```

Input:
```json
{}
```

**SrotaX:** 2.35 (double).

Expression:
```json
{
  "$round": [
    2.5,
    0
  ]
}
```

Input:
```json
{}
```

**SrotaX:** 2.0 (double).

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **24 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/round.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **9 exact BSON matches**, **15 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

15 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/round.json).

<!-- END MONGO PARITY -->
