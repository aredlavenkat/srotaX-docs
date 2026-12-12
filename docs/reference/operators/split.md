# $split

## Definition

Splits text using a literal string delimiter.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$split": [ <input>, <delimiter> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `delimiter` | Yes | String separating the output parts. |

Arguments are positional: keep the order shown. The authoring signature accepts 2–2 arguments.

Null/missing input or delimiter returns null in the recorded cases. Non-null operands must be strings, and the delimiter is literal, not a regular expression.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $split arguments must be strings. |
| numeric string | "12" | ["12"] |
| text | "hello" | ["hello"] |
| boolean | true | Error — $split arguments must be strings. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $split arguments must be strings. |
| empty array | [] | Error — $split arguments must be strings. |
| numeric array | [1,2,3] | Error — $split arguments must be strings. |
| object | {"x":1} | Error — $split arguments must be strings. |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$split":[]} | Error — $split requires [string, delimiter] |
| {"$split":{"unexpected":1}} | Error — $split requires [string, delimiter] |

## Examples

Expression:
```json
{
  "$split": [
    "a,b",
    ","
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** ["a","b"].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $split arguments must be strings. |
| negative | -2 | Error — $split arguments must be strings. |
| decimal | 2.5 | Error — $split arguments must be strings. |
| numeric string | "12" | ["12"] |
| text | "hello" | ["hello"] |
| empty string | "" | [""] |
| boolean | true | Error — $split arguments must be strings. |
| false | false | Error — $split arguments must be strings. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $split arguments must be strings. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $split arguments must be strings. |
| empty array | [] | Error — $split arguments must be strings. |
| numeric array | [1,2,3] | Error — $split arguments must be strings. |
| mixed array | [1,null,"x",3] | Error — $split arguments must be strings. |
| nested array | [[1,2],[3]] | Error — $split arguments must be strings. |
| empty object | {} | Error — $split arguments must be strings. |
| object | {"x":1} | Error — $split arguments must be strings. |
| ISO date string | "2026-01-15T15:00:00Z" | ["2026-01-15T15:00:00Z"] |

**Argument: `delimiter[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $split arguments must be strings. |
| negative | -2 | Error — $split arguments must be strings. |
| decimal | 2.5 | Error — $split arguments must be strings. |
| numeric string | "12" | ["a,b"] |
| text | "hello" | ["a,b"] |
| empty string | "" | Error — $split delimiter must not be empty |
| boolean | true | Error — $split arguments must be strings. |
| false | false | Error — $split arguments must be strings. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $split arguments must be strings. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $split arguments must be strings. |
| empty array | [] | Error — $split arguments must be strings. |
| numeric array | [1,2,3] | Error — $split arguments must be strings. |
| mixed array | [1,null,"x",3] | Error — $split arguments must be strings. |
| nested array | [[1,2],[3]] | Error — $split arguments must be strings. |
| empty object | {} | Error — $split arguments must be strings. |
| object | {"x":1} | Error — $split arguments must be strings. |
| ISO date string | "2026-01-15T15:00:00Z" | ["a,b"] |


</details>
