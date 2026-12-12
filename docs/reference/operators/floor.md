# $floor

## Definition

Rounds downward to a whole number.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$floor": <expression> }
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
| decimal | 2.5 | 2.0 (double) |
| numeric string | "12" | Error 28765 — $floor only supports numeric types, not string |
| text | "hello" | Error 28765 — $floor only supports numeric types, not string |
| boolean | true | Error 28765 — $floor only supports numeric types, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28765 — $floor only supports numeric types, not date |
| empty array | [] | Error 28765 — $floor only supports numeric types, not array |
| numeric array | [1,2,3] | Error 28765 — $floor only supports numeric types, not array |
| object | {"x":1} | Error 28765 — $floor only supports numeric types, not object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$floor":[]} | Error 16020 — Expression $floor takes exactly 1 arguments. 0 were passed in. |
| {"$floor":{"unexpected":1}} | Error 28765 — $floor only supports numeric types, not object |

## Examples

Expression:
```json
{
  "$floor": 1.8
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 1.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (int32) |
| negative | -2 | -2 (int32) |
| decimal | 2.5 | 2.0 (double) |
| numeric string | "12" | Error 28765 — $floor only supports numeric types, not string |
| text | "hello" | Error 28765 — $floor only supports numeric types, not string |
| empty string | "" | Error 28765 — $floor only supports numeric types, not string |
| boolean | true | Error 28765 — $floor only supports numeric types, not bool |
| false | false | Error 28765 — $floor only supports numeric types, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28765 — $floor only supports numeric types, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 1 (decimal128) |
| empty array | [] | Error 28765 — $floor only supports numeric types, not array |
| numeric array | [1,2,3] | Error 28765 — $floor only supports numeric types, not array |
| mixed array | [1,null,"x",3] | Error 28765 — $floor only supports numeric types, not array |
| nested array | [[1,2],[3]] | Error 28765 — $floor only supports numeric types, not array |
| empty object | {} | Error 28765 — $floor only supports numeric types, not object |
| object | {"x":1} | Error 28765 — $floor only supports numeric types, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28765 — $floor only supports numeric types, not string |


</details>
