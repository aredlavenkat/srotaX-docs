# $function

## Definition

Executes a JavaScript function definition or single expression in a restricted GraalJS context.

**Expression operator** · Advanced · Studio Visual: not exposed. Studio validates the complete expression separately.

## Syntax

```text
{
  "$function": {
    "body": <body>,
    "args": <args>,
    "lang": <lang>
  }
}
```

Replace angle-bracket placeholders with expressions or values.

Optional parameters may be omitted.

## Parameters

| Parameter | Required | Description |
| --- | --- | --- |
| `body` | Yes | Literal JavaScript function definition or single expression. Expressions are wrapped with return; bare statement bodies and multiple statements are unsupported. |
| `args` | Yes | Expression resolving to an argument array. Supports literal arrays, field references and computed arrays; null/missing and non-array results fail. |
| `lang` | Yes | Literal function-language selector. |

Ordinary JavaScript Number results become Java Double/BSON double, including whole numbers, NaN, infinities and negative zero. Conversion applies recursively inside arrays and plain objects while preserving strings, booleans and null. Results are copied before the JavaScript context closes. BigInt, callable results and special objects are explicitly unsupported; cyclic or more than 100-level nested results fail. The recorded scalar numeric case matches MongoDB; nested/special-value coverage is Java regression evidence, not a fresh Mongo certification. The recorded numeric-body case now matches: `body: "12"` returns double 12.0.

## Supported values

`lang` must be `"js"` (case-insensitive). `body` is a literal JavaScript function definition (including named functions and arrows) or a single expression, such as `"12"` or `"1 + 2"`. Syntax is parsed without execution; a function is invoked directly and an expression is wrapped in a function returning its value. Bare statement bodies such as `"return 12;"` and multiple statements are unsupported. Runtime failures are not retried under another interpretation. `args` is evaluated once and must resolve to an array: literal arrays, field references and computed arrays are accepted. Nested lists/maps are copied into JavaScript arrays/objects without enabling host access or mutating the input document. Null, missing and non-array argument results are rejected. The engine applies a two-second execution timeout.

## Behavior

The following observations use the example expression below. Each row substitutes one argument while retaining the other example arguments. A missing field differs from an explicit null; the result shown is what Core actually returned.

For the `body` argument:

