# $indexOfBytes

## Definition

Searches text using byte positions; bounds have known differences.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$indexOfBytes": [ <input>, <search>, <start>, <end> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `search` | Yes | Value or substring to find in the source. |
| `start` | No | Starting position or lower bound. See the syntax and examples for this operator. |
| `end` | No | Exclusive ending position or upper bound. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–4 arguments.

Null/missing input returns null in the recorded cases. This does not certify all optional arguments or error behavior.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — Expected string. |
| numeric string | "12" | -1 (int32) |
| text | "hello" | 2 (int32) |
| boolean | true | Error — Expected string. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected string. |
| empty array | [] | Error — Expected string. |
| numeric array | [1,2,3] | Error — Expected string. |
| object | {"x":1} | Error — Expected string. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$indexOfBytes":[]} | Error — $indexOfBytes expects [string, substring, [start], [end]] |
| {"$indexOfBytes":{"unexpected":1}} | Error — $indexOfBytes expects [string, substring, [start], [end]] |

## Examples

Expression:
```json
{
  "$indexOfBytes": [
    "hello",
    "ll"
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 2 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — Expected string. |
| negative | -2 | Error — Expected string. |
| decimal | 2.5 | Error — Expected string. |
| numeric string | "12" | -1 (int32) |
| text | "hello" | 2 (int32) |
| empty string | "" | -1 (int32) |
| boolean | true | Error — Expected string. |
| false | false | Error — Expected string. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected string. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected string. |
| empty array | [] | Error — Expected string. |
| numeric array | [1,2,3] | Error — Expected string. |
| mixed array | [1,null,"x",3] | Error — Expected string. |
| nested array | [[1,2],[3]] | Error — Expected string. |
| empty object | {} | Error — Expected string. |
| object | {"x":1} | Error — Expected string. |
| ISO date string | "2026-01-15T15:00:00Z" | -1 (int32) |

**Argument: `search[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Expected string. |
| missing | Field absent | Error — Expected string. |
| zero | 0 | Error — Expected string. |
| negative | -2 | Error — Expected string. |
| decimal | 2.5 | Error — Expected string. |
| numeric string | "12" | -1 (int32) |
| text | "hello" | 0 (int32) |
| empty string | "" | 0 (int32) |
| boolean | true | Error — Expected string. |
| false | false | Error — Expected string. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected string. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected string. |
| empty array | [] | Error — Expected string. |
| numeric array | [1,2,3] | Error — Expected string. |
| mixed array | [1,null,"x",3] | Error — Expected string. |
| nested array | [[1,2],[3]] | Error — Expected string. |
| empty object | {} | Error — Expected string. |
| object | {"x":1} | Error — Expected string. |
| ISO date string | "2026-01-15T15:00:00Z" | -1 (int32) |


</details>
