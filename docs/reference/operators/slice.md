# $slice

## Definition

Extracts an array segment, including negative positions and two-argument negative counts.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$slice": [ <array>, <positionOrCount>, <count> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `array` | Yes | Expression supplying the source array. |
| `positionOrCount` | Yes | With two arguments, the number of elements to keep. With three arguments, the starting position. |
| `count` | No | Number of elements to keep in the three-argument form. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–3 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `array` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 28724 — First argument to $slice must be an array, but is of type: double |
| numeric string | "12" | Error 28724 — First argument to $slice must be an array, but is of type: string |
| text | "hello" | Error 28724 — First argument to $slice must be an array, but is of type: string |
| boolean | true | Error 28724 — First argument to $slice must be an array, but is of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28724 — First argument to $slice must be an array, but is of type: date |
| empty array | [] | [] |
| numeric array | [1,2,3] | [2] |
| object | {"x":1} | Error 28724 — First argument to $slice must be an array, but is of type: object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$slice":[]} | Error 28667 — Expression $slice takes at least 2 arguments, and at most 3, but 0 were passed in. |
| {"$slice":{"unexpected":1}} | Error 28667 — Expression $slice takes at least 2 arguments, and at most 3, but 1 were passed in. |

## Examples

Expression:
```json
{
  "$slice": [
    [
      1,
      2,
      3
    ],
    1,
    1
  ]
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

**Argument: `array[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 28724 — First argument to $slice must be an array, but is of type: int |
| negative | -2 | Error 28724 — First argument to $slice must be an array, but is of type: int |
| decimal | 2.5 | Error 28724 — First argument to $slice must be an array, but is of type: double |
| numeric string | "12" | Error 28724 — First argument to $slice must be an array, but is of type: string |
| text | "hello" | Error 28724 — First argument to $slice must be an array, but is of type: string |
| empty string | "" | Error 28724 — First argument to $slice must be an array, but is of type: string |
| boolean | true | Error 28724 — First argument to $slice must be an array, but is of type: bool |
| false | false | Error 28724 — First argument to $slice must be an array, but is of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28724 — First argument to $slice must be an array, but is of type: date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 28724 — First argument to $slice must be an array, but is of type: decimal |
| empty array | [] | [] |
| numeric array | [1,2,3] | [2] |
| mixed array | [1,null,"x",3] | [null] |
| nested array | [[1,2],[3]] | [[3]] |
| empty object | {} | Error 28724 — First argument to $slice must be an array, but is of type: object |
| object | {"x":1} | Error 28724 — First argument to $slice must be an array, but is of type: object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28724 — First argument to $slice must be an array, but is of type: string |

**Argument: `positionOrCount[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | [1] |
| negative | -2 | [2] |
| decimal | 2.5 | Error 28726 — Second argument to $slice can't be represented as a 32-bit integer: 2.5 |
| numeric string | "12" | Error 28725 — Second argument to $slice must be a numeric value, but is of type: string |
| text | "hello" | Error 28725 — Second argument to $slice must be a numeric value, but is of type: string |
| empty string | "" | Error 28725 — Second argument to $slice must be a numeric value, but is of type: string |
| boolean | true | Error 28725 — Second argument to $slice must be a numeric value, but is of type: bool |
| false | false | Error 28725 — Second argument to $slice must be a numeric value, but is of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28725 — Second argument to $slice must be a numeric value, but is of type: date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 28726 — Second argument to $slice can't be represented as a 32-bit integer: 1.25 |
| empty array | [] | Error 28725 — Second argument to $slice must be a numeric value, but is of type: array |
| numeric array | [1,2,3] | Error 28725 — Second argument to $slice must be a numeric value, but is of type: array |
| mixed array | [1,null,"x",3] | Error 28725 — Second argument to $slice must be a numeric value, but is of type: array |
| nested array | [[1,2],[3]] | Error 28725 — Second argument to $slice must be a numeric value, but is of type: array |
| empty object | {} | Error 28725 — Second argument to $slice must be a numeric value, but is of type: object |
| object | {"x":1} | Error 28725 — Second argument to $slice must be a numeric value, but is of type: object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28725 — Second argument to $slice must be a numeric value, but is of type: string |

**Argument: `count[2]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 28729 — Third argument to $slice must be positive: 0 |
| negative | -2 | Error 28729 — Third argument to $slice must be positive: -2 |
| decimal | 2.5 | Error 28728 — Third argument to $slice can't be represented as a 32-bit integer: 2.5 |
| numeric string | "12" | Error 28727 — Third argument to $slice must be numeric, but is of type: string |
| text | "hello" | Error 28727 — Third argument to $slice must be numeric, but is of type: string |
| empty string | "" | Error 28727 — Third argument to $slice must be numeric, but is of type: string |
| boolean | true | Error 28727 — Third argument to $slice must be numeric, but is of type: bool |
| false | false | Error 28727 — Third argument to $slice must be numeric, but is of type: bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28727 — Third argument to $slice must be numeric, but is of type: date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 28728 — Third argument to $slice can't be represented as a 32-bit integer: 1.25 |
| empty array | [] | Error 28727 — Third argument to $slice must be numeric, but is of type: array |
| numeric array | [1,2,3] | Error 28727 — Third argument to $slice must be numeric, but is of type: array |
| mixed array | [1,null,"x",3] | Error 28727 — Third argument to $slice must be numeric, but is of type: array |
| nested array | [[1,2],[3]] | Error 28727 — Third argument to $slice must be numeric, but is of type: array |
| empty object | {} | Error 28727 — Third argument to $slice must be numeric, but is of type: object |
| object | {"x":1} | Error 28727 — Third argument to $slice must be numeric, but is of type: object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28727 — Third argument to $slice must be numeric, but is of type: string |


</details>
