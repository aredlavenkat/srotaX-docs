# $toDecimal

## Definition

Converts a value to decimal.

**Expression operator** · Types and conversion · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$toDecimal": <expression> }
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
| decimal | 2.5 | 2.5 (decimal128) |
| numeric string | "12" | 12 (decimal128) |
| text | "hello" | Error — $convert failed for target decimal |
| boolean | true | 1 (decimal128) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 1768489200000 (decimal128) |
| empty array | [] | Error — $convert failed for target decimal |
| numeric array | [1,2,3] | Error — $convert failed for target decimal |
| object | {"x":1} | Error — $convert failed for target decimal |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$toDecimal":[]} | Error — $convert failed for target decimal |
| {"$toDecimal":{"unexpected":1}} | Error — $convert failed for target decimal |

## Examples

Expression:
```json
{
  "$toDecimal": "12.5"
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 12.5 (decimal128).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (decimal128) |
| negative | -2 | -2 (decimal128) |
| decimal | 2.5 | 2.5 (decimal128) |
| numeric string | "12" | 12 (decimal128) |
| text | "hello" | Error — $convert failed for target decimal |
| empty string | "" | Error — $convert failed for target decimal |
| boolean | true | 1 (decimal128) |
| false | false | 0 (decimal128) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 1768489200000 (decimal128) |
| decimal128 | {"$numberDecimal":"1.25"} | 1.25 (decimal128) |
| empty array | [] | Error — $convert failed for target decimal |
| numeric array | [1,2,3] | Error — $convert failed for target decimal |
| mixed array | [1,null,"x",3] | Error — $convert failed for target decimal |
| nested array | [[1,2],[3]] | Error — $convert failed for target decimal |
| empty object | {} | Error — $convert failed for target decimal |
| object | {"x":1} | Error — $convert failed for target decimal |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $convert failed for target decimal |


</details>
