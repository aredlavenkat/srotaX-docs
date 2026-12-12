# $allElementsTrue

## Definition

Tests whether every array value is truthy under MongoDB coercion.

**Expression operator** · Sets · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$allElementsTrue": [ <array> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `array` | Yes | Expression supplying the source array. |

Arguments are positional: keep the order shown. The authoring signature accepts 1–1 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `array` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 17040 — $allElementsTrue's argument must be an array, but is null |
| missing | Field absent | Error 17040 — $allElementsTrue's argument must be an array, but is missing |
| decimal | 2.5 | Error 17040 — $allElementsTrue's argument must be an array, but is double |
| numeric string | "12" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| text | "hello" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| boolean | true | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17040 — $allElementsTrue's argument must be an array, but is date |
| empty array | [] | true |
| numeric array | [1,2,3] | true |
| object | {"x":1} | Error 17040 — $allElementsTrue's argument must be an array, but is object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$allElementsTrue":[]} | Error 16020 — Expression $allElementsTrue takes exactly 1 arguments. 0 were passed in. |
| {"$allElementsTrue":{"unexpected":1}} | Error 17040 — $allElementsTrue's argument must be an array, but is object |

## Examples

Expression:
```json
{
  "$allElementsTrue": [
    [
      true,
      false
    ]
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** false.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `array[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 17040 — $allElementsTrue's argument must be an array, but is null |
| missing | Field absent | Error 17040 — $allElementsTrue's argument must be an array, but is missing |
| zero | 0 | Error 17040 — $allElementsTrue's argument must be an array, but is int |
| negative | -2 | Error 17040 — $allElementsTrue's argument must be an array, but is int |
| decimal | 2.5 | Error 17040 — $allElementsTrue's argument must be an array, but is double |
| numeric string | "12" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| text | "hello" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| empty string | "" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| boolean | true | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| false | false | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17040 — $allElementsTrue's argument must be an array, but is date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 17040 — $allElementsTrue's argument must be an array, but is decimal |
| empty array | [] | true |
| numeric array | [1,2,3] | true |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | true |
| empty object | {} | Error 17040 — $allElementsTrue's argument must be an array, but is object |
| object | {"x":1} | Error 17040 — $allElementsTrue's argument must be an array, but is object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 17040 — $allElementsTrue's argument must be an array, but is string |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **22 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/allElementsTrue.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **5 exact BSON matches**, **17 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

17 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/allElementsTrue.json).

<!-- END MONGO PARITY -->
