# $reverseArray

## Definition

Reverses array elements.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$reverseArray": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

An argument list must contain exactly one expression (code 16020 otherwise). Use `[[]]` or `{ "$literal": [] }` to supply an empty array value; bare `[]` supplies no arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $reverseArray expects an array |
| numeric string | "12" | Error — $reverseArray expects an array |
| text | "hello" | Error — $reverseArray expects an array |
| boolean | true | Error — $reverseArray expects an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $reverseArray expects an array |
| empty array | [] | [] |
| numeric array | [1,2,3] | [3,2,1] |
| object | {"x":1} | Error — $reverseArray expects an array |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$reverseArray":[]} | Error 16020 — Expression $reverseArray takes exactly 1 arguments. 0 were passed in. |
| {"$reverseArray":{"unexpected":1}} | Error — $reverseArray expects an array |

## Examples

Expression:
```json
{
  "$reverseArray": {
    "$literal": [
      1,
      2
    ]
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [2,1].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $reverseArray expects an array |
| negative | -2 | Error — $reverseArray expects an array |
| decimal | 2.5 | Error — $reverseArray expects an array |
| numeric string | "12" | Error — $reverseArray expects an array |
| text | "hello" | Error — $reverseArray expects an array |
| empty string | "" | Error — $reverseArray expects an array |
| boolean | true | Error — $reverseArray expects an array |
| false | false | Error — $reverseArray expects an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $reverseArray expects an array |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $reverseArray expects an array |
| empty array | [] | [] |
| numeric array | [1,2,3] | [3,2,1] |
| mixed array | [1,null,"x",3] | [3,"x",null,1] |
| nested array | [[1,2],[3]] | [[3],[1,2]] |
| empty object | {} | Error — $reverseArray expects an array |
| object | {"x":1} | Error — $reverseArray expects an array |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $reverseArray expects an array |


</details>
