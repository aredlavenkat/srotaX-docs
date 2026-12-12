# $asinh

## Definition

Computes inverse hyperbolic sine.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$asinh": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Null/missing numeric operands return null. Finite decimal operands use decimal arithmetic and retain Decimal128-compatible results; nondecimal operands use the double calculation path. For binary operators, either decimal operand selects decimal calculation. Special values and all extreme exponents remain outside full parity certification. See [the mathematical fix batch](../operator-parity.md#further-mathematical-operators-61-fixes).

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 1.6472311463710958 (double) |
| numeric string | "12" | Error — $asinh expects a numeric argument |
| text | "hello" | Error — $asinh expects a numeric argument |
| boolean | true | Error — $asinh expects a numeric argument |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $asinh expects a numeric argument |
| empty array | [] | Error — $asinh expects a numeric argument |
| numeric array | [1,2,3] | Error — $asinh expects a numeric argument |
| object | {"x":1} | Error — $asinh expects a numeric argument |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$asinh":[]} | Error — $asinh expects a numeric argument |
| {"$asinh":{"unexpected":1}} | Error — $asinh expects a numeric argument |

## Examples

Expression:
```json
{
  "$asinh": 0
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 0.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0.0 (double) |
| negative | -2 | -1.4436354751788099 (double) |
| decimal | 2.5 | 1.6472311463710958 (double) |
| numeric string | "12" | Error — $asinh expects a numeric argument |
| text | "hello" | Error — $asinh expects a numeric argument |
| empty string | "" | Error — $asinh expects a numeric argument |
| boolean | true | Error — $asinh expects a numeric argument |
| false | false | Error — $asinh expects a numeric argument |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $asinh expects a numeric argument |
| decimal128 | {"$numberDecimal":"1.25"} | 1.047593012649258735898321233968753 (decimal128) |
| empty array | [] | Error — $asinh expects a numeric argument |
| numeric array | [1,2,3] | Error — $asinh expects a numeric argument |
| mixed array | [1,null,"x",3] | Error — $asinh expects a numeric argument |
| nested array | [[1,2],[3]] | Error — $asinh expects a numeric argument |
| empty object | {} | Error — $asinh expects a numeric argument |
| object | {"x":1} | Error — $asinh expects a numeric argument |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $asinh expects a numeric argument |


</details>
