# $pow

## Definition

Raises the first number to the second power.

**Expression operator** · Arithmetic · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$pow": [ <left>, <right> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `left` | Yes | Base expression. |
| `right` | Yes | Exponent expression. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `left` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | 15.625 (double) |
| numeric string | "12" | Error 28762 — $pow's base must be numeric, not string |
| text | "hello" | Error 28762 — $pow's base must be numeric, not string |
| boolean | true | Error 28762 — $pow's base must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28762 — $pow's base must be numeric, not date |
| empty array | [] | Error 28762 — $pow's base must be numeric, not array |
| numeric array | [1,2,3] | Error 28762 — $pow's base must be numeric, not array |
| object | {"x":1} | Error 28762 — $pow's base must be numeric, not object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$pow":[]} | Error 16020 — Expression $pow takes exactly 2 arguments. 0 were passed in. |
| {"$pow":{"unexpected":1}} | Error 16020 — Expression $pow takes exactly 2 arguments. 1 were passed in. |

## Examples

Expression:
```json
{
  "$pow": [
    2,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 8 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `left[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 0 (int32) |
| negative | -2 | -8 (int32) |
| decimal | 2.5 | 15.625 (double) |
| numeric string | "12" | Error 28762 — $pow's base must be numeric, not string |
| text | "hello" | Error 28762 — $pow's base must be numeric, not string |
| empty string | "" | Error 28762 — $pow's base must be numeric, not string |
| boolean | true | Error 28762 — $pow's base must be numeric, not bool |
| false | false | Error 28762 — $pow's base must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28762 — $pow's base must be numeric, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 1.953125 (decimal128) |
| empty array | [] | Error 28762 — $pow's base must be numeric, not array |
| numeric array | [1,2,3] | Error 28762 — $pow's base must be numeric, not array |
| mixed array | [1,null,"x",3] | Error 28762 — $pow's base must be numeric, not array |
| nested array | [[1,2],[3]] | Error 28762 — $pow's base must be numeric, not array |
| empty object | {} | Error 28762 — $pow's base must be numeric, not object |
| object | {"x":1} | Error 28762 — $pow's base must be numeric, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28762 — $pow's base must be numeric, not string |

**Argument: `right[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | 1 (int32) |
| negative | -2 | 0.25 (double) |
| decimal | 2.5 | 5.65685424949238 (double) |
| numeric string | "12" | Error 28763 — $pow's exponent must be numeric, not string |
| text | "hello" | Error 28763 — $pow's exponent must be numeric, not string |
| empty string | "" | Error 28763 — $pow's exponent must be numeric, not string |
| boolean | true | Error 28763 — $pow's exponent must be numeric, not bool |
| false | false | Error 28763 — $pow's exponent must be numeric, not bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28763 — $pow's exponent must be numeric, not date |
| decimal128 | {"$numberDecimal":"1.25"} | 2.378414230005442133434999941120952 (decimal128) |
| empty array | [] | Error 28763 — $pow's exponent must be numeric, not array |
| numeric array | [1,2,3] | Error 28763 — $pow's exponent must be numeric, not array |
| mixed array | [1,null,"x",3] | Error 28763 — $pow's exponent must be numeric, not array |
| nested array | [[1,2],[3]] | Error 28763 — $pow's exponent must be numeric, not array |
| empty object | {} | Error 28763 — $pow's exponent must be numeric, not object |
| object | {"x":1} | Error 28763 — $pow's exponent must be numeric, not object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28763 — $pow's exponent must be numeric, not string |


</details>
