# Companion FastAPI demo

This optional local API mirrors the Flutter project's controlled-data workflow. The Flutter app continues to use its own in-memory state; it is not connected to this service.

The service accepts fictional `@example.test` addresses only, hashes and discards the raw address, enforces the app's 60-second duplicate cooldown and 15-minute expiry, and simulates normal, recovered transient, and permanent notification outcomes. A Help-Desk demo role can list requests, run expiry checks, and record manual-review actions.

It does not authenticate real people, send messages, access an identity provider, or change credentials. State and audit events are in memory and reset when the process restarts. The fixed demo token is not production authentication.

## Run locally

From this folder, create and activate a virtual environment, install `requirements.txt`, then run:

```text
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for interactive API documentation. The local Help-Desk token is `helpdesk-demo-token`.

The OpenAPI contract is maintained in `../docs/openapi.yaml`.
