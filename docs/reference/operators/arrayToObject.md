# $arrayToObject

## Definition

Converts key/value entries into an object.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$arrayToObject": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

An argument list must contain exactly one expression (code 16020 otherwise). Use `[[]]` or `{ "$literal": [] }` to supply an empty array value; bare `[]` supplies no arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $arrayToObject expects an array of {k, v} objects. |
| numeric string | "12" | Error — $arrayToObject expects an array of {k, v} objects. |
| text | "hello" | Error — $arrayToObject expects an array of {k, v} objects. |
| boolean | true | Error — $arrayToObject expects an array of {k, v} objects. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $arrayToObject expects an array of {k, v} objects. |
| empty array | [] | {} |
| numeric array | [1,2,3] | Error — $arrayToObject elements must be objects with 'k' and 'v'. |
| object | {"x":1} | Error — $arrayToObject expects an array of {k, v} objects. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$arrayToObject":[]} | Error 16020 — Expression $arrayToObject takes exactly 1 arguments. 0 were passed in. |
| {"$arrayToObject":{"unexpected":1}} | Error — $arrayToObject expects an array of {k, v} objects. |

## Examples

Expression:
```json
{
  "$arrayToObject": {
    "$literal": [
      {
        "k": "a",
        "v": 1
      }
    ]
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** {"a":1}.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $arrayToObject expects an array of {k, v} objects. |
| negative | -2 | Error — $arrayToObject expects an array of {k, v} objects. |
| decimal | 2.5 | Error — $arrayToObject expects an array of {k, v} objects. |
| numeric string | "12" | Error — $arrayToObject expects an array of {k, v} objects. |
| text | "hello" | Error — $arrayToObject expects an array of {k, v} objects. |
| empty string | "" | Error — $arrayToObject expects an array of {k, v} objects. |
| boolean | true | Error — $arrayToObject expects an array of {k, v} objects. |
| false | false | Error — $arrayToObject expects an array of {k, v} objects. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $arrayToObject expects an array of {k, v} objects. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $arrayToObject expects an array of {k, v} objects. |
| empty array | [] | {} |
| numeric array | [1,2,3] | Error — $arrayToObject elements must be objects with 'k' and 'v'. |
| mixed array | [1,null,"x",3] | Error — $arrayToObject elements must be objects with 'k' and 'v'. |
| nested array | [[1,2],[3]] | Error — Object key must be a string |
| empty object | {} | Error — $arrayToObject expects an array of {k, v} objects. |
| object | {"x":1} | Error — $arrayToObject expects an array of {k, v} objects. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $arrayToObject expects an array of {k, v} objects. |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **22 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/arrayToObject.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **4 exact BSON matches**, **18 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

1 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/arrayToObject.json).

<!-- END MONGO PARITY -->
