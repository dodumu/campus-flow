# CampusFlow — Proposed Design Decisions

Status: Draft for agreement with Engineer A. Do not present as a jointly approved decision until both engineers confirm.

## Shared data model
Tickets are mutable Python dictionaries stored in a list. Each ticket contains id, title, category, urgency, affected_users, priority, status, and assigned_to.

## Proposed function contracts
- `assign_ticket(tickets, ticket_id, staff_name)` changes the matching dictionary and returns it.
- `update_status(tickets, ticket_id, new_status)` allows `open -> in_progress -> resolved`, and returns the updated dictionary.
- `reopen_ticket(tickets, ticket_id)` explicitly changes `resolved -> open`.
- `get_work_queue(tickets)` returns a new sorted list of open tickets without changing the original list.
- `generate_report(tickets)` returns total, by_status, and by_priority counts.

Invalid actions raise `ValueError`. CLI input/output stays outside business-logic modules.

## Lifecycle rules
Unassigned tickets cannot enter `in_progress`. Resolved tickets cannot be reassigned or transitioned except by explicit reopen.

## Ownership
Engineer A: ticket creation, validation, priority engine, corresponding tests.
Engineer B: assignment, lifecycle, queue, reports, corresponding tests.
Shared: CLI integration, JSON persistence, documentation, code review.

## Integration decisions to confirm
- Whether ticket IDs use uppercase `T` and numeric suffixes.
- Whether `status` values are stored lowercase and `in_progress` with underscore.
- Which module owns persistence and when it saves.
- Whether a status change is saved immediately by CLI.
- Which engineer edits `main.py` and how both PRs integrate.

## Design rationale
Separating business logic from interactive CLI makes the functions independently testable. Returning updated ticket dictionaries provides useful feedback while preserving a shared in-memory collection.
