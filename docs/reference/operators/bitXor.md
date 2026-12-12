# $bitXor

## Definition

Computes bitwise exclusive OR of integers.

**Expression operator** · Arithmetic · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{ "$bitXor": [ <integer>, ... ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `integer` | See argument count below | Integer expression used in the bitwise operation. |

Arguments are positional: keep the order shown. Supply 0 or more arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Accepts int32/int64 operands only; decimal/double inputs fail with code 14. Null/missing operands return null. Results stay int32 unless an operand is int64. Empty arguments return int32 0.

For the `integer` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$bitXor":[]} | 0 (int32) |
| {"$bitXor":{"unexpected":1}} | Error 14 — $bitXor only supports int and long operands. |

## Examples

Expression:
```json
{
  "$bitXor": [
    3,
    5
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 6 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `integer[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 5 (int32) |
| negative | -2 | -5 (int32) |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| empty string | "" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| false | false | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| decimal128 | {"$numberDecimal":"1.25"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| mixed array | [1,null,"x",3] | Error 14 — $bitXor only supports int and long operands. |
| nested array | [[1,2],[3]] | Error 14 — $bitXor only supports int and long operands. |
| empty object | {} | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| ISO date string | "2026-01-15T15:00:00Z" | Error 14 — $bitXor only supports int and long operands. |

**Argument: `integer[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 3 (int32) |
| negative | -2 | -3 (int32) |
| decimal | 2.5 | Error 14 — $bitXor only supports int and long operands. |
| numeric string | "12" | Error 14 — $bitXor only supports int and long operands. |
| text | "hello" | Error 14 — $bitXor only supports int and long operands. |
| empty string | "" | Error 14 — $bitXor only supports int and long operands. |
| boolean | true | Error 14 — $bitXor only supports int and long operands. |
| false | false | Error 14 — $bitXor only supports int and long operands. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 14 — $bitXor only supports int and long operands. |
| decimal128 | {"$numberDecimal":"1.25"} | Error 14 — $bitXor only supports int and long operands. |
| empty array | [] | Error 14 — $bitXor only supports int and long operands. |
| numeric array | [1,2,3] | Error 14 — $bitXor only supports int and long operands. |
| mixed array | [1,null,"x",3] | Error 14 — $bitXor only supports int and long operands. |
| nested array | [[1,2],[3]] | Error 14 — $bitXor only supports int and long operands. |
| empty object | {} | Error 14 — $bitXor only supports int and long operands. |
| object | {"x":1} | Error 14 — $bitXor only supports int and long operands. |
| ISO date string | "2026-01-15T15:00:00Z" | Error 14 — $bitXor only supports int and long operands. |


</details>
