# Observability

Management and Runtime use Spring Boot Actuator for health and the OpenTelemetry API/SDK for metrics and distributed traces. No Micrometer exporter, Java agent, or public metrics API is required. Spring's transitive Micrometer dependencies remain; its default metrics export and tracing are disabled to avoid duplicate pipelines.

## Enable telemetry

This guide applies to both hosted and self-hosted deployments that include the OpenTelemetry implementation. Deploy the matching Management and Runtime builds before configuring probes. Merely changing environment variables on an older build does not add these capabilities.

Health endpoints report current availability. OpenTelemetry metrics and traces are exported separately; calling a health endpoint does not collect metrics.

## Configuration

Export defaults to **disabled**. Configure each application independently:

```sh
SROTAX_TELEMETRY_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://collector:4318
OTEL_SERVICE_NAME=srotax-management
SROTAX_ENVIRONMENT=staging
OTEL_METRIC_EXPORT_INTERVAL=30000
OTEL_TRACES_SAMPLER_ARG=0.1
```

Use `OTEL_SERVICE_NAME=srotax-runtime` for Runtime. Without a service override, each application's Spring name is used. Endpoint is an OTLP **HTTP/protobuf base URL**, without `/v1/metrics` or `/v1/traces`; the SDK appends those paths. This integration supports HTTP/protobuf only. Use HTTPS for transport outside a trusted private network. Optional `OTEL_EXPORTER_OTLP_HEADERS` supplies comma-separated `name=value` headers; URL-encode values containing reserved characters. Treat it as a secret. Local launcher forwards these settings from the selected local environment files. Do not run a separately configured instrumentation agent alongside this SDK.

Sampling is parent-based, with the configured ratio for new roots (0–1); the interval must be 1,000–300,000 ms. Spans export in bounded batches; network export timeout is two seconds. Exporter failures do not change readiness or fail business requests. Queues are bounded, so telemetry may be dropped during collector outages. Each process has a unique `service.instance.id`. Deployment environment is an operator-provided resource value, not the API key's Development/Production environment.

Workers receive only explicitly allowed telemetry settings after their inherited environment is cleared. Database, authentication and Copilot credentials are not forwarded. Worker service names append `-worker`. The SDK is initialized before Core instruments are created. W3C trace context passes through the framed worker protocol, joining HTTP → execution → worker → Core spans. Baggage is not propagated. Studio's returned debug trace remains separate and unchanged.

## Health endpoints

Both applications expose these on their normal application port:

| Endpoint | Meaning |
| --- | --- |
| `/actuator/health/liveness` | Spring application liveness, independent of database and workers |
| `/actuator/health/readiness` | Application accepts traffic and cached database validation is healthy; Runtime additionally requires a warmed, live worker |
| `/actuator/health/execution` | Pool is open with at least one warmed, live worker |

Responses contain only `{"status":"UP"}` or `{"status":"DOWN"}` (200/503 for dependency checks). Actuator lifecycle states may also use OUT_OF_SERVICE. Health details, metrics, env, heap dumps and all other Actuator routes are not publicly authorized. Keep backend ports on the private network. Existing `/api/management/status` and `/api/runtime/status` now use the same readiness result and return 503 when unavailable; their service/status response shape is unchanged.

A database check runs every five seconds after the previous check completes, using the restricted application data source. Hikari acquisition timeout is two seconds; validation has a two-second driver timeout. HTTP probes read cached state immediately, and a successful assessment expires after 15 seconds. This checks connectivity, not schema completeness or all application queries. Do not use readiness as the platform's restart/liveness trigger during a shared database outage.

Busy workers remain healthy. Runtime fails readiness only when no warmed live worker exists, or the pool is closed. Management retains authoring availability when preview workers are unavailable; execution health reports the outage. Dead idle workers are detected and replaced without waiting for a customer request. Existing 256-request recycling remains; this change does not implement warm replacement. Set platform probe failure thresholds to tolerate short replacement intervals.

## Measurements

- `http.server.request.duration` histogram in seconds, labeled with normalized method, route template and response status; `http.server.active_requests`.
- `srotax.execution.duration`, `srotax.execution.queue.duration`, `srotax.execution.attempts` with bounded outcome categories. These measure worker calls, not the entire HTTP/database path.
- `srotax.workers` by configured/live/idle/busy/starting state; `srotax.execution.queued`; worker retirements and replacement failures.
- `srotax.runtime.results` distinguishes successful business results from execution/validation failures even when HTTP status is 200.
- `srotax.database.available`, connection counts (active/idle/pending/limit), acquisition/use duration, acquisition timeout count.
- Per-process JVM heap/non-heap usage, heap limit, threads, GC collections/time, and process CPU utilization for parent and worker JVMs. These are not container RSS or total container memory; collect those from the hosting platform.
- Existing Core stage invocation/input/output/duration metrics exported through its OTel API. Tenant, pipeline and stage attributes are stripped from Core metrics to bound series cardinality. Core stage traces retain structural attributes only.

No raw HTTP path, query string, request/response body, API key, session credential, SQL statement, or exception message is deliberately exported. Core exception events, status descriptions and tenant/pipeline identifiers are stripped by the export boundary. HTTP tracing covers synchronous servlet requests; current product APIs are synchronous. Detailed JDBC query spans and outbound identity-provider/Copilot spans are not instrumented by this implementation.

