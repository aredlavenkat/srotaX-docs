# $toString

## Definition

Converts a value to a string.

**Expression operator** · Types and conversion · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$toString": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Tested arrays and objects convert to compact JSON strings. An empty argument list is invalid; to supply an empty array value, use a field reference or `$literal`.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | "2.5" |
| numeric string | "12" | "12" |
| text | "hello" | "hello" |
| boolean | true | "true" |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "2026-01-15T15:00:00.000Z" |
| empty array | [] | "[]" |
| numeric array | [1,2,3] | "[1,2,3]" |
| object | {"x":1} | "{\"x\":1}" |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$toString":[]} | Error 50723 — $toString requires a single argument, got 0 |
| {"$toString":{"unexpected":1}} | "{\"unexpected\":1}" |

## Examples

Expression:
```json
{
  "$toString": 12
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** "12".

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | "0" |
| negative | -2 | "-2" |
| decimal | 2.5 | "2.5" |
| numeric string | "12" | "12" |
| text | "hello" | "hello" |
| empty string | "" | "" |
| boolean | true | "true" |
| false | false | "false" |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "2026-01-15T15:00:00.000Z" |
| decimal128 | {"$numberDecimal":"1.25"} | "1.25" |
| empty array | [] | "[]" |
| numeric array | [1,2,3] | "[1,2,3]" |
| mixed array | [1,null,"x",3] | "[1,null,\"x\",3]" |
| nested array | [[1,2],[3]] | "[[1,2],[3]]" |
| empty object | {} | "{}" |
| object | {"x":1} | "{\"x\":1}" |
| ISO date string | "2026-01-15T15:00:00Z" | "2026-01-15T15:00:00Z" |


</details>
