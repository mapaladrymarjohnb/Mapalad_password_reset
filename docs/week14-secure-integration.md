# Week 14 — Secure integration

## Demonstration scope

This Flutter client simulates sign-in through role buttons; it does not ask for usernames or passwords and has no identity provider. Use fictional data only. No token is generated, no password is stored or changed, and no message is sent.

## Roles and controlled actions

| Demo role | Allowed in this UI | Blocked in this UI |
|---|---|---|
| Account Holder | Create a fictional reset request and choose a delivery simulation | View the shared queue, run expiry checks, record Help-Desk action |
| Help-Desk | View request queue, run expiry check, record manual review after simulated permanent delivery failure | Submit reset request |
| Signed out | Choose a demo role | Workflow panel/actions remain unavailable |

These are client-side demonstration gates only. A browser user can alter client state, so this design does not prove real access security. A real service must authenticate on the server and independently authorize each action.

## Validation and mock API integration

The Week 13 email-format validator, duplicate cooldown, expiry, simulated delivery paths, and audit events remain active. A separate FastAPI companion service now demonstrates corresponding endpoints; its contract is documented in [`openapi.yaml`](openapi.yaml), and its source and run notes are in [`../api`](../api/README.md). The Flutter app still uses in-memory state and makes no network calls to that service. The API accepts fictional `@example.test` addresses only and uses a fixed local Help-Desk demo token.

Keep the service and app as separate demonstrations unless an approved integration is required. A future client integration should put HTTP calls behind a small API client, validate request and response schemas, handle timeouts and errors, and use synthetic fixtures. Do not treat the companion API's demo token or in-memory role checks as production authentication.

## HTTPS and security concepts

Use HTTPS/TLS for all deployed API traffic, validate certificates, keep secrets out of source and browser storage, require server-side authentication and role checks, enforce least privilege and rate limits, avoid credentials/tokens in URLs and logs, redact audit data, and return generic account responses where account enumeration is a concern. These are concepts for a future server; they are not implemented by the local simulation.

## Security scenarios

See the detailed SEC-01 through SEC-08 cases in [`week15-testing-hardening.md`](week15-testing-hardening.md): signed-out access, cross-role controls, bad input, cooldown, audit contents, failure path, and client-only role limitations.

## Screenshot evidence

The saved captures and their visible states are cataloged in [`screenshot-evidence.md`](screenshot-evidence.md). The manual-review image shows the audit event history, while the file named `week14-helpdesk-queue.png` shows the signed-out screen with an empty queue.

![Audit history showing the simulated manual-review event](screenshots/week14-manual-review-queue.png)

![JSON audit dialog](screenshots/week14-json-audit-log.png)
