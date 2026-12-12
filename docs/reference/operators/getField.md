# $getField

## Definition

Reads a named field from an explicit object.

**Expression operator** · Objects · Studio Visual: available. Studio validates the complete expression separately.

## Syntax

```text
{
  "$getField": {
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
| `field` | Yes | Expression supplying the field name to read or change. |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `field` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | Error — $getField requires a string field |
| missing | Field absent | Error — $getField requires a string field |
| decimal | 2.5 | Error — $getField requires a string field |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| boolean | true | Error — $getField requires a string field |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $getField requires a string field |
| empty array | [] | Error — $getField requires a string field |
| numeric array | [1,2,3] | Error — $getField requires a string field |
| object | {"x":1} | Error — $getField requires a string field |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$getField":[]} | Error — $getField requires 'field' and 'input' keys. |
| {"$getField":{"unexpected":1}} | Error — $getField requires 'field' and 'input' keys. |

## Examples

Expression:
```json
{
  "$getField": {
    "field": "a",
    "input": {
      "a": 1
    }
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

**Argument: `field`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $getField requires a string field |
| missing | Field absent | Error — $getField requires a string field |
| zero | 0 | Error — $getField requires a string field |
| negative | -2 | Error — $getField requires a string field |
| decimal | 2.5 | Error — $getField requires a string field |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| empty string | "" | Missing (field omitted) |
| boolean | true | Error — $getField requires a string field |
| false | false | Error — $getField requires a string field |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $getField requires a string field |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $getField requires a string field |
| empty array | [] | Error — $getField requires a string field |
| numeric array | [1,2,3] | Error — $getField requires a string field |
| mixed array | [1,null,"x",3] | Error — $getField requires a string field |
| nested array | [[1,2],[3]] | Error — $getField requires a string field |
| empty object | {} | Error — $getField requires a string field |
| object | {"x":1} | Error — $getField requires a string field |
| ISO date string | "2026-01-15T15:00:00Z" | Missing (field omitted) |
| omitted named argument | Argument removed | Error — $getField requires 'field' and 'input' keys. |

**Argument: `input`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | Missing (field omitted) |
| zero | 0 | Missing (field omitted) |
| negative | -2 | Missing (field omitted) |
| decimal | 2.5 | Missing (field omitted) |
| numeric string | "12" | Missing (field omitted) |
| text | "hello" | Missing (field omitted) |
| empty string | "" | Missing (field omitted) |
| boolean | true | Missing (field omitted) |
| false | false | Missing (field omitted) |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Missing (field omitted) |
| decimal128 | {"$numberDecimal":"1.25"} | Missing (field omitted) |
| empty array | [] | Missing (field omitted) |
| numeric array | [1,2,3] | Missing (field omitted) |
| mixed array | [1,null,"x",3] | Missing (field omitted) |
| nested array | [[1,2],[3]] | Missing (field omitted) |
| empty object | {} | Missing (field omitted) |
| object | {"x":1} | Missing (field omitted) |
| ISO date string | "2026-01-15T15:00:00Z" | Missing (field omitted) |
| omitted named argument | Argument removed | Error — $getField requires 'field' and 'input' keys. |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$getField": {
    "field": "b",
    "input": {
      "a": 1
    }
  }
}
```

Input:
```json
{}
```

**SrotaX:** Missing (field omitted).

</details>
