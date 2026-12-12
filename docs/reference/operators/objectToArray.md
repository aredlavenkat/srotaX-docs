# $objectToArray

## Definition

Converts object fields to key/value entries.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$objectToArray": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

Null/missing input returns null in the recorded cases. This does not certify all optional arguments or error behavior.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $objectToArray requires a document input. |
| numeric string | "12" | Error — $objectToArray requires a document input. |
| text | "hello" | Error — $objectToArray requires a document input. |
| boolean | true | Error — $objectToArray requires a document input. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $objectToArray requires a document input. |
| empty array | [] | Error — $objectToArray requires a document input. |
| numeric array | [1,2,3] | Error — $objectToArray requires a document input. |
| object | {"x":1} | [{"k":"x","v":1}] |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$objectToArray":[]} | Error — $objectToArray requires a document input. |
| {"$objectToArray":{"unexpected":1}} | [{"k":"unexpected","v":1}] |

## Examples

Expression:
```json
{
  "$objectToArray": {
    "a": 1
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [{"k":"a","v":1}].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $objectToArray requires a document input. |
| negative | -2 | Error — $objectToArray requires a document input. |
| decimal | 2.5 | Error — $objectToArray requires a document input. |
| numeric string | "12" | Error — $objectToArray requires a document input. |
| text | "hello" | Error — $objectToArray requires a document input. |
| empty string | "" | Error — $objectToArray requires a document input. |
| boolean | true | Error — $objectToArray requires a document input. |
| false | false | Error — $objectToArray requires a document input. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $objectToArray requires a document input. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $objectToArray requires a document input. |
| empty array | [] | Error — $objectToArray requires a document input. |
| numeric array | [1,2,3] | Error — $objectToArray requires a document input. |
| mixed array | [1,null,"x",3] | Error — $objectToArray requires a document input. |
| nested array | [[1,2],[3]] | Error — $objectToArray requires a document input. |
| empty object | {} | [] |
| object | {"x":1} | [{"k":"x","v":1}] |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $objectToArray requires a document input. |


</details>
