# $divide

## Definition

Divides the first numeric operand by the second.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$divide": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | Dividend expression. |
| `right` | Yes | Divisor expression. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 1.25 (double) |
| numeric string | "12" | Error — $divide only supports numeric values. |
| text | "hello" | Error — $divide only supports numeric values. |
| boolean | true | Error — $divide only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $divide only supports numeric values. |
| empty array | [] | Error — $divide only supports numeric values. |
| numeric array | [1,2,3] | Error — $divide only supports numeric values. |
| object | {"x":1} | Error — $divide only supports numeric values. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$divide":[]} | Error — $divide requires exactly two arguments. |
| {"$divide":{"unexpected":1}} | Error — $divide requires exactly two arguments. |

## Examples

Expression:
```json
{
  "$divide": [
    6,
    2
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 3.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0.0 (double) |
| negative | -2 | -1.0 (double) |
| decimal | 2.5 | 1.25 (double) |
| numeric string | "12" | Error — $divide only supports numeric values. |
| text | "hello" | Error — $divide only supports numeric values. |
| empty string | "" | Error — $divide only supports numeric values. |
| boolean | true | Error — $divide only supports numeric values. |
| false | false | Error — $divide only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $divide only supports numeric values. |
| decimal128 | {"$numberDecimal":"1.25"} | 0.625 (decimal128) |
| empty array | [] | Error — $divide only supports numeric values. |
| numeric array | [1,2,3] | Error — $divide only supports numeric values. |
| mixed array | [1,null,"x",3] | Error — $divide only supports numeric values. |
| nested array | [[1,2],[3]] | Error — $divide only supports numeric values. |
| empty object | {} | Error — $divide only supports numeric values. |
| object | {"x":1} | Error — $divide only supports numeric values. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $divide only supports numeric values. |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $divide by zero |
| negative | -2 | -3.0 (double) |
| decimal | 2.5 | 2.4 (double) |
| numeric string | "12" | Error — $divide only supports numeric values. |
| text | "hello" | Error — $divide only supports numeric values. |
| empty string | "" | Error — $divide only supports numeric values. |
| boolean | true | Error — $divide only supports numeric values. |
| false | false | Error — $divide only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $divide only supports numeric values. |
| decimal128 | {"$numberDecimal":"1.25"} | 4.8 (decimal128) |
| empty array | [] | Error — $divide only supports numeric values. |
| numeric array | [1,2,3] | Error — $divide only supports numeric values. |
| mixed array | [1,null,"x",3] | Error — $divide only supports numeric values. |
| nested array | [[1,2],[3]] | Error — $divide only supports numeric values. |
| empty object | {} | Error — $divide only supports numeric values. |
| object | {"x":1} | Error — $divide only supports numeric values. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $divide only supports numeric values. |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$divide": [
    1,
    0
  ]
}
```

Input:
```json
{}
```

**SrotaX:** Error — $divide by zero.

</details>
