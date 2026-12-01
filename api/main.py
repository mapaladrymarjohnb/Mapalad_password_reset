"""Companion API for the Project 17 controlled-data workflow demonstration.

The Flutter app remains an in-memory client-side simulation. This separate
service mirrors its request, delivery, help-desk, and expiry behaviors for API
learning. It never sends email, verifies a real identity, or changes passwords.
"""

from __future__ import annotations

import hashlib
import re
from datetime import datetime, timedelta, timezone
from typing import Literal
from uuid import uuid4

from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

app = FastAPI(
    title="Project 17 Password Reset Request Mock API",
    version="1.0.0",
    description=(
        "Local controlled-data companion to the Flutter workflow. It simulates "
        "requests and help-desk actions; it does not send email or reset accounts."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

REQUEST_TTL = timedelta(minutes=15)
DUPLICATE_COOLDOWN = timedelta(seconds=60)
DEMO_HELPDESK_TOKEN = "helpdesk-demo-token"

requests_by_id: dict[str, dict] = {}
recent_request_by_fingerprint: dict[str, datetime] = {}


def now() -> datetime:
    return datetime.now(timezone.utc)


def iso(value: datetime) -> str:
    return value.isoformat(timespec="seconds").replace("+00:00", "Z")


def require_helpdesk(authorization: str | None = Header(default=None)) -> str:
    if authorization != f"Bearer {DEMO_HELPDESK_TOKEN}":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A valid local Help-Desk demo token is required.",
        )
    return "helpdesk"


class CreateRequest(BaseModel):
    email: str = Field(min_length=8, max_length=120)
    delivery_scenario: Literal["normal", "transient", "permanent"] = "normal"

    @field_validator("email")
    @classmethod
    def allow_fictional_test_email_only(cls, value: str) -> str:
        normalized = value.strip().lower()
        if not re.fullmatch(r"[^@\s]+@example\.test", normalized):
            raise ValueError("Use a fictional address ending in @example.test.")
        return normalized


def add_event(record: dict, event: str, result: str, actor: str) -> None:
    record["events"].append(
        {"at": iso(now()), "event": event, "result": result, "actor_role": actor}
    )


def public_record(record: dict) -> dict:
    return {key: value for key, value in record.items() if key != "fingerprint"}


def get_request(request_id: str) -> dict:
    record = requests_by_id.get(request_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Request not found.")
    return record


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "mode": "controlled-data-demo"}


@app.post("/api/v1/reset-requests", status_code=status.HTTP_202_ACCEPTED)
def create_reset_request(payload: CreateRequest) -> dict:
    moment = now()
    fingerprint = hashlib.sha256(payload.email.encode("utf-8")).hexdigest()
    previous = recent_request_by_fingerprint.get(fingerprint)
    if previous is not None and moment - previous < DUPLICATE_COOLDOWN:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="A recent request is already recorded for this demo address.",
        )
    recent_request_by_fingerprint[fingerprint] = moment

    request_id = f"PR-{uuid4().hex[:8].upper()}"
    record = {
        "id": request_id,
        "account_hint": f"test-account-{fingerprint[:6]}",
        "status": "Verification handoff pending",
        "delivery_status": "Queued",
        "delivery_attempts": 0,
        "created_at": iso(moment),
        "expires_at": iso(moment + REQUEST_TTL),
        "events": [],
        "fingerprint": fingerprint,
    }
    add_event(record, "reset.request_created", "accepted; no password content stored", "account_holder")
    add_event(record, "identity.verification_handoff", "pending authorized verification", "workflow")

    scenario = payload.delivery_scenario
    if scenario == "normal":
        record["delivery_attempts"] = 1
        record["delivery_status"] = "Delivered (simulated)"
        add_event(record, "notification.delivery", "simulated success", "automation")
    elif scenario == "transient":
        record["delivery_attempts"] = 2
        record["delivery_status"] = "Delivered after retry"
        add_event(record, "notification.delivery_attempt", "temporary service error", "automation")
        add_event(record, "notification.delivery_retry", "recovered on attempt 2", "automation")
    else:
        record["delivery_attempts"] = 1
        record["delivery_status"] = "Manual review required"
        record["status"] = "Delivery exception – human action required"
        add_event(record, "notification.delivery_failed", "permanent failure; retries stopped", "automation")
        add_event(record, "workflow.manual_review", "routed to authorized help-desk staff", "automation")

    requests_by_id[request_id] = record
    return public_record(record)


@app.get("/api/v1/reset-requests")
def list_reset_requests(_: str = Depends(require_helpdesk)) -> list[dict]:
    return [public_record(record) for record in requests_by_id.values()]


@app.post("/api/v1/reset-requests/{request_id}/helpdesk-action")
def record_helpdesk_action(
    request_id: str,
    role: str = Depends(require_helpdesk),
) -> dict:
    record = get_request(request_id)
    if record["status"] != "Delivery exception – human action required":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A delivery exception must be routed to manual review first.",
        )
    if now() >= datetime.fromisoformat(record["expires_at"].replace("Z", "+00:00")):
        record["status"] = "Closed – expired"
        add_event(record, "reset.request_expired", "closed automatically after 15 minutes", "automation")
        raise HTTPException(status_code=status.HTTP_410_GONE, detail="Request has expired.")

    record["status"] = "Authorized action recorded – awaiting notification"
    add_event(
        record,
        "identity.authorized_action_recorded",
        "help-desk action recorded; password not handled by this prototype",
        role,
    )
    return public_record(record)


@app.post("/api/v1/automation/expiry-check")
def run_expiry_check(_: str = Depends(require_helpdesk)) -> dict:
    moment = now()
    expired_count = 0
    for record in requests_by_id.values():
        if record["status"] != "Closed – expired" and moment >= datetime.fromisoformat(
            record["expires_at"].replace("Z", "+00:00")
        ):
            record["status"] = "Closed – expired"
            add_event(record, "reset.request_expired", "closed automatically after 15 minutes", "automation")
            expired_count += 1
    return {"expired_count": expired_count, "checked_at": iso(moment)}

