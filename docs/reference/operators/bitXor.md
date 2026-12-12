# $bitXor

## Definition

Computes bitwise exclusive OR of integers.

**Expression operator** · Arithmetic · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{ "$bitXor": [ <integer>, ... ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `integer` | See argument count below | Integer expression used in the bitwise operation. |

Arguments are positional: keep the order shown. Supply 0 or more arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Accepts int32/int64 operands only; decimal/double inputs fail with code 14. Null/missing operands return null. Results stay int32 unless an operand is int64. Empty arguments return int32 0.

For the `integer` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$bitXor":[]} | 0 (int32) |
| {"$bitXor":{"unexpected":1}} | Error 14 — $bitXor only supports int and long operands. |

## Examples

Expression:
```json
{
  "$bitXor": [
    3,
    5
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 6 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `integer[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 5 (int32) |
| negative | -2 | -5 (int32) |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| empty string | "" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| false | false | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| decimal128 | {"$numberDecimal":"1.25"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| mixed array | [1,null,"x",3] | Error 14 — $bitXor only supports int and long operands. |
| nested array | [[1,2],[3]] | Error 14 — $bitXor only supports int and long operands. |
| empty object | {} | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| ISO date string | "2026-01-15T15:00:00Z" | Error 14 — $bitXor only supports int and long operands. |

**Argument: `integer[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 3 (int32) |
| negative | -2 | -3 (int32) |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| empty string | "" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| false | false | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| decimal128 | {"$numberDecimal":"1.25"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| mixed array | [1,null,"x",3] | Error 14 — $bitXor only supports int and long operands. |
| nested array | [[1,2],[3]] | Error 14 — $bitXor only supports int and long operands. |
| empty object | {} | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| ISO date string | "2026-01-15T15:00:00Z" | Error 14 — $bitXor only supports int and long operands. |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **41 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/bitXor.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **10 exact BSON matches**, **31 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

31 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/bitXor.json).

<!-- END MONGO PARITY -->
