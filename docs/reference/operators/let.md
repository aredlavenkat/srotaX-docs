# $let

## Definition

Evaluates an expression with locally bound variables.

**Expression operator** · Conditional · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{
  "$let": {
    "vars": <vars>,
    "in": <in>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `vars` | Yes | Object mapping variable names to expressions. Reference each variable as `$$name` inside `in`. |
| `in` | Yes | Expression evaluated within the operator’s variable scope. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `vars` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 17276 — Use of undefined variable: a |
| missing | Field absent | Error 17276 — Use of undefined variable: a |
| decimal | 2.5 | Error 17276 — Use of undefined variable: a |
| numeric string | "12" | Error 17276 — Use of undefined variable: a |
| text | "hello" | Error 17276 — Use of undefined variable: a |
| boolean | true | Error 17276 — Use of undefined variable: a |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17276 — Use of undefined variable: a |
| empty array | [] | Error 17276 — Use of undefined variable: a |
| numeric array | [1,2,3] | Error 17276 — Use of undefined variable: a |
| object | {"x":1} | Error 17276 — Use of undefined variable: a |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$let":[]} | Error — $let expects an object with 'vars' and 'in' |
| {"$let":{"unexpected":1}} | Error — $let requires an 'in' expression |

## Examples

Expression:
```json
{
  "$let": {
    "vars": {
      "a": 2
    },
    "in": "$$a"
  }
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

**Argument: `vars`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 17276 — Use of undefined variable: a |
| missing | Field absent | Error 17276 — Use of undefined variable: a |
| zero | 0 | Error 17276 — Use of undefined variable: a |
| negative | -2 | Error 17276 — Use of undefined variable: a |
| decimal | 2.5 | Error 17276 — Use of undefined variable: a |
| numeric string | "12" | Error 17276 — Use of undefined variable: a |
| text | "hello" | Error 17276 — Use of undefined variable: a |
| empty string | "" | Error 17276 — Use of undefined variable: a |
| boolean | true | Error 17276 — Use of undefined variable: a |
| false | false | Error 17276 — Use of undefined variable: a |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17276 — Use of undefined variable: a |
| decimal128 | {"$numberDecimal":"1.25"} | Error 17276 — Use of undefined variable: a |
| empty array | [] | Error 17276 — Use of undefined variable: a |
| numeric array | [1,2,3] | Error 17276 — Use of undefined variable: a |
| mixed array | [1,null,"x",3] | Error 17276 — Use of undefined variable: a |
| nested array | [[1,2],[3]] | Error 17276 — Use of undefined variable: a |
| empty object | {} | Error 17276 — Use of undefined variable: a |
| object | {"x":1} | Error 17276 — Use of undefined variable: a |
| ISO date string | "2026-01-15T15:00:00Z" | Error 17276 — Use of undefined variable: a |
| omitted named argument | Argument removed | Error 17276 — Use of undefined variable: a |

**Argument: `in`**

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
| omitted named argument | Argument removed | Error — $let requires an 'in' expression |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$let": {
    "vars": {
      "total": 5
    },
    "in": {
      "$add": [
        "$$total",
        2
      ]
    }
  }
}
```

Input:
```json
{}
```

**SrotaX:** 7 (int32).

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **44 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/let.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **21 exact BSON matches**, **23 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/let.json).

<!-- END MONGO PARITY -->
