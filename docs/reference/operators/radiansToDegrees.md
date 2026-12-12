# $radiansToDegrees

## Definition

Computes conversion from radians to degrees.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$radiansToDegrees": <expression> }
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
| decimal | 2.5 | 143.2394487827058 (double) |
| numeric string | "12" | Error — $radiansToDegrees expects a numeric input. |
| text | "hello" | Error — $radiansToDegrees expects a numeric input. |
| boolean | true | Error — $radiansToDegrees expects a numeric input. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $radiansToDegrees expects a numeric input. |
| empty array | [] | Error — $radiansToDegrees expects a numeric input. |
| numeric array | [1,2,3] | Error — $radiansToDegrees expects a numeric input. |
| object | {"x":1} | Error — $radiansToDegrees expects a numeric input. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$radiansToDegrees":[]} | Error — $radiansToDegrees expects a numeric input. |
| {"$radiansToDegrees":{"unexpected":1}} | Error — $radiansToDegrees expects a numeric input. |

## Examples

Expression:
```json
{
  "$radiansToDegrees": 0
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
| negative | -2 | -114.59155902616465 (double) |
| decimal | 2.5 | 143.2394487827058 (double) |
| numeric string | "12" | Error — $radiansToDegrees expects a numeric input. |
| text | "hello" | Error — $radiansToDegrees expects a numeric input. |
| empty string | "" | Error — $radiansToDegrees expects a numeric input. |
| boolean | true | Error — $radiansToDegrees expects a numeric input. |
| false | false | Error — $radiansToDegrees expects a numeric input. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $radiansToDegrees expects a numeric input. |
| decimal128 | {"$numberDecimal":"1.25"} | 71.61972439135290109599769351763146 (decimal128) |
| empty array | [] | Error — $radiansToDegrees expects a numeric input. |
| numeric array | [1,2,3] | Error — $radiansToDegrees expects a numeric input. |
| mixed array | [1,null,"x",3] | Error — $radiansToDegrees expects a numeric input. |
| nested array | [[1,2],[3]] | Error — $radiansToDegrees expects a numeric input. |
| empty object | {} | Error — $radiansToDegrees expects a numeric input. |
| object | {"x":1} | Error — $radiansToDegrees expects a numeric input. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $radiansToDegrees expects a numeric input. |


</details>
