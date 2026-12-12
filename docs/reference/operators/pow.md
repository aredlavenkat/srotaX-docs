# $pow

## Definition

Raises the first number to the second power.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$pow": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | Base expression. |
| `right` | Yes | Exponent expression. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 15.625 (double) |
| numeric string | "12" | Error 28762 — $pow's base must be numeric, not string |
| text | "hello" | Error 28762 — $pow's base must be numeric, not string |
| boolean | true | Error 28762 — $pow's base must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28762 — $pow's base must be numeric, not date |
| empty array | [] | Error 28762 — $pow's base must be numeric, not array |
| numeric array | [1,2,3] | Error 28762 — $pow's base must be numeric, not array |
| object | {"x":1} | Error 28762 — $pow's base must be numeric, not object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$pow":[]} | Error 16020 — Expression $pow takes exactly 2 arguments. 0 were passed in. |
| {"$pow":{"unexpected":1}} | Error 16020 — Expression $pow takes exactly 2 arguments. 1 were passed in. |

## Examples

Expression:
```json
{
  "$pow": [
    2,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 8 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (int32) |
| negative | -2 | -8 (int32) |
| decimal | 2.5 | 15.625 (double) |
| numeric string | "12" | Error 28762 — $pow's base must be numeric, not string |
| text | "hello" | Error 28762 — $pow's base must be numeric, not string |
| empty string | "" | Error 28762 — $pow's base must be numeric, not string |
| boolean | true | Error 28762 — $pow's base must be numeric, not bool |
| false | false | Error 28762 — $pow's base must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28762 — $pow's base must be numeric, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 1.953125 (decimal128) |
| empty array | [] | Error 28762 — $pow's base must be numeric, not array |
| numeric array | [1,2,3] | Error 28762 — $pow's base must be numeric, not array |
| mixed array | [1,null,"x",3] | Error 28762 — $pow's base must be numeric, not array |
| nested array | [[1,2],[3]] | Error 28762 — $pow's base must be numeric, not array |
| empty object | {} | Error 28762 — $pow's base must be numeric, not object |
| object | {"x":1} | Error 28762 — $pow's base must be numeric, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28762 — $pow's base must be numeric, not string |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 1 (int32) |
| negative | -2 | 0.25 (double) |
| decimal | 2.5 | 5.65685424949238 (double) |
| numeric string | "12" | Error 28763 — $pow's exponent must be numeric, not string |
| text | "hello" | Error 28763 — $pow's exponent must be numeric, not string |
| empty string | "" | Error 28763 — $pow's exponent must be numeric, not string |
| boolean | true | Error 28763 — $pow's exponent must be numeric, not bool |
| false | false | Error 28763 — $pow's exponent must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28763 — $pow's exponent must be numeric, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 2.378414230005442133434999941120952 (decimal128) |
| empty array | [] | Error 28763 — $pow's exponent must be numeric, not array |
| numeric array | [1,2,3] | Error 28763 — $pow's exponent must be numeric, not array |
| mixed array | [1,null,"x",3] | Error 28763 — $pow's exponent must be numeric, not array |
| nested array | [[1,2],[3]] | Error 28763 — $pow's exponent must be numeric, not array |
| empty object | {} | Error 28763 — $pow's exponent must be numeric, not object |
| object | {"x":1} | Error 28763 — $pow's exponent must be numeric, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28763 — $pow's exponent must be numeric, not string |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **41 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/pow.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **11 exact BSON matches**, **28 both rejected**, **2 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 2 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

28 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

<details markdown="1">
<summary>Show intentionally ignored differences</summary>

| Tested case | SrotaX | MongoDB |
| --- | --- | --- |
| left[0] / decimal128 | 1.953125 (decimal128) | 1.953125000000000000000000000000000 (decimal128) |
| right[1] / decimal | 5.65685424949238 (double) | 5.656854249492381 (double) |

</details>

[Download full comparison evidence](../../downloads/operator-parity/pow.json).

<!-- END MONGO PARITY -->
