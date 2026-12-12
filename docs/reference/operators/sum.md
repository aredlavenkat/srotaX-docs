# $sum

## Definition

Sums numeric values from one array expression or explicit operands; ignores nonnumeric values.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$sum": [ <number>, ... ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `number` | See argument count below | Numeric expression. Repeat the argument when the syntax accepts multiple operands. |

Arguments are positional: keep the order shown. Supply 0 or more arguments.

A single array-valued expression is also supported, for example `{"$sum": "$items"}`. With multiple operands, array arguments are not recursively flattened.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `number` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | 3 (int32) |
| missing | Field absent | 3 (int32) |
| decimal | 2.5 | 5.5 (double) |
| numeric string | "12" | 3 (int32) |
| text | "hello" | 3 (int32) |
| boolean | true | 3 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 3 (int32) |
| empty array | [] | 3 (int32) |
| numeric array | [1,2,3] | 3 (int32) |
| object | {"x":1} | 3 (int32) |
| null | null | 2 (int32) |
| missing | Field absent | 2 (int32) |
| decimal | 2.5 | 4.5 (double) |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 2 (int32) |
| boolean | true | 2 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 2 (int32) |
| empty array | [] | 2 (int32) |
| numeric array | [1,2,3] | 2 (int32) |
| object | {"x":1} | 2 (int32) |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$sum":[]} | 0 (int32) |
| {"$sum":{"unexpected":1}} | 0 (int32) |

## Examples

Expression:
```json
{
  "$sum": [
    2,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 5 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `number[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | 3 (int32) |
| missing | Field absent | 3 (int32) |
| zero | 0 | 3 (int32) |
| negative | -2 | 1 (int32) |
| decimal | 2.5 | 5.5 (double) |
| numeric string | "12" | 3 (int32) |
| text | "hello" | 3 (int32) |
| empty string | "" | 3 (int32) |
| boolean | true | 3 (int32) |
| false | false | 3 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 3 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | 4.25 (decimal128) |
| empty array | [] | 3 (int32) |
| numeric array | [1,2,3] | 3 (int32) |
| mixed array | [1,null,"x",3] | 3 (int32) |
| nested array | [[1,2],[3]] | 3 (int32) |
| empty object | {} | 3 (int32) |
| object | {"x":1} | 3 (int32) |
| ISO date string | "2026-01-15T15:00:00Z" | 3 (int32) |

**Argument: `number[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | 2 (int32) |
| missing | Field absent | 2 (int32) |
| zero | 0 | 2 (int32) |
| negative | -2 | 0 (int32) |
| decimal | 2.5 | 4.5 (double) |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 2 (int32) |
| empty string | "" | 2 (int32) |
| boolean | true | 2 (int32) |
| false | false | 2 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 2 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | 3.25 (decimal128) |
| empty array | [] | 2 (int32) |
| numeric array | [1,2,3] | 2 (int32) |
| mixed array | [1,null,"x",3] | 2 (int32) |
| nested array | [[1,2],[3]] | 2 (int32) |
| empty object | {} | 2 (int32) |
| object | {"x":1} | 2 (int32) |
| ISO date string | "2026-01-15T15:00:00Z" | 2 (int32) |

**Argument: `single array expression`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| single operand null | null | 0 (int32) |
| single operand missing | Field absent | 0 (int32) |
| single operand zero | 0 | 0 (int32) |
| single operand negative | -2 | -2 (int32) |
| single operand decimal | 2.5 | 2.5 (double) |
| single operand numeric string | "12" | 0 (int32) |
| single operand text | "hello" | 0 (int32) |
| single operand empty string | "" | 0 (int32) |
| single operand boolean | true | 0 (int32) |
| single operand false | false | 0 (int32) |
| single operand typed date | {"$date":"2026-01-15T15:00:00Z"} | 0 (int32) |
| single operand decimal128 | {"$numberDecimal":"1.25"} | 1.25 (decimal128) |
| single operand empty array | [] | 0 (int32) |
| single operand numeric array | [1,2,3] | 6 (int32) |
| single operand mixed array | [1,null,"x",3] | 4 (int32) |
| single operand nested array | [[1,2],[3]] | 0 (int32) |
| single operand empty object | {} | 0 (int32) |
| single operand object | {"x":1} | 0 (int32) |
| single operand ISO date string | "2026-01-15T15:00:00Z" | 0 (int32) |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **60 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/sum.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **60 exact BSON matches**, **0 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/sum.json).

<!-- END MONGO PARITY -->
