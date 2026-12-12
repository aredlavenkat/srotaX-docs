# $bsonSize

## Definition

Returns the actual BSON-encoded document size in bytes, or null for null input.

**Expression operator** · Types and conversion · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$bsonSize": <expression> }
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
| decimal | 2.5 | Error — $bsonSize expects a document or object |
| numeric string | "12" | Error — $bsonSize expects a document or object |
| text | "hello" | Error — $bsonSize expects a document or object |
| boolean | true | Error — $bsonSize expects a document or object |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $bsonSize expects a document or object |
| empty array | [] | Error — $bsonSize expects a document or object |
| numeric array | [1,2,3] | Error — $bsonSize expects a document or object |
| object | {"x":1} | 12 (int32) |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$bsonSize":[]} | Error — $bsonSize expects a document or object |
| {"$bsonSize":{"unexpected":1}} | 21 (int32) |

## Examples

Expression:
```json
{
  "$bsonSize": {}
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 5 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $bsonSize expects a document or object |
| negative | -2 | Error — $bsonSize expects a document or object |
| decimal | 2.5 | Error — $bsonSize expects a document or object |
| numeric string | "12" | Error — $bsonSize expects a document or object |
| text | "hello" | Error — $bsonSize expects a document or object |
| empty string | "" | Error — $bsonSize expects a document or object |
| boolean | true | Error — $bsonSize expects a document or object |
| false | false | Error — $bsonSize expects a document or object |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $bsonSize expects a document or object |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $bsonSize expects a document or object |
| empty array | [] | Error — $bsonSize expects a document or object |
| numeric array | [1,2,3] | Error — $bsonSize expects a document or object |
| mixed array | [1,null,"x",3] | Error — $bsonSize expects a document or object |
| nested array | [[1,2],[3]] | Error — $bsonSize expects a document or object |
| empty object | {} | 5 (int32) |
| object | {"x":1} | 12 (int32) |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $bsonSize expects a document or object |


</details>
