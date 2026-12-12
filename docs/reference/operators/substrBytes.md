# $substrBytes

## Definition

Extracts text from a UTF-8 byte range.

**Expression operator** · Text · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$substrBytes": [ <input>, <start>, <length> ] }
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `start` | Yes | Starting position or lower bound. See the syntax and examples for this operator. |
| `length` | Yes | Number of bytes or characters to return, depending on the operator. |

Arguments are positional: keep the order shown. The authoring signature accepts 3–3 arguments.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

Tested numeric and date inputs are converted to strings. Null/missing becomes an empty string; boolean and container inputs remain rejected. Full locale/collation and numeric-format edge parity is not certified.

Uses UTF-8 byte positions. Negative start fails; negative length selects the remaining bytes. A range that splits a UTF-8 character fails. `$substr` is the byte-based alias.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| decimal | 2.5 | ".5" |
| numeric string | "12" | "2" |
| text | "hello" | "ell" |
| boolean | true | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "026" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$substrBytes":[]} | Error — $substrBytes requires [string, start, length] |
| {"$substrBytes":{"unexpected":1}} | Error — $substrBytes requires [string, start, length] |

## Examples

Expression:
```json
{
  "$substrBytes": [
    "hello",
    1,
    3
  ]
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** "ell".

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input[0]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | "" |
| missing | Field absent | "" |
| zero | 0 | "" |
| negative | -2 | "2" |
| decimal | 2.5 | ".5" |
| numeric string | "12" | "2" |
| text | "hello" | "ell" |
| empty string | "" | "" |
| boolean | true | Error — Cannot coerce value to string |
| false | false | Error — Cannot coerce value to string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | "026" |
| decimal128 | {"$numberDecimal":"1.25"} | ".25" |
| empty array | [] | Error — Cannot coerce value to string |
| numeric array | [1,2,3] | Error — Cannot coerce value to string |
| mixed array | [1,null,"x",3] | Error — Cannot coerce value to string |
| nested array | [[1,2],[3]] | Error — Cannot coerce value to string |
| empty object | {} | Error — Cannot coerce value to string |
| object | {"x":1} | Error — Cannot coerce value to string |
| ISO date string | "2026-01-15T15:00:00Z" | "026" |

**Argument: `start[1]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Substring index and length must be numeric |
| missing | Field absent | Error — Substring index and length must be numeric |
| zero | 0 | "hel" |
| negative | -2 | Error 50752 — $substrBytes:  starting index must be non-negative (got: -2) |
| decimal | 2.5 | "llo" |
| numeric string | "12" | Error — Substring index and length must be numeric |
| text | "hello" | Error — Substring index and length must be numeric |
| empty string | "" | Error — Substring index and length must be numeric |
| boolean | true | Error — Substring index and length must be numeric |
| false | false | Error — Substring index and length must be numeric |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Substring index and length must be numeric |
| decimal128 | {"$numberDecimal":"1.25"} | "ell" |
| empty array | [] | Error — Substring index and length must be numeric |
| numeric array | [1,2,3] | Error — Substring index and length must be numeric |
| mixed array | [1,null,"x",3] | Error — Substring index and length must be numeric |
| nested array | [[1,2],[3]] | Error — Substring index and length must be numeric |
| empty object | {} | Error — Substring index and length must be numeric |
| object | {"x":1} | Error — Substring index and length must be numeric |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Substring index and length must be numeric |

**Argument: `length[2]`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Substring index and length must be numeric |
| missing | Field absent | Error — Substring index and length must be numeric |
| zero | 0 | "" |
| negative | -2 | "ello" |
| decimal | 2.5 | "el" |
| numeric string | "12" | Error — Substring index and length must be numeric |
| text | "hello" | Error — Substring index and length must be numeric |
| empty string | "" | Error — Substring index and length must be numeric |
| boolean | true | Error — Substring index and length must be numeric |
| false | false | Error — Substring index and length must be numeric |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Substring index and length must be numeric |
| decimal128 | {"$numberDecimal":"1.25"} | "e" |
| empty array | [] | Error — Substring index and length must be numeric |
| numeric array | [1,2,3] | Error — Substring index and length must be numeric |
| mixed array | [1,null,"x",3] | Error — Substring index and length must be numeric |
| nested array | [[1,2],[3]] | Error — Substring index and length must be numeric |
| empty object | {} | Error — Substring index and length must be numeric |
| object | {"x":1} | Error — Substring index and length must be numeric |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Substring index and length must be numeric |


</details>
