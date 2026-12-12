# $toUpper

## Definition

Converts text to upper case.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$toUpper": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Tested numeric and date inputs are converted to strings. Null/missing becomes an empty string; boolean and container inputs remain rejected. Full locale/collation and numeric-format edge parity is not certified.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| decimal | 2.5 | "2.5" |
| numeric string | "12" | "12" |
| text | "hello" | "HELLO" |
| boolean | true | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "2026-01-15T15:00:00.000Z" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$toUpper":[]} | Error — $toUpper requires one argument |
| {"$toUpper":{"unexpected":1}} | Error — Cannot coerce value to string |

## Examples

Expression:
```json
{
  "$toUpper": "Ca"
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** "CA".

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| zero | 0 | "0" |
| negative | -2 | "-2" |
| decimal | 2.5 | "2.5" |
| numeric string | "12" | "12" |
| text | "hello" | "HELLO" |
| empty string | "" | "" |
| boolean | true | Error — Cannot coerce value to string |
| false | false | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "2026-01-15T15:00:00.000Z" |
| decimal128 | {"$numberDecimal":"1.25"} | "1.25" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| mixed array | [1,null,"x",3] | Error — Cannot coerce value to string |
| nested array | [[1,2],[3]] | Error — Cannot coerce value to string |
| empty object | {} | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |
| ISO date string | "2026-01-15T15:00:00Z" | "2026-01-15T15:00:00Z" |


</details>
