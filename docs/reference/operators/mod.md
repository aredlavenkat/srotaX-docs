# $mod

## Definition

Returns the numeric remainder.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$mod": [ <left>, <right> ] }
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
| decimal | 2.5 | 2.5 (double) |
| numeric string | "12" | Error — $mod only supports numeric values. |
| text | "hello" | Error — $mod only supports numeric values. |
| boolean | true | Error — $mod only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $mod only supports numeric values. |
| empty array | [] | Error — $mod only supports numeric values. |
| numeric array | [1,2,3] | Error — $mod only supports numeric values. |
| object | {"x":1} | Error — $mod only supports numeric values. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$mod":[]} | Error — $mod requires exactly two arguments. |
| {"$mod":{"unexpected":1}} | Error — $mod requires exactly two arguments. |

## Examples

Expression:
```json
{
  "$mod": [
    7,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 1 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (int32) |
| negative | -2 | -2 (int32) |
| decimal | 2.5 | 2.5 (double) |
| numeric string | "12" | Error — $mod only supports numeric values. |
| text | "hello" | Error — $mod only supports numeric values. |
| empty string | "" | Error — $mod only supports numeric values. |
| boolean | true | Error — $mod only supports numeric values. |
| false | false | Error — $mod only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $mod only supports numeric values. |
| decimal128 | {"$numberDecimal":"1.25"} | 1.25 (decimal128) |
| empty array | [] | Error — $mod only supports numeric values. |
| numeric array | [1,2,3] | Error — $mod only supports numeric values. |
| mixed array | [1,null,"x",3] | Error — $mod only supports numeric values. |
| nested array | [[1,2],[3]] | Error — $mod only supports numeric values. |
| empty object | {} | Error — $mod only supports numeric values. |
| object | {"x":1} | Error — $mod only supports numeric values. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $mod only supports numeric values. |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $mod by zero |
| negative | -2 | 1 (int32) |
| decimal | 2.5 | 2.0 (double) |
| numeric string | "12" | Error — $mod only supports numeric values. |
| text | "hello" | Error — $mod only supports numeric values. |
| empty string | "" | Error — $mod only supports numeric values. |
| boolean | true | Error — $mod only supports numeric values. |
| false | false | Error — $mod only supports numeric values. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $mod only supports numeric values. |
| decimal128 | {"$numberDecimal":"1.25"} | 0.75 (decimal128) |
| empty array | [] | Error — $mod only supports numeric values. |
| numeric array | [1,2,3] | Error — $mod only supports numeric values. |
| mixed array | [1,null,"x",3] | Error — $mod only supports numeric values. |
| nested array | [[1,2],[3]] | Error — $mod only supports numeric values. |
| empty object | {} | Error — $mod only supports numeric values. |
| object | {"x":1} | Error — $mod only supports numeric values. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $mod only supports numeric values. |


</details>
