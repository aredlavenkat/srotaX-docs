# Supported schema format

Models and contract sections use nested OpenAPI-style Schema Objects. The supported subset is intentionally narrower than unrestricted OpenAPI or JSON Schema.

```json
{
  "type": "object",
  "properties": {
    "subtotal": {"type": "number", "example": 75},
    "customer": {
      "type": "object",
      "properties": {"name": {"type": "string"}},
      "required": ["name"]
    },
    "items": {"type": "array", "items": {"type": "string"}}
  },
  "required": ["subtotal"]
}
```

| Feature | Supported representation |
| --- | --- |
| Object | `type: object`, `properties`, optional `required` array |
| Scalar (backend/API) | `string`, `integer`, `number`, `boolean` |
| Date/time | `type: string`, `format: date-time` |
| List | `type: array`, `items` schema; `{}` permits unspecified item type |
| Metadata | `title`, `description`, `example` where accepted |
| Model reference | `$ref: #/components/schemas/{modelId}` |

Stored refs use model UUIDs, not names. OpenAPI import/export converts readable external component names at the boundary. `$ref` objects cannot add sibling custom fields. Examples must match scalar types.

Unsupported keywords are rejected, including unrestricted `oneOf`, `allOf`, `anyOf`, `enum`, validation constraints such as `minimum`, and arbitrary `additionalProperties`. Use a decision or validation step for business constraints supported by the editor.

Property names must match `[A-Za-z_][A-Za-z0-9_]*`. The current parser enforces a 64-field limit and nesting checks; model resolution also checks expanded references and cycles. Do not use recursive schemas.

This page is derived from `srotax-core/SchemaContracts.java` and model resolution, not a claim of full OpenAPI conformance.

## Numeric formats (backend/API)

The backend model and Data Contract implementation supports these mappings as of the tested 2026-12-12 snapshot:

| Schema type | Format | Java input | BSON transport |
| --- | --- | --- | --- |
| `integer` | `int32` | `Integer` | Int32 |
| `integer` | `int64` (also the integer default) | `Long` | Int64 |
| `number` | `double` (also the number default) | `Double` | Double |
| `number` | `float` | `Float` | Double; BSON has no float32 type |
| `number` | `decimal128` | Finite `BigDecimal`, validated for Decimal128 | Decimal128 |

```json
{
  "type": "object",
  "properties": {
    "quantity": {"type": "integer", "format": "int32"},
    "totalCount": {"type": "integer", "format": "int64"},
    "measurement": {"type": "number", "format": "double"},
    "price": {"type": "number", "format": "decimal128"}
  }
}
```

`decimal128` is a format supported by this backend; do not assume every OpenAPI tool supports it. `decimal64` and unsupported numeric formats are rejected. Integer fractions and out-of-range values are rejected. Decimal128 input must be exactly representable within its precision and range; input validation does not silently round an inexact value. Full Decimal128 special-value behavior is not yet supported.

Plain JSON fractions without a decimal128 field contract become doubles. Numeric normalization applies at preview, runtime and child-flow boundaries. Operator result types depend on operator rules as well as input types.

**Studio limitation:** the current Studio schema parser still accepts `format` only for string `date-time` and does not accept `integer`. The numeric schema above documents backend/API support; it cannot yet be imported or edited through that Studio parser. Existing Studio `number` fields use the default double behavior.

## Missing and null

An absent field is distinct from a field explicitly set to null. Missing computed output fields are omitted; explicit null remains in the result. Missing array elements serialize as null. Required input fields still reject null. A schema `example` is not a runtime default and does not populate missing inputs.
