# Week 16 — Performance and deployment evaluation

## Performance plan (planned; no measurements claimed)

The current app is local and in-memory, so API/network latency is not measurable. If a mock service is added, use a controlled test environment and synthetic accounts.

| Workload | Planned method | Measurements |
|---|---|---|
| UI baseline | Cold-load and warm-load in Chrome on documented device/browser; repeat 10 times | Load time, first usable screen, console errors |
| Normal requests | 1 user, then 10 concurrent simulated clients; 100 requests each against mock API | p50/p95/p99 latency, throughput, HTTP errors |
| Burst/rate limit | Short burst at 2× expected classroom load | Response time, rejected requests, UI responsiveness |
| Failure/recovery | Inject 5xx, timeout, delayed responses | Retry count, recovery time, duplicate side effects, surfaced errors |
| Reliability | 30-minute steady run plus refresh/reconnect checks | Error rate, crashes, memory trend, data loss behavior |

Record browser/version, device, build mode, date, workload, raw timings, and error counts. Measure client and service boundary separately. Report only values actually measured. An initial classroom target to evaluate (not a result or guarantee) is p95 below 2 seconds and under 1% unexpected errors at the stated load.

## Deployment plan

1. Run formatter, analyzer, automated tests, and production web build; review build output.
2. Deploy to a restricted demo host over HTTPS with a valid certificate. Configure Flutter entry point and client-side routing if used.
3. Label the environment as a mock and use fictional data only; no production identity integration.
4. Verify landing page, role gates, request scenarios, responsive layout, and browser console.
5. Keep the artifact, revision, configuration notes, and prior known-good artifact for rollback.

## Monitoring, recovery and rollback

For the static UI, monitor availability, TLS certificate expiry, browser JavaScript errors without sensitive values, and deployment health. If a mock backend is added, monitor latency/error rates, availability, rate-limit counts, and redacted audit logs. On failure, disable the demo link or restore the last known-good static build, retain sanitized diagnostics, verify revision and HTTPS, then rerun smoke scenarios. Current state is in memory, so page refresh loses requests; database recovery is not applicable. Any future persistence requires backup/restore and retention planning.

## Results status

No performance or deployment measurements have been taken in this documentation change. Fill in actual results only after executing the scenarios; do not report the example target as a result.
