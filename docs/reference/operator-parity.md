# How to read the operator reference

Each operator page has two independent parts:

1. **SrotaX behavior:** definition, syntax, plain-language parameters, behavior, runnable examples and downloadable regression cases. Full input matrices are collapsed by default.
2. **MongoDB differences:** a separately marked final section with dated comparison results and exact evidence.

The behavior tables are the documented contract for their tested inputs. They do not promise behavior for every input combination. Metadata types are authoring hints; observed runtime behavior can be broader or stricter. A compiler or Data Contract may reject an input before it reaches the engine.

## Current coverage — 2026-12-12

The current local Core **0.1.7-SNAPSHOT** results cover **6,495 cases and 159 expression operators**. They are compared with **recorded MongoDB 9.0.4 results from 2026-10-25**, using unchanged expressions and input documents. MongoDB was not rerun for this refresh. These results do not imply that this snapshot has been deployed.

| Exact BSON comparison outcome | Cases |
| --- | ---: |
| Exact result, including BSON types | 2,506 |
| Both implementations rejected the expression | 3,624 |
| Different value, type, representation, or acceptance | 22 |
| Object field order only | 12 |
| Extension or different MongoDB context; not compared | 331 |

**0 actionable mismatches remain in the recorded comparison under the documented scope and exclusion policy.** Of the 34 raw differences, 8 timestamp cases are out of scope and 26 are intentionally ignored: one explicitly accepted `$cond` optimizer difference (documented below), plus 25 representation differences: object field order, set-result ordering, decimal scale alone, and finite double differences of at most four ULPs. Numeric types, field presence, meaningful value changes and input acceptance still count. “Show observed differences” lists actionable cases; a separate collapsed table retains ignored cases.

The original **704 differences across 99 operators** describe the historical baseline, not the current remaining work. Both-rejected cases count as equivalent in these broad totals; that alone does not establish matching error codes/messages. Per-case `errorParity` records separately checked codes and messages, removing MongoDB's execution-context prefix.

The eight names not compared as MongoDB expressions are `$coalesce`, `$endsWith`, `$expr`, `$minDistance`, `$nin`, `$nor`, `$setIsSuperset`, and `$startsWith`.

## Fixes verified on 2026-12-12

| Batch | Behavior changed | Raw differences before → after |
| --- | --- | ---: |
| Numeric contracts and field presence | Model formats select int32, int64, double or finite Decimal128; missing fields remain distinct from explicit null | 704 → 524 |
| Array input validation | `$filter`, `$anyElementTrue`, `$allElementsTrue`, `$first`, `$last`, `$slice` follow tested MongoDB acceptance and error behavior | 524 → 414 |
| Numeric value and result types | `$round`, `$trunc`, `$ceil`, `$floor`, `$abs`, `$pow` preserve numeric types and correct tested values and failures | 414 → 396 |
| Further mathematical operators | Null/missing propagation and Decimal128 results in logarithmic, trigonometric, hyperbolic, square-root and angle-conversion operators | 396 → 336 |
| Regex searches and nullable sets | `$regexFind`, `$regexFindAll`, `$setUnion`, `$setDifference`: null/missing handling and empty-match iteration | 336 → 320 |
| Bitwise, strings and date-part validation | 42 bitwise, 63 string and 40 mixed calendar/ISO date cases resolved | 320 → 175 |
| Date extraction and named date arguments | UTC/week semantics, strict date types, null handling and argument validation | 175 → 97 |
| Field names and conversion | 10 field-expression/null cases and 13 conversion cases resolved | 97 → 74 |
| Top-N and argument validation | Six top-N cases and five argument-validation cases resolved | 74 → 63 |
| Null, range and replacement handling | Eight null/missing, seven range and eight replacement-validation cases resolved | 63 → 40 |

The numeric batch fixed **19 actionable cases**, reducing actionable mismatches from **396 to 377**, with no actionable regressions in the comparison. Its raw reduction is 18; raw and actionable totals use different policies and must not be interchanged.

### Numeric contracts and missing values

