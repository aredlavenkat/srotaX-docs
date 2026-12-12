# $setIsSubset

## Definition

Tests whether the first set is contained in the second.

**Expression operator** · Sets · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$setIsSubset": [ <array>, <other> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `array` | Yes | Expression supplying the source array. |
| `other` | Yes | Expression supplying the other array for the set operation. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `array` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error — Expected array. |
| missing | Field absent | Error — Expected array. |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| empty array | [] | true |
| numeric array | [1,2,3] | false |
| object | {"x":1} | Error — Expected array. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$setIsSubset":[]} | Error — $setIsSubset requires exactly two arrays. |
| {"$setIsSubset":{"unexpected":1}} | Error — $setIsSubset requires exactly two arrays. |

## Examples

Expression:
```json
{
  "$setIsSubset": [
    [
      1,
      2
    ],
    [
      2,
      3
    ]
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** false.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `array[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Expected array. |
| missing | Field absent | Error — Expected array. |
| zero | 0 | Error — Expected array. |
| negative | -2 | Error — Expected array. |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| empty string | "" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| false | false | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected array. |
| empty array | [] | true |
| numeric array | [1,2,3] | false |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | false |
| empty object | {} | Error — Expected array. |
| object | {"x":1} | Error — Expected array. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Expected array. |

**Argument: `other[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Expected array. |
| missing | Field absent | Error — Expected array. |
| zero | 0 | Error — Expected array. |
| negative | -2 | Error — Expected array. |
| decimal | 2.5 | Error — Expected array. |
| numeric string | "12" | Error — Expected array. |
| text | "hello" | Error — Expected array. |
| empty string | "" | Error — Expected array. |
| boolean | true | Error — Expected array. |
| false | false | Error — Expected array. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Expected array. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Expected array. |
| empty array | [] | false |
| numeric array | [1,2,3] | true |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | false |
| empty object | {} | Error — Expected array. |
| object | {"x":1} | Error — Expected array. |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Expected array. |


</details>
