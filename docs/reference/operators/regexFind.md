# $regexFind

## Definition

Finds the first regex match and its UTF-16 index.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$regexFind": {
    "input": <input>,
    "regex": <regex>,
    "options": <options>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `regex` | Yes | Regular-expression pattern to search for. |
| `options` | No | Regex option string. See Supported values below. |

## Supported values

`options` accepts any combination of `i` (case-insensitive), `m` (multiline anchors), `s` (dot matches newlines), and `x` (ignore pattern whitespace/comments). Omit it or use `""` for no flags. Patterns use Java regular-expression behavior.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Null/missing input or pattern returns null. Null/missing options act as omitted options. Required arguments and invalid types, flags and patterns remain validated. Java regex is not full MongoDB PCRE compatibility.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $regexFind input must be a string |
| numeric string | "12" | null |
| text | "hello" | null |
| boolean | true | Error — $regexFind input must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $regexFind input must be a string |
| empty array | [] | Error — $regexFind input must be a string |
| numeric array | [1,2,3] | Error — $regexFind input must be a string |
| object | {"x":1} | Error — $regexFind input must be a string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$regexFind":[]} | Error — $regexFind requires input and regex |
| {"$regexFind":{"unexpected":1}} | Error — $regexFind requires input and regex |

## Examples

Expression:
```json
{
  "$regexFind": {
    "input": "abc",
    "regex": "ab"
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** {"match":"ab","captures":[],"idx":0}.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $regexFind input must be a string |
| negative | -2 | Error — $regexFind input must be a string |
| decimal | 2.5 | Error — $regexFind input must be a string |
| numeric string | "12" | null |
| text | "hello" | null |
| empty string | "" | null |
| boolean | true | Error — $regexFind input must be a string |
| false | false | Error — $regexFind input must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $regexFind input must be a string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $regexFind input must be a string |
| empty array | [] | Error — $regexFind input must be a string |
| numeric array | [1,2,3] | Error — $regexFind input must be a string |
| mixed array | [1,null,"x",3] | Error — $regexFind input must be a string |
| nested array | [[1,2],[3]] | Error — $regexFind input must be a string |
| empty object | {} | Error — $regexFind input must be a string |
| object | {"x":1} | Error — $regexFind input must be a string |
| ISO date string | "2026-01-15T15:00:00Z" | null |
| omitted named argument | Argument removed | Error — $regexFind requires input and regex |

**Argument: `regex`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $regexFind regex must be a string |
| negative | -2 | Error — $regexFind regex must be a string |
| decimal | 2.5 | Error — $regexFind regex must be a string |
| numeric string | "12" | null |
| text | "hello" | null |
| empty string | "" | {"match":"","captures":[],"idx":0} |
| boolean | true | Error — $regexFind regex must be a string |
| false | false | Error — $regexFind regex must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $regexFind regex must be a string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $regexFind regex must be a string |
| empty array | [] | Error — $regexFind regex must be a string |
| numeric array | [1,2,3] | Error — $regexFind regex must be a string |
| mixed array | [1,null,"x",3] | Error — $regexFind regex must be a string |
| nested array | [[1,2],[3]] | Error — $regexFind regex must be a string |
| empty object | {} | Error — $regexFind regex must be a string |
| object | {"x":1} | Error — $regexFind regex must be a string |
| ISO date string | "2026-01-15T15:00:00Z" | null |
| omitted named argument | Argument removed | Error — $regexFind requires input and regex |

**Argument: `options`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | {"match":"ab","captures":[],"idx":0} |
| missing | Field absent | {"match":"ab","captures":[],"idx":0} |
| zero | 0 | Error — $regexFind options must be a string |
| negative | -2 | Error — $regexFind options must be a string |
| decimal | 2.5 | Error — $regexFind options must be a string |
| numeric string | "12" | Error — Unsupported regex option |
| text | "hello" | Error — Unsupported regex option |
| empty string | "" | {"match":"ab","captures":[],"idx":0} |
| boolean | true | Error — $regexFind options must be a string |
| false | false | Error — $regexFind options must be a string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $regexFind options must be a string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $regexFind options must be a string |
| empty array | [] | Error — $regexFind options must be a string |
| numeric array | [1,2,3] | Error — $regexFind options must be a string |
| mixed array | [1,null,"x",3] | Error — $regexFind options must be a string |
| nested array | [[1,2],[3]] | Error — $regexFind options must be a string |
| empty object | {} | Error — $regexFind options must be a string |
| object | {"x":1} | Error — $regexFind options must be a string |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Unsupported regex option |
| omitted named argument | Argument removed | {"match":"ab","captures":[],"idx":0} |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **63 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/regexFind.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **11 exact BSON matches**, **46 both rejected**, **0 value/type/acceptance differences**, **6 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 6 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

<details markdown="1">
<summary>Show intentionally ignored differences</summary>

| Tested case | SrotaX | MongoDB |
| --- | --- | --- |
| all / baseline | {"match":"ab","captures":[],"idx":0} | {"match":"ab","idx":0,"captures":[]} |
| regex / empty string | {"match":"","captures":[],"idx":0} | {"match":"","idx":0,"captures":[]} |
| options / null | {"match":"ab","captures":[],"idx":0} | {"match":"ab","idx":0,"captures":[]} |
| options / missing | {"match":"ab","captures":[],"idx":0} | {"match":"ab","idx":0,"captures":[]} |
| options / empty string | {"match":"ab","captures":[],"idx":0} | {"match":"ab","idx":0,"captures":[]} |
| options / omitted named argument | {"match":"ab","captures":[],"idx":0} | {"match":"ab","idx":0,"captures":[]} |

</details>

[Download full comparison evidence](../../downloads/operator-parity/regexFind.json).

<!-- END MONGO PARITY -->
