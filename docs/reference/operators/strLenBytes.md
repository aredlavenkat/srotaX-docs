# $strLenBytes

## Definition

Counts UTF-8 bytes in a string.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$strLenBytes": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error — $strLenBytes requires a string. |
| missing | Field absent | Error — $strLenBytes requires a string. |
| decimal | 2.5 | Error — $strLenBytes requires a string. |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 5 (int32) |
| boolean | true | Error — $strLenBytes requires a string. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $strLenBytes requires a string. |
| empty array | [] | Error — $strLenBytes requires a string. |
| numeric array | [1,2,3] | Error — $strLenBytes requires a string. |
| object | {"x":1} | Error — $strLenBytes requires a string. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$strLenBytes":[]} | Error — $strLenBytes requires a string. |
| {"$strLenBytes":{"unexpected":1}} | Error — $strLenBytes requires a string. |

## Examples

Expression:
```json
{
  "$strLenBytes": "abc"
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

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $strLenBytes requires a string. |
| missing | Field absent | Error — $strLenBytes requires a string. |
| zero | 0 | Error — $strLenBytes requires a string. |
| negative | -2 | Error — $strLenBytes requires a string. |
| decimal | 2.5 | Error — $strLenBytes requires a string. |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 5 (int32) |
| empty string | "" | 0 (int32) |
| boolean | true | Error — $strLenBytes requires a string. |
| false | false | Error — $strLenBytes requires a string. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $strLenBytes requires a string. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $strLenBytes requires a string. |
| empty array | [] | Error — $strLenBytes requires a string. |
| numeric array | [1,2,3] | Error — $strLenBytes requires a string. |
| mixed array | [1,null,"x",3] | Error — $strLenBytes requires a string. |
| nested array | [[1,2],[3]] | Error — $strLenBytes requires a string. |
| empty object | {} | Error — $strLenBytes requires a string. |
| object | {"x":1} | Error — $strLenBytes requires a string. |
| ISO date string | "2026-01-15T15:00:00Z" | 20 (int32) |


</details>
