# Password Reset Request Workflow (Weeks 13–17)

A student Flutter Web demonstration that extends the existing Week 13 request workflow with simulated role access, test plans, and final evaluation materials. The interface keeps the Barbie Pink theme (`#FF1493`).

## Safety boundary

Use fictional test addresses only. The application does not collect passwords, generate reset tokens, send email, contact an identity provider, or perform a real account reset. Requests and audit events live in memory and disappear when the page reloads. Role selection is a demonstration control in the browser, not production authentication or authorization.

## Run the demo

From the project directory, run `flutter pub get`, then `flutter run -d chrome`. Run `flutter analyze` and `flutter test` for the available code checks. See [docs/week15-testing-hardening.md](docs/week15-testing-hardening.md) for manual scenarios and the actual results recorded for this submission.

## Existing Week 13 workflow

The app retains fictional email format validation, request creation, a 60-second duplicate-request cooldown, simulated normal/transient/permanent notification outcomes, bounded retry, 15-minute expiry checks, help-desk manual-review action, and structured JSON audit events.

## Week 14–17 additions

- Simulated Account Holder and Help-Desk sign-in choices with action gating.
- An in-app evidence guide for screenshots.
- Functional/security scenarios and Flutter widget tests.
- Performance and deployment evaluation plan, with no invented measurements.
- User Acceptance Testing, architecture/data flow, alternatives, risks, recommendation, and final checklist.
- An OpenAPI 3.1 contract for a proposed mock service. It documents a future mock API shape; the current app remains an in-memory client-side simulation.

## Project map

- `lib/main.dart` — Flutter UI and Week 13/14 in-memory behavior.
- `test/widget_test.dart` — automated widget checks.
- `docs/week13-password-reset-workflow.md` — Week 13 request workflow, safe demo steps, and screenshot evidence.
- `docs/week14-secure-integration.md` — simulated roles, security concepts and API boundary.
- `docs/week15-testing-hardening.md` — testing checklist, security cases and test run record.
- `docs/week16-performance-deployment.md` — workload plan and deployment/recovery plan.
- `docs/week17-final-evaluation.md` — UAT, architecture, alternatives and final checklist.
- `docs/openapi.yaml` — mock API contract proposal.
- `api/` — optional local FastAPI companion service and setup notes.
- `docs/project_design.docx` — integrated Flutter, API, security and assessment design brief.

## Optional local API companion

The FastAPI service in `api/` mirrors the existing request, delivery-simulation, Help-Desk and expiry workflow. It accepts only fictional `@example.test` addresses and uses in-memory data. The Flutter app still runs its original in-memory demonstration and does **not** call this API; the service is a separate API exercise, not a production reset system.

To run it, create a Python virtual environment in `api/`, install `requirements.txt`, and start `uvicorn main:app --reload`. The interactive API page is at `http://127.0.0.1:8000/docs`. Use `helpdesk-demo-token` only for the local Help-Desk routes. The matching contract is in `docs/openapi.yaml`.

## Screenshot evidence

The saved browser captures, with captions describing each image's visible state, are in [docs/screenshot-evidence.md](docs/screenshot-evidence.md). That gallery also identifies captures whose file names do not match the screen shown.

For a new submission capture, use the in-app guide and the Week 13–17 evidence checklist. Save new images under `docs/screenshots/` and update the gallery captions.
