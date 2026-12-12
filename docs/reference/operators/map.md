# $map

## Definition

Evaluates an expression for each array element.

**Expression operator** · Arrays · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{
  "$map": {
    "input": <input>,
    "as": <as>,
    "in": <in>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `input` | Yes | Expression supplying the value to process. A field reference such as `"$price"` reads from the current document. |
| `as` | No | Literal variable name for the current array item; defaults to `"this"`. Refer to it as `$$name` in the nested expression. |
| `in` | Yes | Expression evaluated for each item using `$$this` or the variable named by `as`. |

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `input` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | null | null |
| missing | Field absent | null |
| decimal | 2.5 | Error — $map 'input' must resolve to an array |
| numeric string | "12" | Error — $map 'input' must resolve to an array |
| text | "hello" | Error — $map 'input' must resolve to an array |
| boolean | true | Error — $map 'input' must resolve to an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $map 'input' must resolve to an array |
| empty array | [] | [] |
| numeric array | [1,2,3] | [1,2,3] |
| object | {"x":1} | Error — $map 'input' must resolve to an array |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$map":[]} | Error — $map expects an object with fields: input, as, in |
| {"$map":{"unexpected":1}} | Error — $map requires 'input' and 'in' fields |

## Examples

Expression:
```json
{
  "$map": {
    "input": [
      1,
      2
    ],
    "as": "x",
    "in": "$$x"
  }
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
| zero | 0 | Error — $map 'input' must resolve to an array |
| negative | -2 | Error — $map 'input' must resolve to an array |
| decimal | 2.5 | Error — $map 'input' must resolve to an array |
| numeric string | "12" | Error — $map 'input' must resolve to an array |
| text | "hello" | Error — $map 'input' must resolve to an array |
| empty string | "" | Error — $map 'input' must resolve to an array |
| boolean | true | Error — $map 'input' must resolve to an array |
| false | false | Error — $map 'input' must resolve to an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $map 'input' must resolve to an array |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $map 'input' must resolve to an array |
| empty array | [] | [] |
| numeric array | [1,2,3] | [1,2,3] |
| mixed array | [1,null,"x",3] | [1,null,"x",3] |
| nested array | [[1,2],[3]] | [[1,2],[3]] |
| empty object | {} | Error — $map 'input' must resolve to an array |
| object | {"x":1} | Error — $map 'input' must resolve to an array |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $map 'input' must resolve to an array |
| omitted named argument | Argument removed | Error — $map requires 'input' and 'in' fields |

**Argument: `as`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — Cannot invoke "Object.toString()" because the return value of "java.util.Map.get(Object)" is null |
| zero | 0 | Error 17276 — Use of undefined variable: x |
| negative | -2 | Error 17276 — Use of undefined variable: x |
| decimal | 2.5 | Error 17276 — Use of undefined variable: x |
| numeric string | "12" | Error 17276 — Use of undefined variable: x |
| text | "hello" | Error 17276 — Use of undefined variable: x |
| empty string | "" | Error 17276 — Use of undefined variable: x |
| boolean | true | Error 17276 — Use of undefined variable: x |
| false | false | Error 17276 — Use of undefined variable: x |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error 17276 — Use of undefined variable: x |
| decimal128 | {"$numberDecimal":"1.25"} | Error 17276 — Use of undefined variable: x |
| empty array | [] | Error 17276 — Use of undefined variable: x |
| numeric array | [1,2,3] | Error 17276 — Use of undefined variable: x |
| mixed array | [1,null,"x",3] | Error 17276 — Use of undefined variable: x |
| nested array | [[1,2],[3]] | Error 17276 — Use of undefined variable: x |
| empty object | {} | Error 17276 — Use of undefined variable: x |
| object | {"x":1} | Error 17276 — Use of undefined variable: x |
| ISO date string | "2026-01-15T15:00:00Z" | Error 17276 — Use of undefined variable: x |
| omitted named argument | Argument removed | Error 17276 — Use of undefined variable: x |

**Argument: `in`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | [null,null] |
| missing | Field absent | [null,null] |
| zero | 0 | [0,0] |
| negative | -2 | [-2,-2] |
| decimal | 2.5 | [2.5,2.5] |
| numeric string | "12" | ["12","12"] |
| text | "hello" | ["hello","hello"] |
| empty string | "" | ["",""] |
| boolean | true | [true,true] |
| false | false | [false,false] |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | [{"$date":1768489200000},{"$date":1768489200000}] |
| decimal128 | {"$numberDecimal":"1.25"} | [{"$numberDecimal":"1.25"},{"$numberDecimal":"1.25"}] |
| empty array | [] | [[],[]] |
| numeric array | [1,2,3] | [[1,2,3],[1,2,3]] |
| mixed array | [1,null,"x",3] | [[1,null,"x",3],[1,null,"x",3]] |
| nested array | [[1,2],[3]] | [[[1,2],[3]],[[1,2],[3]]] |
| empty object | {} | [{},{}] |
| object | {"x":1} | [{"x":1},{"x":1}] |
| ISO date string | "2026-01-15T15:00:00Z" | ["2026-01-15T15:00:00Z","2026-01-15T15:00:00Z"] |
| omitted named argument | Argument removed | Error — $map requires 'input' and 'in' fields |


</details>

## Additional boundary examples

<details markdown="1">
<summary>Show 1 tested examples</summary>

Expression:
```json
{
  "$map": {
    "input": [
      {
        "price": 2
      }
    ],
    "as": "item",
    "in": {
      "$multiply": [
        "$$item.price",
        3
      ]
    }
  }
}
```

Input:
```json
{}
```

**SrotaX:** [6].

</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **63 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/map.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **27 exact BSON matches**, **36 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

2 rejected cases also match the recorded MongoDB error code and message after removing its execution-context prefix.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/map.json).

<!-- END MONGO PARITY -->
