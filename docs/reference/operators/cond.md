# $cond

## Definition

Evaluates Mongo truthiness and lazily returns the selected branch.

**Expression operator** · Conditional · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$cond": [ <if>, <then>, <else> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `if` | Yes | Condition expression that selects the result branch. |
| `then` | Yes | Result expression selected when the condition is true. |
| `else` | Yes | Result expression selected when the condition is false. |

Arguments are positional: keep the order shown. The authoring signature accepts 3–3 arguments.

**Accepted optimizer difference:** for `{"$cond":[1,"yes",{"$divide":[1,0]}]}`, Core returns `"yes"` by short-circuiting. Recorded MongoDB 9.0.4 fails during optimization with code 2. This specific case is intentionally excluded from actionable counts; runtime behavior is unchanged. Other conditional differences remain actionable.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `if` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | "no" |
| missing | Field absent | "no" |
| decimal | 2.5 | "yes" |
| numeric string | "12" | "yes" |
| text | "hello" | "yes" |
| boolean | true | "yes" |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "yes" |
| empty array | [] | "yes" |
| numeric array | [1,2,3] | "yes" |
| object | {"x":1} | "yes" |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$cond":[]} | Error — $cond requires {if, then, else} or an array of three arguments |
| {"$cond":{"unexpected":1}} | Error — $cond requires exactly if, then and else |

## Examples

Expression:
```json
{
  "$cond": [
    true,
    "yes",
    "no"
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** "yes".

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `if[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | "no" |
| missing | Field absent | "no" |
| zero | 0 | "no" |
| negative | -2 | "yes" |
| decimal | 2.5 | "yes" |
| numeric string | "12" | "yes" |
| text | "hello" | "yes" |
| empty string | "" | "yes" |
| boolean | true | "yes" |
| false | false | "no" |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "yes" |
| decimal128 | {"$numberDecimal":"1.25"} | "yes" |
| empty array | [] | "yes" |
| numeric array | [1,2,3] | "yes" |
| mixed array | [1,null,"x",3] | "yes" |
| nested array | [[1,2],[3]] | "yes" |
| empty object | {} | "yes" |
| object | {"x":1} | "yes" |
| ISO date string | "2026-01-15T15:00:00Z" | "yes" |

**Argument: `then[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | Missing (field omitted) |
| zero | 0 | 0 (int32) |
| negative | -2 | -2 (int32) |
| decimal | 2.5 | 2.5 (double) |
| numeric string | "12" | "12" |
| text | "hello" | "hello" |
| empty string | "" | "" |
| boolean | true | true |
| false | false | false |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768489200000'} (date) |
| decimal128 | {"$numberDecimal":"1.25"} | 1.25 (decimal128) |
| empty array | [] | [] |
| numeric array | [1,2,3] | [1,2,3] |
| mixed array | [1,null,"x",3] | [1,null,"x",3] |
| nested array | [[1,2],[3]] | [[1,2],[3]] |
| empty object | {} | {} |
| object | {"x":1} | {"x":1} |
| ISO date string | "2026-01-15T15:00:00Z" | "2026-01-15T15:00:00Z" |

**Argument: `else[2]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | "yes" |
| missing | Field absent | "yes" |
| zero | 0 | "yes" |
| negative | -2 | "yes" |
| decimal | 2.5 | "yes" |
| numeric string | "12" | "yes" |
| text | "hello" | "yes" |
| empty string | "" | "yes" |
| boolean | true | "yes" |
| false | false | "yes" |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "yes" |
| decimal128 | {"$numberDecimal":"1.25"} | "yes" |
| empty array | [] | "yes" |
| numeric array | [1,2,3] | "yes" |
| mixed array | [1,null,"x",3] | "yes" |
| nested array | [[1,2],[3]] | "yes" |
| empty object | {} | "yes" |
| object | {"x":1} | "yes" |
| ISO date string | "2026-01-15T15:00:00Z" | "yes" |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$cond": [
    1,
    "yes",
    {
      "$divide": [
        1,
        0
      ]
    }
  ]
}
```

Input:
```json
{}
```

**SrotaX:** "yes".

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **61 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/cond.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **58 exact BSON matches**, **2 both rejected**, **1 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 1 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

<details markdown="1">
<summary>Show intentionally ignored differences</summary>

| Tested case | SrotaX | MongoDB |
| --- | --- | --- |
| all / boundary example | "yes" | Error 2 — Failed to optimize pipeline :: caused by :: can't $divide by zero |

</details>

[Download full comparison evidence](../../downloads/operator-parity/cond.json).

<!-- END MONGO PARITY -->
