# Week 13 - Password Reset Request Workflow

## Purpose

This week introduces the student Flutter Web workflow for requesting a password reset. It demonstrates the request steps and their outcomes using fictional data. It does not perform a real reset, contact an account provider, send a message, create a reset token, or accept a password.

## User workflow

1. Select the simulated Account Holder role.
2. Enter a fictional email address such as `student@example.test`.
3. Choose a notification outcome: normal delivery, temporary failure followed by recovery, or permanent failure routed for Help-Desk review.
4. Submit the request. The app validates the email format and applies a 60-second duplicate-request cooldown.
5. Observe the request outcome and the structured audit events. Requests are assigned a short demo ID and a 15-minute expiry time.

## Behaviors demonstrated

| Area | Demonstration behavior |
|---|---|
| Input validation | A blank or malformed email is rejected before request creation. |
| Duplicate control | A repeated address inside 60 seconds is rate-limited. |
| Delivery handling | Normal delivery is simulated; a transient error retries once; a permanent error stops retry and requests manual review. |
| Expiry | The Help-Desk demo can run an expiry check; requests older than 15 minutes are marked closed. |
| Manual review | Help-Desk may record an authorized workflow action after a permanent delivery failure. This records workflow state only and does not change a password. |
| Audit | Events expose timestamp, event name, request ID, and result as JSON. No password or reset token is stored. |

## Data and limitations

Requests and audit events are held in browser memory and are cleared when the page reloads. The Week 13 behavior is a classroom prototype, not a security boundary or production service. The later Week 14 role buttons are also simulated; they add a demonstration gate without replacing or removing the Week 13 request workflow.

## Screenshot evidence

- **Week 13 form:** show the pink workflow, Account Holder role, fictional email field, and delivery scenario selector.
- **Validation:** submit an empty or malformed address and show the inline validation message with no request created.
- **Successful simulation:** use `student@example.test` and show the simulated outcome, request ID/status, and audit event list.
- **Failure path:** select permanent delivery failure, then show the Help-Desk queue and manual-review state.

Screenshots should contain only fictional demo data. Do not enter a real email address, password, or account information.

The saved browser capture is cataloged in [`screenshot-evidence.md`](screenshot-evidence.md); it shows the signed-out starting state rather than a submitted account-holder request.
