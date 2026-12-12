# Runtime API

Send one JSON document to:

```text
POST /api/runtime/decisions/{decisionId}/execute
Authorization: Bearer <runtime-api-key>
Content-Type: application/json
```

The key determines organisation, workspace, and environment. Do not send those as body fields to select another scope. The request body is the decision's input document.

## Successful execution

The response includes `success`, `data`, and execution metadata such as `runId`. Check `success` before using `data`; preserve `runId` for troubleshooting. Do not assume every HTTP 200 is a successful decision evaluation.

## Verified failure cases

| Case | Observed behavior |
| --- | --- |
| Invalid API key | HTTP 401 |
| No active release containing the asset | HTTP 404 |
| Wrong type for required input | Failed execution; no successful result |

These cases are verified by the documentation walkthrough. Other limits and error details are deployment-specific; do not treat this table as an exhaustive HTTP error schema.

The runtime OpenAPI document currently describes a generic response object. Applications should not assume an undocumented exhaustive generated error model. The source snapshot is `reference/runtime-openapi.json` in the documentation repository.

[Download the runtime OpenAPI snapshot](../downloads/runtime-openapi.json).

## Operator failures

In the tested 2026-12-12 backend snapshot, a typed expression error fails the pipeline. Runtime returns **HTTP 422** with `success: false`, and execution history records a failed run. The public `errors` entries preserve the operator code as a **string** and its message. For example, an invalid `$slice` first operand produces an entry with code `"28724"`; the message identifies the invalid operand type.

These typed errors survive worker transport. Preview reports the failure with **HTTP 200 and `success: false`**, including the failure trace, so always inspect the success flag. Messages preserve the tested MongoDB operator text, without MongoDB's namespace/execution-context prefix. Unexpected internal exceptions remain sanitized; this is not a promise that every failure has a MongoDB code.

Numeric inputs follow the [model field formats](../reference/schemas.md#numeric-formats-backendapi). The new numeric formats are backend/API capabilities; the current Studio schema parser does not yet expose them. See [the parity evidence](../reference/operator-parity.md) for tested operators and remaining limitations.
