# $allElementsTrue

## Definition

Tests whether every array value is truthy under MongoDB coercion.

**Expression operator** · Sets · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$allElementsTrue": [ <array> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `array` | Yes | Expression supplying the source array. |

Arguments are positional: keep the order shown. The authoring signature accepts 1–1 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `array` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 17040 — $allElementsTrue's argument must be an array, but is null |
| missing | Field absent | Error 17040 — $allElementsTrue's argument must be an array, but is missing |
| decimal | 2.5 | Error 17040 — $allElementsTrue's argument must be an array, but is double |
| numeric string | "12" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| text | "hello" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| boolean | true | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17040 — $allElementsTrue's argument must be an array, but is date |
| empty array | [] | true |
| numeric array | [1,2,3] | true |
| object | {"x":1} | Error 17040 — $allElementsTrue's argument must be an array, but is object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$allElementsTrue":[]} | Error 16020 — Expression $allElementsTrue takes exactly 1 arguments. 0 were passed in. |
| {"$allElementsTrue":{"unexpected":1}} | Error 17040 — $allElementsTrue's argument must be an array, but is object |

## Examples

Expression:
```json
{
  "$allElementsTrue": [
    [
      true,
      false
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
| null | null | Error 17040 — $allElementsTrue's argument must be an array, but is null |
| missing | Field absent | Error 17040 — $allElementsTrue's argument must be an array, but is missing |
| zero | 0 | Error 17040 — $allElementsTrue's argument must be an array, but is int |
| negative | -2 | Error 17040 — $allElementsTrue's argument must be an array, but is int |
| decimal | 2.5 | Error 17040 — $allElementsTrue's argument must be an array, but is double |
| numeric string | "12" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| text | "hello" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| empty string | "" | Error 17040 — $allElementsTrue's argument must be an array, but is string |
| boolean | true | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| false | false | Error 17040 — $allElementsTrue's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17040 — $allElementsTrue's argument must be an array, but is date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 17040 — $allElementsTrue's argument must be an array, but is decimal |
| empty array | [] | true |
| numeric array | [1,2,3] | true |
| mixed array | [1,null,"x",3] | false |
| nested array | [[1,2],[3]] | true |
| empty object | {} | Error 17040 — $allElementsTrue's argument must be an array, but is object |
| object | {"x":1} | Error 17040 — $allElementsTrue's argument must be an array, but is object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 17040 — $allElementsTrue's argument must be an array, but is string |


</details>