| Input case | Supplied value | Result |
| --- | --- | --- |
| null | {"body":null,"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| decimal | {"body":2.5,"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| numeric string | {"body":"12","args":[1],"lang":"js"} | 12.0 (double) |
| text | {"body":"hello","args":[1],"lang":"js"} | Error — JavaScript function execution failed |
| boolean | {"body":true,"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| typed date | {"body":{"$date":"2026-01-15T15:00:00Z"},"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| empty array | {"body":[],"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| numeric array | {"body":[1,2,3],"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |
| object | {"body":{"x":1},"args":[1],"lang":"js"} | Error — $function 'body' must be a JavaScript function body |

### Argument handling

| Invocation | Result |
| --- | --- |
| {"$function":[]} | Error — $function expects a document with 'body', 'args', and 'lang' |
| {"$function":{"unexpected":1}} | Error — $function 'lang' must be specified and set to 'js' |

## Examples

Expression:
```json
{
  "$function": {
    "body": "function(a) { return a + 1; }",
    "args": [
      1
    ],
    "lang": "js"
  }
}
```

Input document:
```json
{}
```

**Observed SrotaX result:** 2.0 (double).

## Detailed input cases

<details markdown="1">
<summary>Expand the complete argument-by-argument test matrix</summary>


Each table changes **only the indicated argument** from the example above. Other arguments retain their baseline values. Values normally come from the input field `probe`; literal configuration arguments are replaced directly. “Missing” means the field is absent, not explicitly null. Numeric strings are strings, not numbers.

**Argument: `body`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $function 'body' must be a JavaScript function body |
| zero | 0 | Error — $function 'body' must be a JavaScript function body |
| negative | -2 | Error — $function 'body' must be a JavaScript function body |
| decimal | 2.5 | Error — $function 'body' must be a JavaScript function body |
| numeric string | "12" | 12.0 (double) |
| text | "hello" | Error — JavaScript function execution failed |
| empty string | "" | Error — JavaScript function execution failed |
| boolean | true | Error — $function 'body' must be a JavaScript function body |
| false | false | Error — $function 'body' must be a JavaScript function body |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $function 'body' must be a JavaScript function body |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $function 'body' must be a JavaScript function body |
| empty array | [] | Error — $function 'body' must be a JavaScript function body |
| numeric array | [1,2,3] | Error — $function 'body' must be a JavaScript function body |
| mixed array | [1,null,"x",3] | Error — $function 'body' must be a JavaScript function body |
| nested array | [[1,2],[3]] | Error — $function 'body' must be a JavaScript function body |
| empty object | {} | Error — $function 'body' must be a JavaScript function body |
| object | {"x":1} | Error — $function 'body' must be a JavaScript function body |
| ISO date string | "2026-01-15T15:00:00Z" | Error — JavaScript function execution failed |
| omitted named argument | Argument removed | Error — $function 'body' must be a JavaScript function body |

**Argument: `args`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $function 'args' must be an array |
| missing | Field absent | Error — $function 'args' must be an array |
| zero | 0 | Error — $function 'args' must be an array |
| negative | -2 | Error — $function 'args' must be an array |
| decimal | 2.5 | Error — $function 'args' must be an array |
| numeric string | "12" | Error — $function 'args' must be an array |
| text | "hello" | Error — $function 'args' must be an array |
| empty string | "" | Error — $function 'args' must be an array |
| boolean | true | Error — $function 'args' must be an array |
| false | false | Error — $function 'args' must be an array |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $function 'args' must be an array |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $function 'args' must be an array |
| empty array | [] | NaN (double) |
| numeric array | [1,2,3] | 2.0 (double) |
| mixed array | [1,null,"x",3] | 2.0 (double) |
| nested array | [[1,2],[3]] | "1,21" |
| empty object | {} | Error — $function 'args' must be an array |
| object | {"x":1} | Error — $function 'args' must be an array |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $function 'args' must be an array |
| omitted named argument | Argument removed | Error — $function 'args' must be an array |

**Argument: `lang`**

| Input case | Supplied value | SrotaX result |
| --- | --- | --- |
| null | null | Error — $function 'lang' must be specified and set to 'js' |
| zero | 0 | Error — $function 'lang' must be specified and set to 'js' |
| negative | -2 | Error — $function 'lang' must be specified and set to 'js' |
| decimal | 2.5 | Error — $function 'lang' must be specified and set to 'js' |
| numeric string | "12" | Error — $function 'lang' must be specified and set to 'js' |
| text | "hello" | Error — $function 'lang' must be specified and set to 'js' |
| empty string | "" | Error — $function 'lang' must be specified and set to 'js' |
| boolean | true | Error — $function 'lang' must be specified and set to 'js' |
| false | false | Error — $function 'lang' must be specified and set to 'js' |
| typed date | {"$date":"2026-01-15T15:00:00Z"} | Error — $function 'lang' must be specified and set to 'js' |
| decimal128 | {"$numberDecimal":"1.25"} | Error — $function 'lang' must be specified and set to 'js' |
| empty array | [] | Error — $function 'lang' must be specified and set to 'js' |
| numeric array | [1,2,3] | Error — $function 'lang' must be specified and set to 'js' |
| mixed array | [1,null,"x",3] | Error — $function 'lang' must be specified and set to 'js' |
| nested array | [[1,2],[3]] | Error — $function 'lang' must be specified and set to 'js' |
| empty object | {} | Error — $function 'lang' must be specified and set to 'js' |
| object | {"x":1} | Error — $function 'lang' must be specified and set to 'js' |
| ISO date string | "2026-01-15T15:00:00Z" | Error — $function 'lang' must be specified and set to 'js' |
| omitted named argument | Argument removed | Error — $function 'lang' must be specified and set to 'js' |


</details>

## Verification

Engine evidence: **2026-12-12**, Core **0.1.7-SNAPSHOT**. This is tested source behavior, not confirmation of deployment.

This page records **61 executed cases**. It covers individual argument substitutions, not every cross-product of arguments, locale, daylight-saving transitions, numeric overflow, collation or resource limits. No untested behavior is guaranteed.

[Download exact expressions, inputs and SrotaX results](../../downloads/operator-behavior/function.json). Typed operator failures preserve their code and message through the pipeline. Matching rejection alone does not establish error parity. The reference generator reads the checked-in execution report; do not edit generated observations by hand.

<!-- BEGIN MONGO PARITY -->
## MongoDB differences

Compared with recorded **MongoDB 9.0.4** results from **2026-10-25**: **6 exact BSON matches**, **55 both rejected**, **0 value/type/acceptance differences**, **0 object-field-order differences**.

“Exact” includes numeric BSON types and object key order. A value of `3` as int32 differs from `3.0` as double. Object-field-order differences are reported separately; object key ordering is not enforced by the engine regression baseline. Both rejected does not mean the error codes or messages match. This is finite-case evidence, not full compatibility certification.

**0 actionable differences; 0 intentionally ignored differences.** Field order, set-result ordering, decimal scale alone and finite double differences of at most four ULPs are excluded from actionable counts. Numeric type and missing/null differences remain actionable.

No actionable differences were observed in the compared cases.

[Download full comparison evidence](../../downloads/operator-parity/function.json).

<!-- END MONGO PARITY -->
