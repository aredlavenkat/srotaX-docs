# $getField

## Definition

Reads a named field from an explicit object.

**Expression operator** · Objects · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$getField": {
    "field": <field>,
    "input": <input>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `field` | Yes | Expression supplying the field name to read or change. |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `field` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error — $getField requires a string field |
| missing | Field absent | Error — $getField requires a string field |
| decimal | 2.5 | Error — $getField requires a string field |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| boolean | true | Error — $getField requires a string field |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $getField requires a string field |
| empty array | [] | Error — $getField requires a string field |
| numeric array | [1,2,3] | Error — $getField requires a string field |
| object | {"x":1} | Error — $getField requires a string field |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$getField":[]} | Error — $getField requires 'field' and 'input' keys. |
| {"$getField":{"unexpected":1}} | Error — $getField requires 'field' and 'input' keys. |

## Examples

Expression:
```json
{
  "$getField": {
    "field": "a",
    "input": {
      "a": 1
    }
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 1 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `field`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $getField requires a string field |
| missing | Field absent | Error — $getField requires a string field |
| zero | 0 | Error — $getField requires a string field |
| negative | -2 | Error — $getField requires a string field |
| decimal | 2.5 | Error — $getField requires a string field |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| empty string | "" | Missing (field omitted) |
| boolean | true | Error — $getField requires a string field |
| false | false | Error — $getField requires a string field |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $getField requires a string field |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $getField requires a string field |
| empty array | [] | Error — $getField requires a string field |
| numeric array | [1,2,3] | Error — $getField requires a string field |
| mixed array | [1,null,"x",3] | Error — $getField requires a string field |
| nested array | [[1,2],[3]] | Error — $getField requires a string field |
| empty object | {} | Error — $getField requires a string field |
| object | {"x":1} | Error — $getField requires a string field |
| ISO date string | "2026-01-15T15:00:00Z" | Missing (field omitted) |
| omitted named argument | Argument removed | Error — $getField requires 'field' and 'input' keys. |

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | Missing (field omitted) |
| zero | 0 | Missing (field omitted) |
| negative | -2 | Missing (field omitted) |
| decimal | 2.5 | Missing (field omitted) |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| empty string | "" | Missing (field omitted) |
| boolean | true | Missing (field omitted) |
| false | false | Missing (field omitted) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Missing (field omitted) |
| decimal128 | {"$numberDecimal":"1.25"} | Missing (field omitted) |
| empty array | [] | Missing (field omitted) |
| numeric array | [1,2,3] | Missing (field omitted) |
| mixed array | [1,null,"x",3] | Missing (field omitted) |
| nested array | [[1,2],[3]] | Missing (field omitted) |
| empty object | {} | Missing (field omitted) |
| object | {"x":1} | Missing (field omitted) |
| ISO date string | "2026-01-15T15:00:00Z" | Missing (field omitted) |
| omitted named argument | Argument removed | Error — $getField requires 'field' and 'input' keys. |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$getField": {
    "field": "b",
    "input": {
      "a": 1
    }
  }
}
```

Input:
```json
{}
```

**SrotaX:** Missing (field omitted).

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **44 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/getField.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **25 exact BSON matches**, **19 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/getField.json).

<!-- END MONGO PARITY -->
