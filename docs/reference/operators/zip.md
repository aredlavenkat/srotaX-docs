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
