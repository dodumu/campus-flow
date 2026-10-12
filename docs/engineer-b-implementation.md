# Engineer B — Implementation Notes

## Scope
Engineer B's modules implement ticket assignment, lifecycle rules, priority-ordered open work queue, and ticket summary reports.

## Implementation
`campusflow/workflow.py` provides `assign_ticket`, `update_status`, and `reopen_ticket`. Invalid input and transitions raise `ValueError` before a ticket is changed. `campusflow/reports.py` provides `get_work_queue` and `generate_report`.

## Queue definition
Only tickets with `status == "open"` are shown. Tickets are ordered critical, high, medium, low; priority ties use the numeric portion of ticket ID in ascending order.

## Testing
`tests/test_workflow.py` and `tests/test_reports.py` cover successful operations, rejected changes, queue order, source-order preservation, and empty reports.

## Integration still required
Engineer A's implementation was not accessible when these files were generated. Confirm contracts with Engineer A, integrate functions into the shared CLI, and verify persistence. The supplied files alone do not constitute a complete CampusFlow submission.

## Evidence to add
- Feature branch and commit link:
- Engineer B pull request link:
- Engineer A review comments and final approval:
- Actual integrated test output:
