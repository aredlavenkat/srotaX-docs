# $setField

## Definition

Sets a named field on an object copy.

**Expression operator** · Objects · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$setField": {
    "field": <field>,
    "input": <input>,
    "value": <value>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `field` | Yes | Constant string expression naming the field. Document field-path references are rejected; use `$literal` for names beginning with `$`. |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `value` | Yes | Expression supplying the value to evaluate. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

The field name must be a constant string expression. A document field-path reference such as `"$probe"` is rejected with code 4161108 before input evaluation. Use `{"$literal":"$price"}` to name a field literally `$price`. Null/missing input returns null.

For the `field` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| missing | Field absent | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| decimal | 2.5 | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| numeric string | "12" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| text | "hello" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| boolean | true | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| empty array | [] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| numeric array | [1,2,3] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| object | {"x":1} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$setField":[]} | Error — $setField requires 'field', 'input', and 'value' keys. |
| {"$setField":{"unexpected":1}} | Error — $setField requires 'field', 'input', and 'value' keys. |

## Examples

Expression:
```json
{
  "$setField": {
    "field": "a",
    "input": {},
    "value": 1
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** {"a":1}.

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `field`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| missing | Field absent | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| zero | 0 | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| negative | -2 | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| decimal | 2.5 | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| numeric string | "12" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| text | "hello" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| empty string | "" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| boolean | true | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| false | false | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| decimal128 | {"$numberDecimal":"1.25"} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| empty array | [] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| numeric array | [1,2,3] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| mixed array | [1,null,"x",3] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| nested array | [[1,2],[3]] | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| empty object | {} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| object | {"x":1} | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| ISO date string | "2026-01-15T15:00:00Z" | Error 4161108 — '$CURRENT.probe' is a field path reference which is not allowed in this context. Did you mean {$literal: '$CURRENT.probe'}? |
| omitted named argument | Argument removed | Error — $setField requires 'field', 'input', and 'value' keys. |

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $setField requires document input and string field. |
| negative | -2 | Error — $setField requires document input and string field. |
| decimal | 2.5 | Error — $setField requires document input and string field. |
| numeric string | "12" | Error — $setField requires document input and string field. |
| text | "hello" | Error — $setField requires document input and string field. |
| empty string | "" | Error — $setField requires document input and string field. |
| boolean | true | Error — $setField requires document input and string field. |
| false | false | Error — $setField requires document input and string field. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $setField requires document input and string field. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $setField requires document input and string field. |
| empty array | [] | Error — $setField requires document input and string field. |
| numeric array | [1,2,3] | Error — $setField requires document input and string field. |
| mixed array | [1,null,"x",3] | Error — $setField requires document input and string field. |
| nested array | [[1,2],[3]] | Error — $setField requires document input and string field. |
| empty object | {} | {"a":1} |
| object | {"x":1} | {"x":1,"a":1} |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $setField requires document input and string field. |
| omitted named argument | Argument removed | Error — $setField requires 'field', 'input', and 'value' keys. |

**Argument: `value`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | {"a":null} |
| missing | Field absent | {} |
| zero | 0 | {"a":0} |
| negative | -2 | {"a":-2} |
| decimal | 2.5 | {"a":2.5} |
| numeric string | "12" | {"a":"12"} |
| text | "hello" | {"a":"hello"} |
| empty string | "" | {"a":""} |
| boolean | true | {"a":true} |
| false | false | {"a":false} |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | {"a":{"$date":1768489200000}} |
| decimal128 | {"$numberDecimal":"1.25"} | {"a":{"$numberDecimal":"1.25"}} |
| empty array | [] | {"a":[]} |
| numeric array | [1,2,3] | {"a":[1,2,3]} |
| mixed array | [1,null,"x",3] | {"a":[1,null,"x",3]} |
| nested array | [[1,2],[3]] | {"a":[[1,2],[3]]} |
| empty object | {} | {"a":{}} |
| object | {"x":1} | {"a":{"x":1}} |
| ISO date string | "2026-01-15T15:00:00Z" | {"a":"2026-01-15T15:00:00Z"} |
| omitted named argument | Argument removed | Error — $setField requires 'field', 'input', and 'value' keys. |


</details>
