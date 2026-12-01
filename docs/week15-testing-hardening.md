# Week 15 — Testing and hardening

## Functional testing checklist

- [ ] App opens at desktop and narrow/mobile widths; Barbie Pink `#FF1493` theme is visible.
- [ ] Signed-out screen shows role choices and hides workflow actions.
- [ ] Account Holder can submit a fictional valid address but cannot view the shared queue; Help-Desk cannot submit.
- [ ] Help-Desk can run expiry checks; Account Holder cannot.
- [ ] Empty and malformed email inputs show validation messages and create no request.
- [ ] A second request for the same address inside 60 seconds is blocked.
- [ ] Normal delivery, transient failure/recovery, and permanent failure/manual review are represented.
- [ ] Only Help-Desk sees/enables the manual-review action for a permanent failure.
- [ ] Audit events can be viewed as JSON; no password or token fields appear.
- [ ] Sign out returns to the gated screen without deleting the in-memory queue.

## Security and validation cases

| ID | Scenario | Expected result |
|---|---|---|
| SEC-01 | Try workflow actions while signed out | Request form and queue are not shown. |
| SEC-02 | Account Holder runs expiry check | Control is disabled. |
| SEC-03 | Help-Desk submits reset request | Submit control is disabled. |
| SEC-04 | Submit blank or malformed address | Validation blocks submission; queue stays unchanged. |
| SEC-05 | Repeat same address before cooldown expires | Request is rate-limited and event is logged. |
| SEC-06 | Inspect audit JSON after a request | Event metadata only; no credentials, token, or password. |
| SEC-07 | Select permanent delivery failure | Manual review is simulated; no reset is executed. |
| SEC-08 | Treat browser role choice as real security | Documentation identifies client-only role checks as unsuitable for production authorization. |

## Regression and integration notes

Week 13 queue, format validation, duplicate cooldown, delivery simulation/retry paths, expiry, manual-review behavior, and audit JSON are retained. There is no live network API. A future controlled mock integration should use synthetic records, HTTPS/TLS, certificate validation, server-side role checks, least privilege, schema validation, rate limiting, redacted logs, and secrets outside source code. Never put credentials or tokens in URLs or logs. The OpenAPI file is a proposed contract, not an active endpoint.

## Automated coverage

`test/widget_test.dart` checks initial role gating, role-specific action availability, and invalid-email rejection. I attempted to run Flutter analysis and tests in this environment, but the commands stalled without returning output and had to be stopped. Treat these checks as not verified here; run them locally and replace this note with the actual output. Manual checklist cases are for browser execution.

| Check | Result |
|---|---|
| `flutter analyze` | Attempted; stalled without output in this environment; no result. |
| `flutter test` | Attempted; stalled without output in this environment; no result. |
| Manual browser checklist | Not run; complete above. |
