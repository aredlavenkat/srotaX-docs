# $cmp

## Definition

Returns the ordering of two values.

**Expression operator** · Comparison · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$cmp": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | First expression in the ordered argument list. |
| `right` | Yes | Second expression in the ordered argument list. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | -1 (int32) |
| missing | Field absent | -1 (int32) |
| decimal | 2.5 | -1 (int32) |
| numeric string | "12" | 1 (int32) |
| text | "hello" | 1 (int32) |
| boolean | true | 1 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 1 (int32) |
| empty array | [] | 1 (int32) |
| numeric array | [1,2,3] | 1 (int32) |
| object | {"x":1} | 1 (int32) |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$cmp":[]} | Error — $cmp requires two arguments |
| {"$cmp":{"unexpected":1}} | Error — $cmp requires two arguments |

## Examples

Expression:
```json
{
  "$cmp": [
    2,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** -1 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | -1 (int32) |
| missing | Field absent | -1 (int32) |
| zero | 0 | -1 (int32) |
| negative | -2 | -1 (int32) |
| decimal | 2.5 | -1 (int32) |
| numeric string | "12" | 1 (int32) |
| text | "hello" | 1 (int32) |
| empty string | "" | 1 (int32) |
| boolean | true | 1 (int32) |
| false | false | 1 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 1 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | -1 (int32) |
| empty array | [] | 1 (int32) |
| numeric array | [1,2,3] | 1 (int32) |
| mixed array | [1,null,"x",3] | 1 (int32) |
| nested array | [[1,2],[3]] | 1 (int32) |
| empty object | {} | 1 (int32) |
| object | {"x":1} | 1 (int32) |
| ISO date string | "2026-01-15T15:00:00Z" | 1 (int32) |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | 1 (int32) |
| missing | Field absent | 1 (int32) |
| zero | 0 | 1 (int32) |
| negative | -2 | 1 (int32) |
| decimal | 2.5 | -1 (int32) |
| numeric string | "12" | -1 (int32) |
| text | "hello" | -1 (int32) |
| empty string | "" | -1 (int32) |
| boolean | true | -1 (int32) |
| false | false | -1 (int32) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | -1 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | 1 (int32) |
| empty array | [] | -1 (int32) |
| numeric array | [1,2,3] | -1 (int32) |
| mixed array | [1,null,"x",3] | -1 (int32) |
| nested array | [[1,2],[3]] | -1 (int32) |
| empty object | {} | -1 (int32) |
| object | {"x":1} | -1 (int32) |
| ISO date string | "2026-01-15T15:00:00Z" | -1 (int32) |


</details>
