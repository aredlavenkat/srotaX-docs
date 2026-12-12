# $substrCP

## Definition

Extracts text using Unicode code-point indexes.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$substrCP": [ <input>, <start>, <length> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `start` | Yes | Starting position or lower bound. See the syntax and examples for this operator. |
| `length` | Yes | Number of bytes or characters to return, depending on the operator. |

Arguments are positional: keep the order shown. The authoring signature accepts 3–3 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Tested numeric and date inputs are converted to strings. Null/missing becomes an empty string; boolean and container inputs remain rejected. Full locale/collation and numeric-format edge parity is not certified.

Uses Unicode code-point positions. Start and length must be nonnegative, exactly representable int32 values; fractional or out-of-range values fail.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| decimal | 2.5 | ".5" |
| numeric string | "12" | "2" |
| text | "hello" | "ell" |
| boolean | true | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "026" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$substrCP":[]} | Error — $substrCP requires [string, start, length] |
| {"$substrCP":{"unexpected":1}} | Error — $substrCP requires [string, start, length] |

## Examples

Expression:
```json
{
  "$substrCP": [
    "hello",
    1,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** "ell".

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| zero | 0 | "" |
| negative | -2 | "2" |
| decimal | 2.5 | ".5" |
| numeric string | "12" | "2" |
| text | "hello" | "ell" |
| empty string | "" | "" |
| boolean | true | Error — Cannot coerce value to string |
| false | false | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "026" |
| decimal128 | {"$numberDecimal":"1.25"} | ".25" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| mixed array | [1,null,"x",3] | Error — Cannot coerce value to string |
| nested array | [[1,2],[3]] | Error — Cannot coerce value to string |
| empty object | {} | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |
| ISO date string | "2026-01-15T15:00:00Z" | "026" |

**Argument: `start[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Substring index and length must be numeric |
| missing | Field absent | Error — Substring index and length must be numeric |
| zero | 0 | "hel" |
| negative | -2 | Error 34455 — $substrCP: the starting index must be nonnegative integer. |
| decimal | 2.5 | Error 34451 — $substrCP: starting index cannot be represented as a 32-bit integral value: 2.5 |
| numeric string | "12" | Error — Substring index and length must be numeric |
| text | "hello" | Error — Substring index and length must be numeric |
| empty string | "" | Error — Substring index and length must be numeric |
| boolean | true | Error — Substring index and length must be numeric |
| false | false | Error — Substring index and length must be numeric |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Substring index and length must be numeric |
| decimal128 | {"$numberDecimal":"1.25"} | Error 34451 — $substrCP: starting index cannot be represented as a 32-bit integral value: 1.25 |
| empty array | [] | Error — Substring index and length must be numeric |
| numeric array | [1,2,3] | Error — Substring index and length must be numeric |
| mixed array | [1,null,"x",3] | Error — Substring index and length must be numeric |
| nested array | [[1,2],[3]] | Error — Substring index and length must be numeric |
| empty object | {} | Error — Substring index and length must be numeric |
| object | {"x":1} | Error — Substring index and length must be numeric |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Substring index and length must be numeric |

**Argument: `length[2]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Substring index and length must be numeric |
| missing | Field absent | Error — Substring index and length must be numeric |
| zero | 0 | "" |
| negative | -2 | Error 34454 — $substrCP: length must be a nonnegative integer. |
| decimal | 2.5 | Error 34453 — $substrCP: length cannot be represented as a 32-bit integral value: 2.5 |
| numeric string | "12" | Error — Substring index and length must be numeric |
| text | "hello" | Error — Substring index and length must be numeric |
| empty string | "" | Error — Substring index and length must be numeric |
| boolean | true | Error — Substring index and length must be numeric |
| false | false | Error — Substring index and length must be numeric |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Substring index and length must be numeric |
| decimal128 | {"$numberDecimal":"1.25"} | Error 34453 — $substrCP: length cannot be represented as a 32-bit integral value: 1.25 |
| empty array | [] | Error — Substring index and length must be numeric |
| numeric array | [1,2,3] | Error — Substring index and length must be numeric |
| mixed array | [1,null,"x",3] | Error — Substring index and length must be numeric |
| nested array | [[1,2],[3]] | Error — Substring index and length must be numeric |
| empty object | {} | Error — Substring index and length must be numeric |
| object | {"x":1} | Error — Substring index and length must be numeric |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Substring index and length must be numeric |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **60 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/substrCP.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **14 exact BSON matches**, **46 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

6 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/substrCP.json).

<!-- END MONGO PARITY -->
