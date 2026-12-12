# $subtract

## Definition

Subtracts numbers, subtracts a millisecond offset from a date, or returns the millisecond difference between two dates.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$subtract": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | Expression to subtract from. |
| `right` | Yes | Expression to subtract. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 0.5 (double) |
| numeric string | "12" | Error — $subtract only supports numeric types. |
| text | "hello" | Error — $subtract only supports numeric types. |
| boolean | true | Error — $subtract only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489199998'} (date) |
| empty array | [] | Error — $subtract only supports numeric types. |
| numeric array | [1,2,3] | Error — $subtract only supports numeric types. |
| object | {"x":1} | Error — $subtract only supports numeric types. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$subtract":[]} | Error — $subtract requires exactly two arguments. |
| {"$subtract":{"unexpected":1}} | Error — $subtract requires exactly two arguments. |

## Examples

Expression:
```json
{
  "$subtract": [
    5,
    2
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 3 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | -2 (int32) |
| negative | -2 | -4 (int32) |
| decimal | 2.5 | 0.5 (double) |
| numeric string | "12" | Error — $subtract only supports numeric types. |
| text | "hello" | Error — $subtract only supports numeric types. |
| empty string | "" | Error — $subtract only supports numeric types. |
| boolean | true | Error — $subtract only supports numeric types. |
| false | false | Error — $subtract only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489199998'} (date) |
| decimal128 | {"$numberDecimal":"1.25"} | -0.75 (decimal128) |
| empty array | [] | Error — $subtract only supports numeric types. |
| numeric array | [1,2,3] | Error — $subtract only supports numeric types. |
| mixed array | [1,null,"x",3] | Error — $subtract only supports numeric types. |
| nested array | [[1,2],[3]] | Error — $subtract only supports numeric types. |
| empty object | {} | Error — $subtract only supports numeric types. |
| object | {"x":1} | Error — $subtract only supports numeric types. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $subtract only supports numeric types. |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 5 (int32) |
| negative | -2 | 7 (int32) |
| decimal | 2.5 | 2.5 (double) |
| numeric string | "12" | Error — $subtract only supports numeric types. |
| text | "hello" | Error — $subtract only supports numeric types. |
| empty string | "" | Error — $subtract only supports numeric types. |
| boolean | true | Error — $subtract only supports numeric types. |
| false | false | Error — $subtract only supports numeric types. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $subtract only supports numeric types. |
| decimal128 | {"$numberDecimal":"1.25"} | 3.75 (decimal128) |
| empty array | [] | Error — $subtract only supports numeric types. |
| numeric array | [1,2,3] | Error — $subtract only supports numeric types. |
| mixed array | [1,null,"x",3] | Error — $subtract only supports numeric types. |
| nested array | [[1,2],[3]] | Error — $subtract only supports numeric types. |
| empty object | {} | Error — $subtract only supports numeric types. |
| object | {"x":1} | Error — $subtract only supports numeric types. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $subtract only supports numeric types. |


</details>
