# $first

## Definition

Reads the first array element.

**Expression operator** · Arrays · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$first": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

Expression supplying the value to process. A field reference such as `"$price"` reads from the current document.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error 28689 — $first's argument must be an array, but is double |
| numeric string | "12" | Error 28689 — $first's argument must be an array, but is string |
| text | "hello" | Error 28689 — $first's argument must be an array, but is string |
| boolean | true | Error 28689 — $first's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28689 — $first's argument must be an array, but is date |
| empty array | [] | Missing (field omitted) |
| numeric array | [1,2,3] | 1 (int32) |
| object | {"x":1} | Error 28689 — $first's argument must be an array, but is object |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$first":[]} | Error 16020 — Expression $first takes exactly 1 arguments. 0 were passed in. |
| {"$first":{"unexpected":1}} | Error 28689 — $first's argument must be an array, but is object |

## Examples

Expression:
```json
{
  "$first": {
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

**Observed SrotaX result:** 1 (int32).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error 28689 — $first's argument must be an array, but is int |
| negative | -2 | Error 28689 — $first's argument must be an array, but is int |
| decimal | 2.5 | Error 28689 — $first's argument must be an array, but is double |
| numeric string | "12" | Error 28689 — $first's argument must be an array, but is string |
| text | "hello" | Error 28689 — $first's argument must be an array, but is string |
| empty string | "" | Error 28689 — $first's argument must be an array, but is string |
| boolean | true | Error 28689 — $first's argument must be an array, but is bool |
| false | false | Error 28689 — $first's argument must be an array, but is bool |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 28689 — $first's argument must be an array, but is date |
| decimal128 | {"$numberDecimal":"1.25"} | Error 28689 — $first's argument must be an array, but is decimal |
| empty array | [] | Missing (field omitted) |
| numeric array | [1,2,3] | 1 (int32) |
| mixed array | [1,null,"x",3] | 1 (int32) |
| nested array | [[1,2],[3]] | [1,2] |
| empty object | {} | Error 28689 — $first's argument must be an array, but is object |
| object | {"x":1} | Error 28689 — $first's argument must be an array, but is object |
| ISO date string | "2026-01-15T15:00:00Z" | Error 28689 — $first's argument must be an array, but is string |


</details>
