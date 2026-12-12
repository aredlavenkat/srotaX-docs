# $in

## Definition

Tests membership in an array without flattening the searched value.

**Expression operator** · Comparison · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$in": [ <value>, <array> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `value` | Yes | Expression supplying the value to evaluate. |
| `array` | Yes | Expression supplying the source array. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `value` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | false |
| missing | Field absent | false |
| decimal | 2.5 | false |
| numeric string | "12" | false |
| text | "hello" | false |
| boolean | true | false |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | false |
| empty array | [] | false |
| numeric array | [1,2,3] | false |
| object | {"x":1} | false |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$in":[]} | Error — $in expects [searchExpr, candidates] |
| {"$in":{"unexpected":1}} | Error — $in expects [searchExpr, candidates] |

## Examples

Expression:
```json
{
  "$in": [
    2,
    [
      1,
      2
    ]
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** true.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `value[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | false |
| missing | Field absent | false |
| zero | 0 | false |
| negative | -2 | false |
| decimal | 2.5 | false |
| numeric string | "12" | false |
| text | "hello" | false |
| empty string | "" | false |
| boolean | true | false |
| false | false | false |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | false |
| decimal128 | {"$numberDecimal":"1.25"} | false |
| empty array | [] | false |
| numeric array | [1,2,3] | false |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | false |
| empty object | {} | false |
| object | {"x":1} | false |
| ISO date string | "2026-01-15T15:00:00Z" | false |

**Argument: `array[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $in requires the second argument to evaluate to an array |
| missing | Field absent | Error — $in requires the second argument to evaluate to an array |
| zero | 0 | Error — $in requires the second argument to evaluate to an array |
| negative | -2 | Error — $in requires the second argument to evaluate to an array |
| decimal | 2.5 | Error — $in requires the second argument to evaluate to an array |
| numeric string | "12" | Error — $in requires the second argument to evaluate to an array |
| text | "hello" | Error — $in requires the second argument to evaluate to an array |
| empty string | "" | Error — $in requires the second argument to evaluate to an array |
| boolean | true | Error — $in requires the second argument to evaluate to an array |
| false | false | Error — $in requires the second argument to evaluate to an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $in requires the second argument to evaluate to an array |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $in requires the second argument to evaluate to an array |
| empty array | [] | false |
| numeric array | [1,2,3] | true |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | false |
| empty object | {} | Error — $in requires the second argument to evaluate to an array |
| object | {"x":1} | Error — $in requires the second argument to evaluate to an array |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $in requires the second argument to evaluate to an array |


</details>