Workers can be forcibly terminated by deadlines, crashes or recycling; their last unexported telemetry may be lost. Parent failure counters remain the authoritative availability signal. Telemetry is not the durable execution-history record.

## Collection and dashboards

The [Collector configuration example](../downloads/otel-collector.yaml) provides a private collection pipeline: apps push OTLP to port 4318; the Collector exposes metrics on 9464 for Prometheus and forwards traces to `TRACE_BACKEND_OTLP_ENDPOINT`. Use a Collector distribution containing the Prometheus exporter. Do not publish either collector port to customers. Supply production authentication, TLS, storage, resource limits, and trace-backend configuration in the deployment environment.

Prometheus scrapes the Collector; Grafana queries Prometheus for metrics and a trace backend for traces. Metric names can be translated by the Prometheus exporter; write dashboard queries against actual exported names. This example does not provision monitoring infrastructure or send notifications. Dashboards, production alert rules, notification destinations and end-to-end alert delivery remain deployment work.

## Check the installation

From the backend host or private network, inspect the services directly. These examples use the default local ports; substitute your configured addresses.

```sh
curl --fail-with-body http://127.0.0.1:8080/actuator/health/liveness
curl --fail-with-body http://127.0.0.1:8080/actuator/health/readiness
curl --fail-with-body http://127.0.0.1:8081/actuator/health/readiness
curl --fail-with-body http://127.0.0.1:8081/actuator/health/execution
```

Check these endpoints on the Java services. The supplied Studio proxy routes application APIs; it does not route `/actuator/*` to a backend. The public service status routes remain available through the application's normal API routing.

1. Confirm readiness and execution health return 200 after startup.
2. Confirm the Collector receives telemetry from each configured parent and worker service. Allow at least one configured metric interval after a measurement.
3. Run a preview or released decision against a dedicated staging fixture. Find its connected HTTP, execution, worker and Core spans in the trace backend. Sampling can omit an individual trace; temporarily use a ratio of 1 in an isolated test deployment when verifying linkage.
4. Check the Collector's private Prometheus endpoint and confirm Prometheus can scrape it. Metric names and labels can differ from Micrometer dashboard templates.
5. Test failure and recovery in staging. A database outage should fail readiness without failing liveness. A worker outage should fail Runtime readiness; Management should retain authoring readiness if its database is healthy.
6. Configure alert destinations and verify both an incident notification and a recovery notification. Application instrumentation alone does not demonstrate alert delivery.

### Prometheus and Grafana

Applications push OTLP to the Collector. Prometheus reads metrics from the Collector, not from the application health endpoints. For the supplied Collector example, a Prometheus scrape job can be:

```yaml
scrape_configs:
  - job_name: srotax-collector
    scrape_interval: 15s
    static_configs:
      - targets: ["collector:9464"]
```

The hostname must resolve on your private network. Configure Grafana to query Prometheus for metrics and a separate trace backend for distributed traces. Prometheus does not store traces. Start with panels for readiness, request rates and errors, HTTP and execution latency, worker capacity and queue pressure, database connections, and memory.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Health endpoint returns 404 or the Studio page | Check the deployed backend version and call its private address directly; do not assume the Studio SPA forwards Actuator routes. |
| Readiness is 503 but liveness is 200 | Check database connectivity and, for Runtime, execution health. Wait for the next database assessment after recovery. Avoid restarting every instance for a shared database outage. |
| Execution health is 503 | Check worker startup/replacement failures and container resources. A busy pool alone should remain healthy. Short replacement intervals may occur during recycling. |
| No metrics reach the Collector | Confirm export is enabled in each application, restart/redeploy after configuration changes, and check endpoint reachability and authentication. Use an HTTP/protobuf base URL, not a gRPC endpoint or a URL ending in `/v1/metrics`. |
| Metrics exist but an individual trace is missing | Check sampling, trace-backend export, and the parent/worker service names. Abrupt worker termination can discard buffered spans. |
| An existing dashboard is empty | Inspect actual metric names and labels in Prometheus and adapt its queries; Micrometer dashboards are not automatically interchangeable. |
| Collector is down | Business execution should continue. Restore collection and check for telemetry gaps; buffered telemetry is bounded and may be lost. |

## Hosted and self-hosted operation

For hosted SrotaX, configure the collector, credentials and alert routing separately for staging and production. For self-hosted installations, use the customer's approved collector and monitoring destination; no SrotaX-hosted telemetry destination is required. Apply the same private-network and secret-handling rules in both models.

## Verification and current scope

The implementation has been verified with isolated backend tests and packaged worker JARs against a loopback OTLP receiver. Tests cover trace linkage, payload exclusion, collector failure, worker lifecycle and readiness recovery. This is evidence for application behavior, not proof that your deployment's dashboards or alerts are operational.

Production collector/storage provisioning, dashboards, alert rules and verified notification delivery remain deployment work. Detailed outbound identity-provider/Copilot and JDBC query spans are not implemented. Collect host/container memory separately from JVM metrics.
