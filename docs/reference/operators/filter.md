# $filter

## Definition

Keeps array elements whose condition is truthy, with an optional positive limit.

**Expression operator** · Arrays · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{
  "$filter": {
    "input": <input>,
    "as": <as>,
    "cond": <cond>,
    "limit": <limit>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `as` | No | Literal variable name for the current array item; defaults to `"this"`. Refer to it as `$$name` in the nested expression. |
| `cond` | Yes | Condition evaluated for each array item. Items with a matching condition are retained. |
| `limit` | No | Optional maximum matching items. Use a positive integral value; null or omission means no limit. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 28651 — input to $filter must be an array not double |
| numeric string | "12" | Error 28651 — input to $filter must be an array not string |
| text | "hello" | Error 28651 — input to $filter must be an array not string |
| boolean | true | Error 28651 — input to $filter must be an array not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28651 — input to $filter must be an array not date |
| empty array | [] | [] |
| numeric array | [1,2,3] | [2,3] |
| object | {"x":1} | Error 28651 — input to $filter must be an array not object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$filter":[]} | Error 28646 — $filter only supports an object as its argument |
| {"$filter":{"unexpected":1}} | Error 28647 — Unrecognized parameter to $filter: unexpected |

## Examples

Expression:
```json
{
  "$filter": {
    "input": [
      1,
      2
    ],
    "as": "x",
    "cond": {
      "$gt": [
        "$$x",
        1
      ]
    }
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [2].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 28651 — input to $filter must be an array not int |
| negative | -2 | Error 28651 — input to $filter must be an array not int |
| decimal | 2.5 | Error 28651 — input to $filter must be an array not double |
| numeric string | "12" | Error 28651 — input to $filter must be an array not string |
| text | "hello" | Error 28651 — input to $filter must be an array not string |
| empty string | "" | Error 28651 — input to $filter must be an array not string |
| boolean | true | Error 28651 — input to $filter must be an array not bool |
| false | false | Error 28651 — input to $filter must be an array not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28651 — input to $filter must be an array not date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 28651 — input to $filter must be an array not decimal |
| empty array | [] | [] |
| numeric array | [1,2,3] | [2,3] |
| mixed array | [1,null,"x",3] | ["x",3] |
| nested array | [[1,2],[3]] | [[1,2],[3]] |
| empty object | {} | Error 28651 — input to $filter must be an array not object |
| object | {"x":1} | Error 28651 — input to $filter must be an array not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28651 — input to $filter must be an array not string |
| omitted named argument | Argument removed | Error 28648 — Missing 'input' parameter to $filter |

**Argument: `as`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 9 — empty variable names are not allowed |
| zero | 0 | Error 9 — empty variable names are not allowed |
| negative | -2 | Error 9 — empty variable names are not allowed |
| decimal | 2.5 | Error 9 — empty variable names are not allowed |
| numeric string | "12" | Error 9 — '12' starts with an invalid character for a user variable name |
| text | "hello" | Error 17276 — Use of undefined variable: x |
| empty string | "" | Error 9 — empty variable names are not allowed |
| boolean | true | Error 9 — empty variable names are not allowed |
| false | false | Error 9 — empty variable names are not allowed |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 9 — empty variable names are not allowed |
| decimal128 | {"$numberDecimal":"1.25"} | Error 9 — empty variable names are not allowed |
| empty array | [] | Error 9 — empty variable names are not allowed |
| numeric array | [1,2,3] | Error 9 — empty variable names are not allowed |
| mixed array | [1,null,"x",3] | Error 9 — empty variable names are not allowed |
| nested array | [[1,2],[3]] | Error 9 — empty variable names are not allowed |
| empty object | {} | Error 9 — empty variable names are not allowed |
| object | {"x":1} | Error 9 — empty variable names are not allowed |
| ISO date string | "2026-01-15T15:00:00Z" | Error 9 — '2026-01-15T15:00:00Z' starts with an invalid character for a user variable name |
| omitted named argument | Argument removed | Error 17276 — Use of undefined variable: x |

**Argument: `cond`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | [] |
| missing | Field absent | [] |
| zero | 0 | [] |
| negative | -2 | [1,2] |
| decimal | 2.5 | [1,2] |
| numeric string | "12" | [1,2] |
| text | "hello" | [1,2] |
| empty string | "" | [1,2] |
| boolean | true | [1,2] |
| false | false | [] |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | [1,2] |
| decimal128 | {"$numberDecimal":"1.25"} | [1,2] |
| empty array | [] | [1,2] |
| numeric array | [1,2,3] | [1,2] |
| mixed array | [1,null,"x",3] | [1,2] |
| nested array | [[1,2],[3]] | [1,2] |
| empty object | {} | [1,2] |
| object | {"x":1} | [1,2] |
| ISO date string | "2026-01-15T15:00:00Z" | [1,2] |
| omitted named argument | Argument removed | Error 28650 — Missing 'cond' parameter to $filter |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 2 tested examples</summary>

Expression:
```json
{
  "$filter": {
    "input": [
      1,
      2,
      3
    ],
    "as": "item",
    "cond": true,
    "limit": 1
  }
}
```

Input:
```json
{}
```

**SrotaX:** [1].

Expression:
```json
{
  "$filter": {
    "input": null,
    "cond": true
  }
}
```

Input:
```json
{}
```

**SrotaX:** null.

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **64 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/filter.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **28 exact BSON matches**, **36 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

36 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/filter.json).

<!-- END MONGO PARITY -->
