# $add

## Definition

Adds numbers, or adds millisecond offsets to a single date.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$add": [ <number>, ... ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `number` | See argument count below | Numeric expression. Repeat the argument when the syntax accepts multiple operands. |

Arguments are positional: keep the order shown. Supply 0 or more arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `number` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 5.5 (double) |
| numeric string | "12" | Error — $add only supports numeric types. |
| text | "hello" | Error — $add only supports numeric types. |
| boolean | true | Error — $add only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489200003'} (date) |
| empty array | [] | Error — $add only supports numeric types. |
| numeric array | [1,2,3] | Error — $add only supports numeric types. |
| object | {"x":1} | Error — $add only supports numeric types. |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 4.5 (double) |
| numeric string | "12" | Error — $add only supports numeric types. |
| text | "hello" | Error — $add only supports numeric types. |
| boolean | true | Error — $add only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489200002'} (date) |
| empty array | [] | Error — $add only supports numeric types. |
| numeric array | [1,2,3] | Error — $add only supports numeric types. |
| object | {"x":1} | Error — $add only supports numeric types. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$add":[]} | 0 (int32) |
| {"$add":{"unexpected":1}} | Error — $add requires an array of values. |

## Examples

Expression:
```json
{
  "$add": [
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
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 3 (int32) |
| negative | -2 | 1 (int32) |
| decimal | 2.5 | 5.5 (double) |
| numeric string | "12" | Error — $add only supports numeric types. |
| text | "hello" | Error — $add only supports numeric types. |
| empty string | "" | Error — $add only supports numeric types. |
| boolean | true | Error — $add only supports numeric types. |
| false | false | Error — $add only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489200003'} (date) |
| decimal128 | {"$numberDecimal":"1.25"} | 4.25 (decimal128) |
| empty array | [] | Error — $add only supports numeric types. |
| numeric array | [1,2,3] | Error — $add only supports numeric types. |
| mixed array | [1,null,"x",3] | Error — $add only supports numeric types. |
| nested array | [[1,2],[3]] | Error — $add only supports numeric types. |
| empty object | {} | Error — $add only supports numeric types. |
| object | {"x":1} | Error — $add only supports numeric types. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $add only supports numeric types. |

**Argument: `number[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 2 (int32) |
| negative | -2 | 0 (int32) |
| decimal | 2.5 | 4.5 (double) |
| numeric string | "12" | Error — $add only supports numeric types. |
| text | "hello" | Error — $add only supports numeric types. |
| empty string | "" | Error — $add only supports numeric types. |
| boolean | true | Error — $add only supports numeric types. |
| false | false | Error — $add only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489200002'} (date) |
| decimal128 | {"$numberDecimal":"1.25"} | 3.25 (decimal128) |
| empty array | [] | Error — $add only supports numeric types. |
| numeric array | [1,2,3] | Error — $add only supports numeric types. |
| mixed array | [1,null,"x",3] | Error — $add only supports numeric types. |
| nested array | [[1,2],[3]] | Error — $add only supports numeric types. |
| empty object | {} | Error — $add only supports numeric types. |
| object | {"x":1} | Error — $add only supports numeric types. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $add only supports numeric types. |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 2 tested examples</summary>

Expression:
```json
{
  "$add": [
    2147483647,
    1
  ]
}
```

Input:
```json
{}
```

**SrotaX:** 2147483648 (int64).

Expression:
```json
{
  "$add": [
    {
      "$literal": {
        "$numberLong": "9007199254740993"
      }
    },
    1
  ]
}
```

Input:
```json
{}
```

**SrotaX:** 9007199254740994 (int64).

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **43 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/add.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **18 exact BSON matches**, **25 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/add.json).

<!-- END MONGO PARITY -->
