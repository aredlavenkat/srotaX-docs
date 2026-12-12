# $zip

## Definition

Combines corresponding elements of input arrays.

**Expression operator** · Arrays · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{
  "$zip": {
    "inputs": <inputs>,
    "useLongestLength": <useLongestLength>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `inputs` | Yes | Array of expressions, each resolving to an array to combine by position. |
| `useLongestLength` | No | Literal boolean. Defaults to `false` (shortest input); `true` uses the longest input and pads shorter inputs. |

The `inputs` option must be a literal array of input expressions; a field-path string in its place is rejected with code 34461. Full computed-input and custom `defaults` behavior is not verified for the registered implementation.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `inputs` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 34461 — inputs must be an array of expressions, found string |
| missing | Field absent | Error 34461 — inputs must be an array of expressions, found string |
| decimal | 2.5 | Error 34461 — inputs must be an array of expressions, found string |
| numeric string | "12" | Error 34461 — inputs must be an array of expressions, found string |
| text | "hello" | Error 34461 — inputs must be an array of expressions, found string |
| boolean | true | Error 34461 — inputs must be an array of expressions, found string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 34461 — inputs must be an array of expressions, found string |
| empty array | [] | Error 34461 — inputs must be an array of expressions, found string |
| numeric array | [1,2,3] | Error 34461 — inputs must be an array of expressions, found string |
| object | {"x":1} | Error 34461 — inputs must be an array of expressions, found string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$zip":[]} | Error — $zip expects an object with 'inputs', optional 'useLongestLength' |
| {"$zip":{"unexpected":1}} | Error 34461 — inputs must be an array of expressions, found null |

## Examples

Expression:
```json
{
  "$zip": {
    "inputs": [
      [
        1
      ],
      [
        2
      ]
    ]
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [[1,2]].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `inputs`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 34461 — inputs must be an array of expressions, found string |
| missing | Field absent | Error 34461 — inputs must be an array of expressions, found string |
| zero | 0 | Error 34461 — inputs must be an array of expressions, found string |
| negative | -2 | Error 34461 — inputs must be an array of expressions, found string |
| decimal | 2.5 | Error 34461 — inputs must be an array of expressions, found string |
| numeric string | "12" | Error 34461 — inputs must be an array of expressions, found string |
| text | "hello" | Error 34461 — inputs must be an array of expressions, found string |
| empty string | "" | Error 34461 — inputs must be an array of expressions, found string |
| boolean | true | Error 34461 — inputs must be an array of expressions, found string |
| false | false | Error 34461 — inputs must be an array of expressions, found string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 34461 — inputs must be an array of expressions, found string |
| decimal128 | {"$numberDecimal":"1.25"} | Error 34461 — inputs must be an array of expressions, found string |
| empty array | [] | Error 34461 — inputs must be an array of expressions, found string |
| numeric array | [1,2,3] | Error 34461 — inputs must be an array of expressions, found string |
| mixed array | [1,null,"x",3] | Error 34461 — inputs must be an array of expressions, found string |
| nested array | [[1,2],[3]] | Error 34461 — inputs must be an array of expressions, found string |
| empty object | {} | Error 34461 — inputs must be an array of expressions, found string |
| object | {"x":1} | Error 34461 — inputs must be an array of expressions, found string |
| ISO date string | "2026-01-15T15:00:00Z" | Error 34461 — inputs must be an array of expressions, found string |
| omitted named argument | Argument removed | Error 34461 — inputs must be an array of expressions, found null |

**Argument: `useLongestLength`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| zero | 0 | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| negative | -2 | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| decimal | 2.5 | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| numeric string | "12" | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| text | "hello" | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| empty string | "" | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| boolean | true | [[1,2]] |
| false | false | [[1,2]] |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| empty array | [] | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| numeric array | [1,2,3] | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| mixed array | [1,null,"x",3] | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| nested array | [[1,2],[3]] | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| empty object | {} | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| object | {"x":1} | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $zip inputs must be array of arrays and useLongestLength a boolean |
| omitted named argument | Argument removed | [[1,2]] |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **42 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/zip.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **4 exact BSON matches**, **38 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

19 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/zip.json).

<!-- END MONGO PARITY -->
