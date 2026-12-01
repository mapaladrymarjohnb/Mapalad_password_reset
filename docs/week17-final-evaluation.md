# Week 17 — Final solution evaluation

## User Acceptance Testing

Acceptance covers a classroom simulation with fictional data only.

| UAT | User action | Acceptance condition | Status |
|---|---|---|---|
| UAT-01 | Open app and review safety notice | Mock-only warning and pink workflow visible | Browser check pending |
| UAT-02 | Continue as Account Holder | Form and submit available; shared queue and expiry controls hidden | Automated widget coverage; manual check pending |
| UAT-03 | Submit fictional valid address | One request appears; message confirms no password changed | Manual check pending |
| UAT-04 | Continue as Help-Desk | Submit disabled; expiry enabled | Automated widget coverage; manual check pending |
| UAT-05 | Permanent delivery scenario | Exception shown; Help-Desk can record manual action | Manual check pending |
| UAT-06 | Inspect audit JSON | Structured events, no password/token fields | Manual check pending |
| UAT-07 | Open evidence guide and docs | Weeks 14–17 materials discoverable | Manual check pending |

Mark manual UAT complete only after performing and recording it in a browser.

## OpenAPI mock contract

[`openapi.yaml`](openapi.yaml) documents the local FastAPI companion service. It uses fictional `.test` addresses and contains no reset-token or password fields. The Flutter app is still not connected to the service; it retains its in-memory demonstration.

## Architecture and data flow

Current shape: Flutter Web presentation and workflow logic in `lib/main.dart`; requests and audit events held in page-session memory; no database, email, or identity-provider connection. A user chooses a demo role, UI controls gate actions, input format is checked, then a simulated request enters the in-memory queue and produces audit metadata. The optional FastAPI service in `api/` separately demonstrates a mock API contract with in-memory records and a local Help-Desk demo token. The Flutter client does not call it. No sensitive secret should traverse this classroom prototype.

## Architecture alternatives

| Option | Advantages | Costs / limits | Fit |
|---|---|---|---|
| Single Flutter client, in-memory state | Simple to teach and run; no account infrastructure | Refresh loses state; role checks are not security; limited concurrency | Recommended for this controlled student demo |
| Flutter plus standalone mock REST service | Teaches API boundaries and server validation | Extra service and setup; still synthetic; current app is not integrated | Companion API is available for separate local exploration |
| Production identity/reset platform | Mature identity controls and operational support | Requires approved provider, threat/privacy review, and operational ownership | Outside this project scope |

## Recommendation, limitations, risks and maintenance

Keep the in-memory Flutter simulation as the primary assignment workflow. The companion API is a separate learning aid and is not a production service or part of the Flutter data flow. Browser role selection and the API's fixed demo token are not production authorization; data is ephemeral. Do not deploy either demonstration as a real reset service. Risks include mistaking demo controls for security, entering real email data, or claiming the Flutter app is integrated with the API. Keep warnings visible and use reserved fictional addresses. After future integration work, update the architecture, API contract, and evaluation together.

## Final submission checklist

- [ ] Capture screenshots listed in the evidence guide.
- [ ] Run `flutter analyze` and `flutter test`; record actual results in `week15-testing-hardening.md`.
- [ ] Complete manual functional/security scenarios and UAT; record outcomes.
- [ ] Leave performance scenarios marked planned until measured; attach actual workload data if run.
- [ ] Confirm OpenAPI is described as proposed mock documentation, not a live API.
- [ ] Verify no real credentials, password fields, reset tokens, or production data were added.
- [ ] Include README, source, tests, and docs in submission.

## Screenshot evidence

The saved browser captures and their visible states are cataloged in [`screenshot-evidence.md`](screenshot-evidence.md). Capture any missing submission views listed in the in-app guide before final submission.
