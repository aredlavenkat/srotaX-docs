# $binarySize

## Definition

Counts bytes in text or supported binary values.

**Expression operator** · Types and conversion · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$binarySize": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $binarySize expects string or binary inputs |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 5 (int32) |
| boolean | true | Error — $binarySize expects string or binary inputs |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $binarySize expects string or binary inputs |
| empty array | [] | Error — $binarySize expects string or binary inputs |
| numeric array | [1,2,3] | Error — $binarySize expects string or binary inputs |
| object | {"x":1} | Error — $binarySize expects string or binary inputs |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$binarySize":[]} | Error — $binarySize expects string or binary inputs |
| {"$binarySize":{"unexpected":1}} | Error — $binarySize expects string or binary inputs |

## Examples

Expression:
```json
{
  "$binarySize": "abc"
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
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $binarySize expects string or binary inputs |
| negative | -2 | Error — $binarySize expects string or binary inputs |
| decimal | 2.5 | Error — $binarySize expects string or binary inputs |
| numeric string | "12" | 2 (int32) |
| text | "hello" | 5 (int32) |
| empty string | "" | 0 (int32) |
| boolean | true | Error — $binarySize expects string or binary inputs |
| false | false | Error — $binarySize expects string or binary inputs |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $binarySize expects string or binary inputs |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $binarySize expects string or binary inputs |
| empty array | [] | Error — $binarySize expects string or binary inputs |
| numeric array | [1,2,3] | Error — $binarySize expects string or binary inputs |
| mixed array | [1,null,"x",3] | Error — $binarySize expects string or binary inputs |
| nested array | [[1,2],[3]] | Error — $binarySize expects string or binary inputs |
| empty object | {} | Error — $binarySize expects string or binary inputs |
| object | {"x":1} | Error — $binarySize expects string or binary inputs |
| ISO date string | "2026-01-15T15:00:00Z" | 20 (int32) |


</details>
