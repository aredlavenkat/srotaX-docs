# $isoWeekYear

## Definition

Extracts iso week year using the host calendar.

**Expression operator** · Dates · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{ "$isoWeekYear": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Defaults to UTC independently of the host timezone/locale. Core also accepts `{date: <expression>, timezone: <expression>}`. A null/missing date, or a timezone expression that resolves to null/missing, returns null. Strings and numbers are not implicitly converted to dates; use `$toDate` explicitly.

Returns the ISO week-based year as int64 in the recorded reference cases.

Date cases use JVM timezone `America/Toronto` and locale `en-IN`. Updated date extraction and named date operators default to UTC unless an explicit timezone is supplied.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 16006 — can't convert from BSON type double to Date |
| numeric string | "12" | Error 16006 — can't convert from BSON type string to Date |
| text | "hello" | Error 16006 — can't convert from BSON type string to Date |
| boolean | true | Error 16006 — can't convert from BSON type bool to Date |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 2026 (int64) |
| empty array | [] | Error 16006 — can't convert from BSON type array to Date |
| numeric array | [1,2,3] | Error 16006 — can't convert from BSON type array to Date |
| object | {"x":1} | Error 16006 — can't convert from BSON type object to Date |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$isoWeekYear":[]} | Error 16020 — Expression $isoWeekYear takes exactly 1 arguments. 0 were passed in. |
| {"$isoWeekYear":{"unexpected":1}} | Error 16006 — can't convert from BSON type object to Date |

## Examples

Expression:
```json
{
  "$isoWeekYear": {
    "$toDate": "2024-01-02T03:04:05.006Z"
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 2024 (int64).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 16006 — can't convert from BSON type int to Date |
| negative | -2 | Error 16006 — can't convert from BSON type int to Date |
| decimal | 2.5 | Error 16006 — can't convert from BSON type double to Date |
| numeric string | "12" | Error 16006 — can't convert from BSON type string to Date |
| text | "hello" | Error 16006 — can't convert from BSON type string to Date |
| empty string | "" | Error 16006 — can't convert from BSON type string to Date |
| boolean | true | Error 16006 — can't convert from BSON type bool to Date |
| false | false | Error 16006 — can't convert from BSON type bool to Date |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | 2026 (int64) |
| decimal128 | {"$numberDecimal":"1.25"} | Error 16006 — can't convert from BSON type decimal to Date |
| empty array | [] | Error 16006 — can't convert from BSON type array to Date |
| numeric array | [1,2,3] | Error 16006 — can't convert from BSON type array to Date |
| mixed array | [1,null,"x",3] | Error 16006 — can't convert from BSON type array to Date |
| nested array | [[1,2],[3]] | Error 16006 — can't convert from BSON type array to Date |
| empty object | {} | Error 16006 — can't convert from BSON type object to Date |
| object | {"x":1} | Error 16006 — can't convert from BSON type object to Date |
| ISO date string | "2026-01-15T15:00:00Z" | Error 16006 — can't convert from BSON type string to Date |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **22 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/isoWeekYear.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **4 exact BSON matches**, **18 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

16 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/isoWeekYear.json).

<!-- END MONGO PARITY -->
