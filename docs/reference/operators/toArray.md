# $toArray

## Definition

Parses a strict JSON string into an array.

**Expression operator** · Types and conversion · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{ "$toArray": <expression> }
```

Replace angle-bracket placeholders with expressions or values.

String containing a JSON array. Existing array values are rejected; this operator parses strings.

The value goes directly after the operator name; do not add an `input` wrapper.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — Container conversion requires a JSON string |
| numeric string | "12" | Error — JSON root must be array |
| text | "hello" | Error — Invalid JSON container |
| boolean | true | Error — Container conversion requires a JSON string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Container conversion requires a JSON string |
| empty array | [] | Error — Container conversion requires a JSON string |
| numeric array | [1,2,3] | Error — Container conversion requires a JSON string |
| object | {"x":1} | Error — Container conversion requires a JSON string |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$toArray":[]} | Error — Container conversion requires a JSON string |
| {"$toArray":{"unexpected":1}} | Error — Container conversion requires a JSON string |

## Examples

Expression:
```json
{
  "$toArray": "[1,2]"
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** [1,2].

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — Container conversion requires a JSON string |
| negative | -2 | Error — Container conversion requires a JSON string |
| decimal | 2.5 | Error — Container conversion requires a JSON string |
| numeric string | "12" | Error — JSON root must be array |
| text | "hello" | Error — Invalid JSON container |
| empty string | "" | Error — Invalid JSON container |
| boolean | true | Error — Container conversion requires a JSON string |
| false | false | Error — Container conversion requires a JSON string |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — Container conversion requires a JSON string |
| decimal128 | {"$numberDecimal":"1.25"} | Error — Container conversion requires a JSON string |
| empty array | [] | Error — Container conversion requires a JSON string |
| numeric array | [1,2,3] | Error — Container conversion requires a JSON string |
| mixed array | [1,null,"x",3] | Error — Container conversion requires a JSON string |
| nested array | [[1,2],[3]] | Error — Container conversion requires a JSON string |
| empty object | {} | Error — Container conversion requires a JSON string |
| object | {"x":1} | Error — Container conversion requires a JSON string |
| ISO date string | "2026-01-15T15:00:00Z" | Error — Invalid JSON container |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 19 tested examples</summary>

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "[1,2147483648,9223372036854775808,1.5,null,{\"x\":true}]"
}
```

**SrotaX:** [1,2147483648,9.223372036854776e+18,1.5,null,{"x":true}].

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": null
}
```

**SrotaX:** null.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": ""
}
```

**SrotaX:** Error — Invalid JSON container.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "null"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "123"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "true"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "[]"
}
```

**SrotaX:** [].

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "{}"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "[1,]"
}
```

**SrotaX:** Error — Invalid JSON container.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "{\"x\":1,}"
}
```

**SrotaX:** Error — Invalid JSON container.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "/*x*/ []"
}
```

**SrotaX:** Error — Invalid JSON container.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "[] {}"
}
```

**SrotaX:** Error — Invalid JSON container.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "{\"x\\u0000\":1}"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "{\"x\":\"a\\u0000b\"}"
}
```

**SrotaX:** Error — JSON root must be array.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": "[1e400]"
}
```

**SrotaX:** Error — JSON number exceeds finite double range.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": 123
}
```

**SrotaX:** Error — Container conversion requires a JSON string.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": []
}
```

**SrotaX:** Error — Container conversion requires a JSON string.

Expression:
```json
{
  "$toArray": "$value"
}
```

Input:
```json
{
  "value": {}
}
```

**SrotaX:** Error — Container conversion requires a JSON string.

Expression:
```json
{
  "$toArray": "$missing"
}
```

Input:
```json
{}
```

**SrotaX:** null.

</details>
