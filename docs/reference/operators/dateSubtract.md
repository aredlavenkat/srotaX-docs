# $dateSubtract

## Definition

Subtracts a calendar amount and returns a date value.

**Expression operator** · Dates · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$dateSubtract": {
    "startDate": <startDate>,
    "unit": <unit>,
    "amount": <amount>,
    "timezone": <timezone>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `startDate` | Yes | Expression supplying the starting date. |
| `unit` | Yes | Time unit name, such as `"day"` or `"hour"`. See Supported values below. |
| `amount` | Yes | Number of time units to add or subtract. |
| `timezone` | No | Timezone name or offset used for the calendar operation, for example `"America/Toronto"` or `"+05:30"`. Defaults to UTC when omitted. |

## Supported values

`unit`: `"year"`, `"quarter"`, `"month"`, `"week"`, `"day"`, `"hour"`, `"minute"`, `"second"`, `"millisecond"`. Names are case-sensitive. An omitted timezone defaults to UTC for these named date operators. Where supported, `startOfWeek` defaults to Sunday and accepts full weekday names or three-letter abbreviations, case-insensitively.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Omitted required argument names and unknown options fail before value evaluation. Supplied null/missing values follow the results below. Date operands must already be supported date values; use `$toDate` for strings.

Date cases use JVM timezone `America/Toronto` and locale `en-IN`. Updated date extraction and named date operators default to UTC unless an explicit timezone is supplied.

For the `startDate` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| numeric string | "12" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| text | "hello" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| boolean | true | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768402800000'} (date) |
| empty array | [] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| numeric array | [1,2,3] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| object | {"x":1} | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$dateSubtract":[]} | Error — $dateSubtract requires named arguments |
| {"$dateSubtract":{"unexpected":1}} | Error 5166401 — Unrecognized argument to $dateSubtract: unexpected. Expected arguments are startDate, unit, amount, and optionally timezone. |

## Examples

Expression:
```json
{
  "$dateSubtract": {
    "startDate": {
      "$toDate": "2024-01-02T03:04:05.006Z"
    },
    "unit": "day",
    "amount": 1
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** {'$numberLong': '1704078245006'} (date).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `startDate`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| negative | -2 | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| decimal | 2.5 | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| numeric string | "12" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| text | "hello" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| empty string | "" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| boolean | true | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| false | false | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {'$numberLong': '1768402800000'} (date) |
| decimal128 | {"$numberDecimal":"1.25"} | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| empty array | [] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| numeric array | [1,2,3] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| mixed array | [1,null,"x",3] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| nested array | [[1,2],[3]] | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| empty object | {} | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| object | {"x":1} | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| ISO date string | "2026-01-15T15:00:00Z" | Error 5166403 — $dateSubtract requires startDate to be convertible to a date |
| omitted named argument | Argument removed | Error 5166402 — $dateSubtract requires startDate, unit, and amount to be present |

**Argument: `unit`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — unit must be a string |
| negative | -2 | Error — unit must be a string |
| decimal | 2.5 | Error — unit must be a string |
| numeric string | "12" | Error — Invalid date unit: 12 |
| text | "hello" | Error — Invalid date unit: hello |
| empty string | "" | Error — Invalid date unit:  |
| boolean | true | Error — unit must be a string |
| false | false | Error — unit must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — unit must be a string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — unit must be a string |
| empty array | [] | Error — unit must be a string |
| numeric array | [1,2,3] | Error — unit must be a string |
| mixed array | [1,null,"x",3] | Error — unit must be a string |
| nested array | [[1,2],[3]] | Error — unit must be a string |
| empty object | {} | Error — unit must be a string |
| object | {"x":1} | Error — unit must be a string |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Invalid date unit: 2026-01-15T15:00:00Z |
| omitted named argument | Argument removed | Error 5166402 — $dateSubtract requires startDate, unit, and amount to be present |

**Argument: `amount`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | {'$numberLong': '1704164645006'} (date) |
| negative | -2 | {'$numberLong': '1704337445006'} (date) |
| decimal | 2.5 | Error — amount must be an int64 |
| numeric string | "12" | Error — amount must be an integer |
| text | "hello" | Error — amount must be an integer |
| empty string | "" | Error — amount must be an integer |
| boolean | true | Error — amount must be an integer |
| false | false | Error — amount must be an integer |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — amount must be an integer |
| decimal128 | {"$numberDecimal":"1.25"} | Error — amount must be an int64 |
| empty array | [] | Error — amount must be an integer |
| numeric array | [1,2,3] | Error — amount must be an integer |
| mixed array | [1,null,"x",3] | Error — amount must be an integer |
| nested array | [[1,2],[3]] | Error — amount must be an integer |
| empty object | {} | Error — amount must be an integer |
| object | {"x":1} | Error — amount must be an integer |
| ISO date string | "2026-01-15T15:00:00Z" | Error — amount must be an integer |
| omitted named argument | Argument removed | Error 5166402 — $dateSubtract requires startDate, unit, and amount to be present |

**Argument: `timezone`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — timezone must be a string |
| negative | -2 | Error — timezone must be a string |
| decimal | 2.5 | Error — timezone must be a string |
| numeric string | "12" | Error — Invalid ID for region-based ZoneId, invalid format: 12 |
| text | "hello" | Error — Unknown time-zone ID: hello |
| empty string | "" | Error — Invalid ID for ZoneOffset, invalid format:  |
| boolean | true | Error — timezone must be a string |
| false | false | Error — timezone must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — timezone must be a string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — timezone must be a string |
| empty array | [] | Error — timezone must be a string |
| numeric array | [1,2,3] | Error — timezone must be a string |
| mixed array | [1,null,"x",3] | Error — timezone must be a string |
| nested array | [[1,2],[3]] | Error — timezone must be a string |
| empty object | {} | Error — timezone must be a string |
| object | {"x":1} | Error — timezone must be a string |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Invalid ID for region-based ZoneId, invalid format: 2026-01-15T15:00:00Z |
| omitted named argument | Argument removed | {'$numberLong': '1704078245006'} (date) |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **83 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/dateSubtract.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **13 exact BSON matches**, **70 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

20 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/dateSubtract.json).

<!-- END MONGO PARITY -->
