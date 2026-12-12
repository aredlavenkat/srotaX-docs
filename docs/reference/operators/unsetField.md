# $unsetField

## Definition

Removes a named field from an object copy.

**Expression operator** · Objects · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$unsetField": {
    "field": <field>,
    "input": <input>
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
| {"$unsetField":[]} | Error — $unsetField requires 'field' and 'input' keys. |
| {"$unsetField":{"unexpected":1}} | Error — $unsetField requires 'field' and 'input' keys. |

## Examples

Expression:
```json
{
  "$unsetField": {
    "field": "a",
    "input": {
      "a": 1,
      "b": 2
    }
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** {"b":2}.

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
| omitted named argument | Argument removed | Error — $unsetField requires 'field' and 'input' keys. |

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| zero | 0 | Error — $unsetField requires document input and string field. |
| negative | -2 | Error — $unsetField requires document input and string field. |
| decimal | 2.5 | Error — $unsetField requires document input and string field. |
| numeric string | "12" | Error — $unsetField requires document input and string field. |
| text | "hello" | Error — $unsetField requires document input and string field. |
| empty string | "" | Error — $unsetField requires document input and string field. |
| boolean | true | Error — $unsetField requires document input and string field. |
| false | false | Error — $unsetField requires document input and string field. |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $unsetField requires document input and string field. |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $unsetField requires document input and string field. |
| empty array | [] | Error — $unsetField requires document input and string field. |
| numeric array | [1,2,3] | Error — $unsetField requires document input and string field. |
| mixed array | [1,null,"x",3] | Error — $unsetField requires document input and string field. |
| nested array | [[1,2],[3]] | Error — $unsetField requires document input and string field. |
| empty object | {} | {} |
| object | {"x":1} | {"x":1} |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $unsetField requires document input and string field. |
| omitted named argument | Argument removed | Error — $unsetField requires 'field' and 'input' keys. |


</details>
