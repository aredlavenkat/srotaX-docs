# $log

## Definition

Computes a logarithm using the supplied base.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$log": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | Number whose logarithm is calculated. |
| `right` | Yes | Logarithm base. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Null/missing numeric operands return null. Finite decimal operands use decimal arithmetic and retain Decimal128-compatible results; nondecimal operands use the double calculation path. For binary operators, either decimal operand selects decimal calculation. Special values and all extreme exponents remain outside full parity certification. See [the mathematical fix batch](../operator-parity.md#further-mathematical-operators-61-fixes).

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 1.3219280948873624 (double) |
| numeric string | "12" | Error — $log number must resolve to a numeric value |
| text | "hello" | Error — $log number must resolve to a numeric value |
| boolean | true | Error — $log number must resolve to a numeric value |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $log number must resolve to a numeric value |
| empty array | [] | Error — $log number must resolve to a numeric value |
| numeric array | [1,2,3] | Error — $log number must resolve to a numeric value |
| object | {"x":1} | Error — $log number must resolve to a numeric value |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$log":[]} | Error — $log expects [number, base] |
| {"$log":{"unexpected":1}} | Error — $log expects [number, base] |

## Examples

Expression:
```json
{
  "$log": [
    8,
    2
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 3.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $log requires positive number and base != 1 |
| negative | -2 | Error — $log requires positive number and base != 1 |
| decimal | 2.5 | 1.3219280948873624 (double) |
| numeric string | "12" | Error — $log number must resolve to a numeric value |
| text | "hello" | Error — $log number must resolve to a numeric value |
| empty string | "" | Error — $log number must resolve to a numeric value |
| boolean | true | Error — $log number must resolve to a numeric value |
| false | false | Error — $log number must resolve to a numeric value |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $log number must resolve to a numeric value |
| decimal128 | {"$numberDecimal":"1.25"} | 0.3219280948873623478703194294893902 (decimal128) |
| empty array | [] | Error — $log number must resolve to a numeric value |
| numeric array | [1,2,3] | Error — $log number must resolve to a numeric value |
| mixed array | [1,null,"x",3] | Error — $log number must resolve to a numeric value |
| nested array | [[1,2],[3]] | Error — $log number must resolve to a numeric value |
| empty object | {} | Error — $log number must resolve to a numeric value |
| object | {"x":1} | Error — $log number must resolve to a numeric value |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $log number must resolve to a numeric value |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $log requires positive number and base != 1 |
| negative | -2 | Error — $log requires positive number and base != 1 |
| decimal | 2.5 | 2.26941239209809 (double) |
| numeric string | "12" | Error — $log base must resolve to a numeric value |
| text | "hello" | Error — $log base must resolve to a numeric value |
| empty string | "" | Error — $log base must resolve to a numeric value |
| boolean | true | Error — $log base must resolve to a numeric value |
| false | false | Error — $log base must resolve to a numeric value |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $log base must resolve to a numeric value |
| decimal128 | {"$numberDecimal":"1.25"} | 9.318851158516169628007195475350726 (decimal128) |
| empty array | [] | Error — $log base must resolve to a numeric value |
| numeric array | [1,2,3] | Error — $log base must resolve to a numeric value |
| mixed array | [1,null,"x",3] | Error — $log base must resolve to a numeric value |
| nested array | [[1,2],[3]] | Error — $log base must resolve to a numeric value |
| empty object | {} | Error — $log base must resolve to a numeric value |
| object | {"x":1} | Error — $log base must resolve to a numeric value |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $log base must resolve to a numeric value |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **41 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/log.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **9 exact BSON matches**, **32 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/log.json).

<!-- END MONGO PARITY -->
