# $strcasecmp

## Definition

Compares lower-cased strings.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$strcasecmp": [ <left>, <right> ] }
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

Tested numeric and date inputs are converted to strings. Null/missing becomes an empty string; boolean and container inputs remain rejected. Full locale/collation and numeric-format edge parity is not certified.

The comparison result is exactly -1, 0 or 1.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | -1 (int32) |
| missing | Field absent | -1 (int32) |
| decimal | 2.5 | -1 (int32) |
| numeric string | "12" | -1 (int32) |
| text | "hello" | 1 (int32) |
| boolean | true | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | -1 (int32) |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$strcasecmp":[]} | Error — $strcasecmp expects [string1, string2] |
| {"$strcasecmp":{"unexpected":1}} | Error — $strcasecmp expects [string1, string2] |

## Examples

Expression:
```json
{
  "$strcasecmp": [
    "CA",
    "ca"
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 0 (int32).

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
| numeric string | "12" | -1 (int32) |
| text | "hello" | 1 (int32) |
| empty string | "" | -1 (int32) |
| boolean | true | Error — Cannot coerce value to string |
| false | false | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | -1 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | -1 (int32) |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| mixed array | [1,null,"x",3] | Error — Cannot coerce value to string |
| nested array | [[1,2],[3]] | Error — Cannot coerce value to string |
| empty object | {} | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |
| ISO date string | "2026-01-15T15:00:00Z" | -1 (int32) |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | 1 (int32) |
| missing | Field absent | 1 (int32) |
| zero | 0 | 1 (int32) |
| negative | -2 | 1 (int32) |
| decimal | 2.5 | 1 (int32) |
| numeric string | "12" | 1 (int32) |
| text | "hello" | -1 (int32) |
| empty string | "" | 1 (int32) |
| boolean | true | Error — Cannot coerce value to string |
| false | false | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 1 (int32) |
| decimal128 | {"$numberDecimal":"1.25"} | 1 (int32) |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| mixed array | [1,null,"x",3] | Error — Cannot coerce value to string |
| nested array | [[1,2],[3]] | Error — Cannot coerce value to string |
| empty object | {} | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |
| ISO date string | "2026-01-15T15:00:00Z" | 1 (int32) |


</details>