[Model numeric formats](schemas.md#numeric-formats-backendapi) determine Java input types. An undeclared JSON fraction defaults to double; a decimal point alone does not select Decimal128. Decimal128 fields use finite `BigDecimal` values checked for exact Decimal128 representability. Worker transport preserves BSON numeric types while operators execute in Java.

Absent output fields are omitted, explicit null remains present, and missing array slots serialize as null. Required input fields still reject null. Full Decimal128 parity, including NaN, infinity, signed zero and every exponent/overflow edge, remains unfinished. Backend/API numeric format support is ahead of the current Studio schema editor/parser.

### Array validation and pipeline failures

The six array operators now reject tested invalid inputs with MongoDB-compatible codes and messages. `$filter` honors `limit` and tested truthiness rules; null/missing input returns null. `$anyElementTrue` and `$allElementsTrue` reject null/missing operands. `$first` and `$last` return missing for an empty array. `$slice` validates arguments and bounds.

The focused array suite covers **212 cases, including 147 exact error comparisons**. Typed errors fail the pipeline and survive worker transport, runtime responses and preview traces. See [runtime failure behavior](../integration/runtime.md#operator-failures).

### Rounding, absolute values and powers

Rounding and truncation preserve supported numeric types and large integer precision. Binary double and exact decimal inputs can legitimately round differently: at two decimal places, double `2.345` yields `2.35`, while Decimal128 `2.345` yields `2.34`. `$ceil`, `$floor` and `$abs` preserve tested numeric types. Taking the absolute value of the minimum int64 fails with code `28680`; tested rounding overflow uses `51080`.

`$pow` preserves tested integer/double/decimal result types and uses decimal arithmetic with guard digits for fractional Decimal128 powers. This does not certify all Decimal128 edge cases.

Validation included the Core suite (**1,156 tests, 7 skipped**), backend suite (**2,837 tests, 12 skipped**) and packaged application checks for numeric transport, failures, recovery and telemetry. These checks supplement the finite comparison cases; they are not a claim of complete MongoDB compatibility.

### Further mathematical operators: 61 fixes

The next batch resolves **all 61 targeted cases**: **42 null/missing cases** and **19 Decimal128-result cases**. Actionable mismatches fall from **377 to 316**, with **no new actionable regressions** across the 6,495-case comparison. Raw mismatches fall from 396 to 336; 20 remaining raw differences are intentionally ignored. A decimal-scale-only difference is retained in the raw total, so raw and actionable reductions differ.

Affected operators: `$log`, `$atan2`, `$exp`, `$ln`, `$log10`, `$sqrt`, `$sin`, `$cos`, `$tan`, `$asin`, `$acos`, `$atan`, `$sinh`, `$cosh`, `$tanh`, `$asinh`, `$acosh`, `$atanh`, `$degreesToRadians` and `$radiansToDegrees`.

- Null or missing numeric operands return null instead of failing the pipeline. `$sqrt` already handled null/missing and receives the decimal-result fix.
- Finite decimal operands retain Decimal128-compatible results instead of being converted to double. For `$log` and `$atan2`, a decimal in either argument selects decimal calculation.
- For example, `$sqrt` of Decimal128 `1.25` returns Decimal128 `1.118033988749894848204586834365638`, instead of double `1.118033988749895`.
- Existing nondecimal inputs retain the double calculation path. Decimal comparisons ignore scale alone; the four-ULP tolerance remains exclusive to doubles.

The focused suite checks **132 recorded successful MongoDB cases**, plus decimal domains, mixed numeric inputs, bounded extreme exponentials and square roots beyond double's range. The full Core suite passes **1,290 tests with 7 skipped**, with zero failures/errors; the Core package builds. The earlier backend validation belongs to the earlier batch and has not been rerun for this Core-only update.

These calculations use decimal working precision and model observable intermediate rounding, including binary128 rounding for transcendental results. This is finite-case parity, not a complete implementation of MongoDB's Intel BID library. NaN, infinity, signed zero and all extreme-exponent behavior remain outside full parity certification. MongoDB was not rerun; results use the recorded 9.0.4 evidence.

[Download the 61-case before/after comparison](../downloads/mathematical-operator-comparison.json).

### Regex and set operators: 21 fixes

All **21 targeted cases** are resolved: actionable mismatches fall from **316 to 295**, across **49 remaining operators**, with **no new actionable regressions** in the 6,495-case comparison. Raw mismatches fall from 336 to 320. The current 25 ignored cases include field-order-only differences in successful regex results; those do not affect the actionable count.

| Operator | Fixed cases | Verified behavior |
| --- | ---: | --- |
| `$regexFind` | 6 | Null/missing input or pattern returns null; null/missing options act as omitted options |
| `$regexFindAll` | 7 | Null/missing input or pattern returns `[]`; nullable options work; empty matches stop correctly |
| `$setUnion` | 4 | Tested null/missing operands return null |
| `$setDifference` | 4 | Tested null/missing operands return null |

For input `"abc"` with an empty regex, `$regexFindAll` returns matches at code-point indexes 0, 1 and 2, without the previous extra match at 3. Empty matches advance by a full Unicode code point. Empty input is searched once. This does not prohibit end-anchor matches: an earlier-started search may still find a match at the end of the input.

Required regex arguments, invalid types, flags and patterns remain validated. Capture groups and their null entries are preserved. These operators still use Java regex; this batch does not certify complete MongoDB PCRE compatibility or exact rejection codes/messages.

Validation: **208 recorded cases** for the four operators, additional Unicode/empty-input/end-anchor/capture checks, and the full Core suite (**1,500 tests, 7 skipped**, zero failures/errors). The Core package builds. This is a Core-only update; backend integration was not rerun. MongoDB results remain the recorded 9.0.4 evidence from 2026-10-25.

[Download the 21-case before/after comparison](../downloads/regex-set-operator-comparison.json).

### Bitwise, string and date-part validation: 145 fixes

All **145 targeted cases** are resolved: actionable mismatches fall from **295 to 150**, with **no new actionable regressions** across 6,495 cases. The current raw total is **175**, including **25 ignored representation differences**.

| Batch | Fixed cases | Verified behavior |
| --- | ---: | --- |
| `$bitAnd`, `$bitOr`, `$bitXor` | 42 | Reject decimal/double operands; preserve int32/int64; propagate null/missing; support empty argument identities |
| `$strcasecmp`, `$toLower`, `$toUpper`, `$substr`, `$substrBytes`, `$substrCP` | 63 | Convert tested numeric/date inputs to strings; handle null/missing; correct comparison values and substring bounds |
| `$dateFromParts` | 40 | Reject mixed calendar/ISO argument names before evaluating their values |

Bitwise operators accept integer operands only. Decimal/double inputs fail with code `14` instead of being truncated. All-int32 operands return int32; any int64 operand selects int64. Empty `$bitAnd` returns int32 `-1`; empty `$bitOr` and `$bitXor` return int32 `0`.

`$strcasecmp` returns exactly `-1`, `0` or `1`, rather than Java's comparison magnitude. The six string operators share implicit conversion of tested numeric and date inputs; null/missing becomes an empty string. Boolean and container inputs remain rejected. Date strings include UTC milliseconds. Full locale/collation and numeric-format edge parity remains uncertified.

`$substr` now uses the same byte semantics as `$substrBytes`. Negative start fails; negative length selects the remainder. Splitting a UTF-8 character fails instead of producing replacement characters. `$substrCP` uses Unicode code points, rejects fractional/out-of-int32-range positions and lengths, and requires nonnegative bounds. Index arithmetic avoids integer overflow.

`$dateFromParts` rejects any mixture of calendar `year`/`month`/`day` with `isoWeekYear`/`isoWeek`/`isoDayOfWeek`. Code `40489` and the recorded MongoDB message are preserved even when a mixed argument resolves to null or is missing. Valid calendar and ISO constructions remain supported.

Validation includes **611 saved MongoDB cases** for these operators, integer-width/Unicode/bound/date-validation tests, and a pipeline test for invalid UTF-8 byte slicing. Targeted rejection codes/messages are asserted; other rejected cases establish acceptance behavior only. The full Core suite passes **2,114 tests with 7 skipped**, with zero failures/errors, and the Core package builds. Backend integration was not rerun for this Core-only update. MongoDB results remain recorded 9.0.4 evidence, not a fresh server run.

[Download the 145-case before/after comparison](../downloads/bitwise-string-date-comparison.json).

### Date extraction and named date arguments: 78 fixes

All **78 targeted cases** are resolved: **51 date-extraction cases** and **27 named-date cases**. Actionable mismatches fall from **150 to 72**, across **21 remaining operators**, with **no new actionable regressions** in the 6,495-case comparison. Raw differences fall from **175 to 97**, including 25 ignored representation differences.

The extraction batch covers `$year`, `$month`, `$dayOfMonth`, `$hour`, `$minute`, `$second`, `$millisecond`, `$dayOfWeek`, `$dayOfYear`, `$week`, `$isoDayOfWeek`, `$isoWeek` and `$isoWeekYear`.

- UTC is the default, independent of JVM timezone and locale. The Core `{date: ..., timezone: ...}` form selects an explicit timezone; authoring support is validated separately.
- Null/missing dates return null. Date strings and numeric values are rejected instead of being parsed implicitly; use `$toDate` explicitly.
- `$week` permits week zero before the first Sunday. ISO extraction follows ISO week/year rules, with `$isoWeekYear` returning int64 in the recorded reference cases.

For `2024-01-02T03:04:05.006Z`, the corrected default results are `$dayOfWeek: 3`, `$dayOfYear: 2`, `$isoDayOfWeek: 2` and `$week: 0`.

The named-date batch covers `$dateAdd`, `$dateSubtract`, `$dateDiff`, `$dateTrunc` and `$dateToParts`. Missing required argument names and unknown options fail with typed MongoDB-compatible errors. A supplied argument that evaluates to null remains distinct from an omitted argument. These operators require supported date values rather than implicitly accepting date strings. For `$dateTrunc`, null/missing `startOfWeek` is ignored when the unit is not `week`; null/missing `iso8601` in `$dateToParts` returns null.

For example, convert a JSON date string explicitly:

```json
{"$year": {"$toDate": "2024-01-01T00:00:00Z"}}
```

Validation includes **721 recorded MongoDB cases**, checks across three JVM timezones, explicit-zone extraction, ISO/year boundaries, daylight-saving calendar arithmetic and argument-validation boundaries. Relevant rejection codes/messages are asserted; other rejected cases establish acceptance behavior only. The full Core suite passes **2,840 tests with 7 skipped**, with zero failures/errors, and the Core package builds. Backend integration was not rerun for this Core-only update.

This is finite-case evidence, not complete date/timezone/error compatibility certification. MongoDB results remain recorded 9.0.4 evidence from 2026-10-25, not a fresh server run.

[Download the 78-case before/after comparison](../downloads/date-operator-comparison.json).

### Field names and conversion: 23 fixes

All **23 targeted cases** are resolved: **10 field-operator cases** and **13 conversion cases**. Actionable mismatches fall from **72 to 49**, across **16 remaining operators**, with **no new actionable regressions** across the 6,495-case comparison. Raw differences fall from **97 to 74**, including 25 ignored representation differences.

| Operators | Fixed cases | Verified behavior |
| --- | ---: | --- |
| `$setField`, `$unsetField` | 10 | Reject document-dependent field-name references; `$unsetField` returns null for null/missing input |
| `$toString` | 7 | Tested array/object inputs become compact JSON strings |
| `$toDate` | 2 | Int32-to-date fails with code 241 under the recorded MongoDB 9.0.4 contract |
| `$convert` | 4 | Reject fractional target codes; support the tested hexadecimal conversion and document-to-binary conversion |

Field-name validation occurs before input evaluation. A field name such as `"hello"` is literal; `"$probe"` is rejected with code `4161108`. Use `{"$literal":"$price"}` to name a field literally `$price`. Tested constant expressions remain supported. Null/missing object input returns null, while invalid non-null input is still rejected. This does not certify every MongoDB constant-folding or variable-expression rule.

Container-to-string conversion preserves tested JSON contents with compact formatting. An empty `$toString` argument list remains invalid; it is different from an empty array value supplied through a field reference or `$literal`.

Explicit date conversion retains the distinction between int32 and int64: the recorded int32 cases fail, while int64 millisecond input remains supported. Conversion failures can select `onError`. Fractional numeric `to` codes fail with code `9` before `onError`; null input still selects `onNull` before target validation.

`$convert` supports the tested hexadecimal string `"ff"` with `to: "int", base: 16`, returning int32 `255`. Core accepts bases 2–36 for string-to-int/long conversion. Document conversion to `{"type":"binData","subtype":0}` encodes standard BSON bytes and preserves numeric types; other binary modes and all nested/special JSON formatting behaviors remain uncertified. These are Core capabilities, not a claim of new Studio authoring support.

Validation includes **273 recorded cases**, literal field names, selected fallback evaluation, argument-list validation, numeric widths, radix conversion and BSON binary round trips. Targeted rejection codes/messages are asserted; other rejected cases establish acceptance behavior only. The full Core suite passes **3,116 tests with 7 skipped**, with zero failures/errors, and the Core package builds. Backend integration was not rerun for this Core-only update. MongoDB results remain recorded 9.0.4 evidence, not a fresh server run.

[Download the 23-case before/after comparison](../downloads/field-conversion-comparison.json).

## Interpreting the input tables

For each argument, the test replaces only that argument in the page's example. All others stay the same. Null means an explicitly null value; missing means an absent field. Typed dates and Decimal128 use Extended JSON in the downloadable input document. Ordinary JSON strings remain strings.

Tables include numeric, string, boolean, object and array inputs, empty values, mixed arrays and null/missing cases. Advertised optional named arguments are also probed individually, including options absent from the baseline. These are individual substitutions, not the cross-product of every argument, timezone, locale or option.

**Scope:** expression evaluation inside a document. Pipeline stages, grouping accumulators and window functions need their own suites. Comparison results do not certify Studio authoring of every expression or complete released Flow execution.

The JVM timezone is fixed to `America/Toronto` and locale to `en-IN`. The updated date extraction operators use UTC unless an explicit timezone is supplied; their results no longer depend on these JVM defaults. Object field order is recorded in comparisons but ignored by the engine regression baseline because some returned maps have unstable ordering. Array order and BSON numeric types remain significant.

## Resource boundaries

An extreme `$range` endpoint exhausted the test JVM heap. This is documented on that operator's page. The bounded matrix excludes allocation stress cases; resource limits need separate process-isolated tests.

## Maintaining the reference

Core's `AllOperatorParityTest` verifies engine results against the checked-in behavior baseline. A deliberate behavior change requires reviewing affected examples, refreshing engine evidence and regenerating these pages. Reuse recorded MongoDB results only when case identities, expressions, input documents, timezone and locale are unchanged; changed cases require new MongoDB evidence. The documentation's local-link, JSON and strict-build checks validate publication structure, not engine semantics.

Operator pages are generated by `scripts/generate-operator-behavior.py` using `verification/all-operator-behavior.json`. The evidence records source and case hashes. `scripts/refresh-operator-evidence.py` validates unchanged cases, merges a current engine report with the archived MongoDB baseline and computes actionable classifications. The original evidence is retained at `verification/archive/all-operator-behavior-2026-10-25.json`. The general reference generator invokes the behavior generator so metadata-only generation cannot overwrite verified behavior.

To omit all MongoDB sections while keeping SrotaX behavior:

```sh
python scripts/generate-operator-behavior.py \
  --report verification/all-operator-behavior.json --without-mongo
```

To remove only one page's comparison section, delete the block between `BEGIN MONGO PARITY` and `END MONGO PARITY`. Regeneration restores it unless the omission option is used.


## Stage reference

The [stage reference](stages.md) follows the same structure. Its 86 cases cover all 21 registered Core stages and run through PipelineExecutor with a fresh context. These are Core behavior checks, not live MongoDB stage parity tests.

Regenerate both reference sections and the grouped navigation:

```sh
python scripts/generate-reference.py
```

Use `--without-mongo` to omit the comparison blocks from both operators and stages. Keep `reference/stage-catalog.json` prose and `examples/stages.json` examples aligned with the implementation. Stage verification runs with JDK 21 and the Core build:

```sh
mvn -f ../fluxion-core-engine/pom.xml test-compile dependency:build-classpath -Dmdep.outputFile=target/docs-classpath.txt
sh scripts/verify-stages.sh
```

The verifier compares actual results against `verification/stage-behavior.json`. Its `--record` option refreshes evidence only after intentional changes have been reviewed. Generated pages must not be edited by hand.


### Top-N and argument validation: 11 fixes

All **11 targeted cases** are resolved, reducing actionable mismatches from **49 to 38** across **10 operators**, with **no new actionable regressions** across 6,495 cases. Raw differences fall from **74 to 63**, including 25 ignored representation differences.

| Operators | Cases | Verified behavior |
| --- | ---: | --- |
| `$topN` | 6 | Null/missing input or count returns null; zero returns an empty array; omitted `sortBy` defaults to ascending |
| `$ifNull`, `$reverseArray`, `$toBool`, `$arrayToObject`, `$zip` | 5 | Reject invalid argument counts or structure |

The tested `$topN` behavior applies to Core's expression form. `$reverseArray` and `$arrayToObject` require exactly one argument (code 16020), and `$toBool` rejects an empty argument list (50723). Bare `[]` is an empty argument list; `[[]]` or `{ "$literal": [] }` supplies an empty array value. `$ifNull` requires at least two positional arguments (1257300) while preserving short-circuit evaluation and a missing final fallback. `$zip.inputs` must be a literal array of input expressions; a field-path string is rejected (34461). Full computed-input and custom padding behavior remains uncertified.

Validation includes **211 recorded cases** and **three boundary tests**. Targeted rejection codes/messages are asserted; other rejected cases establish acceptance behavior only. The full Core suite passes **3,330 tests with 7 skipped**, zero failures/errors. MongoDB results remain recorded 9.0.4 evidence from 2026-10-25, not a fresh server run. This local Core update does not include backend integration or deployment.

[Download the 11-case before/after comparison](../downloads/top-validation-comparison.json).


### Null, range and replacement handling: 23 fixes

All **23 targeted cases** are resolved, reducing actionable mismatches from **38 to 15** across **4 operators**, with **no new actionable regressions** across 6,495 cases. Raw differences fall from **63 to 40**, including 25 ignored representation differences.

| Operators | Cases | Verified behavior |
| --- | ---: | --- |
| `$split`, `$indexOfBytes`, `$objectToArray` | 8 | Return null for the tested null/missing inputs; `$split` also returns null for a null/missing delimiter |
| `$range` | 7 | Reject fractional bounds and emit int32 elements instead of int64 |
| `$replaceOne`, `$replaceAll` | 8 | Reject omitted required options and unknown options with matching codes/messages |

`$range` accepts numeric operands only when exactly representable as int32, including integral values supplied as other numeric types. The end is exclusive; step defaults to one and must be nonzero. A long iteration counter prevents int32 wraparound at the endpoints. Large-range memory-limit parity remains uncertified.

Replacement options `input`, `find`, and `replacement` are required, with omission codes 51749, 51748, and 51747 respectively. Unknown options fail with code 51750. Validation runs before evaluating operands: a present option that resolves to null/missing is distinct from an omitted option. Existing literal replacement semantics are preserved.

Validation includes **271 recorded cases** and **two boundary tests** covering numeric widths, fractional/non-finite/out-of-range values, endpoint overflow, and replacement validation order. Targeted error codes/messages are asserted; other rejected cases establish acceptance only. The full Core suite passes **3,603 tests with 7 skipped**, zero failures/errors. MongoDB results remain recorded 9.0.4 evidence from 2026-10-25, not a fresh server run. This local Core update does not include backend integration or deployment.

After this batch, the remaining actionable cases were `$tsSecond`/`$tsIncrement` (8), `$function` (6), and `$cond` (1). The subsequent accepted exception below excludes that `$cond` case. Zero remaining cases for the six operators in this batch does not certify every possible input or MongoDB version.

[Download the 23-case before/after comparison](../downloads/null-range-replace-comparison.json).


## Accepted conditional optimizer difference

On 2026-12-12, the unused-branch constant-division case was explicitly accepted:

```json
{"$cond": [1, "yes", {"$divide": [1, 0]}]}
```

Core returns `"yes"` and preserves runtime short-circuit evaluation. Recorded MongoDB
9.0.4 rejects this expression during optimization with code 2, `can't $divide by zero`.
The engine will not evaluate unused branches to reproduce that optimizer error.
This is a documented compatibility exception, not a parity fix or a claim that Mongo
always evaluates both branches. Only recorded case `mongodb-9-boundary-cases.json:14`
with its exact expression, input and observed outcomes is excluded from actionable
counts. Other `$cond` mismatches remain actionable. The raw evidence is retained.

After accepting only the conditional exception: 14 actionable cases across 3 operators; 40 raw differences comprise
25 ignored representation differences, this one accepted optimizer difference,
and the 14 actionable cases. Historical batch reports retain their original counts.


## BSON timestamp operators: out of scope

On 2026-12-12, `$tsSecond` and `$tsIncrement` were declared outside supported
business-pipeline compatibility scope. Their eight recorded mismatches (four each)
are classified `OUT_OF_SCOPE`, not fixed or matching. The operators remain registered;
runtime behavior and Studio/compiler availability are unchanged. This decision adds
no BSON timestamp input mapping or OpenAPI support. Normal business dates continue
to use Java Date/Instant. Revisit this scope only for a concrete BSON timestamp use case.

Raw evidence remains available: Java accepts ordinary timestamp-shaped objects or
returns null, while recorded MongoDB rejects those objects with codes 5687301 and
5687302. After this scope decision: **6 actionable mismatches, all in `$function`**. The **40 raw
differences** comprise 6 actionable, 8 out of scope, 25 ignored representation
differences and one accepted `$cond` optimizer difference. Historical fix reports
retain their original counts; this is a scope change, not an engine fix.


### JavaScript numeric results: one fix

Ordinary JavaScript Number results from `$function` are explicitly converted to
Java Double/BSON double, including whole numbers, NaN, infinities and negative zero.
Numbers inside arrays and plain objects follow the same rule. Strings, booleans
and null retain their values; results are detached before the JavaScript context
closes. Native arithmetic operators retain their existing numeric type rules.

BigInt and special objects, including JavaScript Date and callable results, are
explicitly unsupported. Cyclic or more than 100-level nested results fail. These
restrictions are Core behavior, not a Mongo compatibility claim. Six Java regression
tests cover scalar/nested types, non-finite values, signed zero, unsupported values,
and preservation of native integer arithmetic. Nested/special-value behavior has
not been verified against a fresh Mongo server; no live connection was configured.

The recorded scalar case now matches: JavaScript result 2 becomes BSON double 2.0.
Actionable mismatches fall **6 → 5**, with no actionable regressions. Raw differences
fall **40 → 39**: five actionable, eight timestamp cases out of scope, 25 ignored
representation differences, and one accepted conditional optimizer difference.
After that batch, the remaining five cases were field-referenced argument arrays (four) and the numeric
body (one). This local Core update does not include backend integration or deployment.

[Download the numeric-result comparison](../downloads/function-result-comparison.json).

Validation: the full Core suite passes **3,609 tests, 7 skipped**, zero failures/errors.


### JavaScript argument resolution: four fixes

All four targeted cases are resolved: actionable mismatches fall **5 → 1**, with
no actionable regressions across 6,495 cases. Raw differences fall **39 → 35**:
one actionable, eight timestamp cases out of scope, 25 ignored representation
differences and one accepted conditional optimizer difference.

`$function.args` is evaluated once before array validation. Literal arrays, field
references and computed arrays are supported. Values read from fields are data,
not expressions to evaluate again. Nested lists/maps are copied into guest arrays
and objects with Java host access disabled; JavaScript mutations do not modify the
input document. Null/missing and non-array results are rejected. Cyclic or more
than 100-level nested containers fail; full BSON argument interop remains uncertified.

| Field-referenced arguments | Recorded and current result for `function(a) { return a + 1; }` |
| --- | --- |
| `[1,2,3]` | double 2.0 |
| `[1,null,"x",3]` | double 2.0 |
| `[[1,2],[3]]` | string "1,21" |
| `[]` | double NaN |

Coverage includes 60 recorded cases (excluding the unresolved numeric body) and
three boundary tests for computed arguments, one-time resolution, guest array
semantics, input immutability and invalid values. The only remaining actionable
case is `body: "12"`. MongoDB results remain recorded 9.0.4 evidence, not a fresh
server run. This local Core change does not include backend integration or deployment.

[Download the four-case comparison](../downloads/function-args-comparison.json).

Validation: full Core suite **3,672 tests, 7 skipped**, zero failures/errors.


### JavaScript body normalization: final recorded fix

`$function.body` accepts function definitions (anonymous, named or arrow) and a
single JavaScript expression. Syntax-only parsing identifies the form before
execution. Functions are invoked directly; expressions are wrapped in a function
that returns their value. Thus `body: "12"` now returns BSON double 12.0, matching
the recorded MongoDB case. `body: "1 + 2"` returns double 3.0 in the Java tests.
There is no execution-and-retry fallback.

Bare statement bodies such as `return 12;`, multiple top-level statements and
invalid syntax are rejected. Statements inside a full function definition remain
supported. Broader Mongo preprocessing compatibility is not claimed. The normalizer
uses the parser bundled with the pinned GraalVM version; parser upgrades need
regression verification. The sandbox, timeout and argument/result conversion remain
in place. This change does not add new Studio authoring behavior.

The final actionable mismatch is resolved **1 → 0**, with no new actionable
regressions across 6,495 cases. All 61 recorded `$function` cases now match under
the comparison policy; six additional normalization tests cover functions, arrows,
expressions, invalid syntax, single execution and sandbox restrictions. Recorded
MongoDB 9.0.4 evidence was reused; MongoDB was not rerun.

**Zero actionable mismatches is not full Mongo certification:** 34 raw differences
remain (8 timestamp cases out of scope, 25 ignored representation differences and
one accepted `$cond` optimizer difference). Both-rejected cases do not establish
matching error codes/messages. Backend integration and deployment are not included.

[Download the body-normalization comparison](../downloads/function-body-comparison.json).

Validation: full Core suite **3,679 tests, 7 skipped**, zero failures/errors.


### Runtime BSON allocation optimization

Profiling identified temporary BSON wrappers/container trees and BigDecimal conversion
in common comparison, type and truthiness paths. The current Core implementation uses
Java-native comparisons for homogeneous integral or floating-point inputs, strings,
booleans and Date pairs. NaN ordering, signed-zero equality and UTF-8 string ordering
are preserved. Common scalar checks avoid wrappers; nested type/truthiness checks
validate values without constructing BSON container trees.

Mixed floating/integer, decimal and complex document/array comparisons retain BSON
fallback behavior. Decimal128 validation, worker transport encoding, `$bsonSize` and
binary serialization are unchanged. No database connection is involved in these
in-memory conversions. Existing unsupported-case behavior remains unchanged.

Local synthetic measurements (median across three separate JVMs per variant,
OpenJDK 21.0.6, 256 MiB heap, six warmup and seven measurement rounds):

| Workload | Before ns/op | After ns/op | Before bytes/op | After bytes/op |
| --- | ---: | ---: | ---: | ---: |
| compare-int | 14.6 | 2.9 | 32.0 | 0.0 |
| compare-double | 307.6 | 4.7 | 1722.0 | 0.0 |
| type-container | 182.1 | 154.4 | 1232.0 | 320.0 |
| truthy-container | 178.7 | 156.2 | 1232.0 | 320.0 |
| sort-1024 | 260885.2 | 55575.4 | 1009912.0 | 7400.0 |
| expression | 124.1 | 100.8 | 224.0 | 96.0 |
| compare-container | 1053.3 | 1060.6 | 4704.0 | 4608.0 |

Allocated bytes are current-thread totals from ThreadMXBean, not retained heap. One
sort operation includes copying/sorting 1,024 integers; the expression workload is
`$cond`/`$gt`/`$type`, not a full backend request. Checksums match. Separate JFR
allocation sampling corroborated BigDecimal, BSON numeric wrapper and map allocations.
These are synthetic measurements without JMH confidence intervals, not production
latency/throughput guarantees. The complex comparison control has no meaningful
timing improvement; it remains a possible future profiling target.

Differential tests cover a fixed cross-type matrix, 5,000 randomized numeric pairs,
and invalid nested inputs against the frozen original implementation. Full Core suite:
**3,682 tests, 7 skipped**, zero failures/errors. All **6,495** comparison result/acceptance
outcomes remain unchanged under the document-order policy; **zero actionable mismatches**
remain. Nine existing statistics diagnostics vary only in Set iteration order, with
unchanged error classes/codes. Recorded Mongo evidence was reused; no live Mongo or
backend load test was run, and no deployment was performed.

Engine reproduction: `scripts/benchmark-bson-conversions.sh`; raw measurements and
methodology: `verification/bson-performance/README.md` in the engine repository.
[Download the measured summary](../downloads/bson-performance-summary.json).
