import unittest
from campusflow.workflow import assign_ticket, update_status, reopen_ticket


class TestWorkflow(unittest.TestCase):
    def setUp(self):
        self.tickets = [{
            "id": "T001", "title": "Wi-Fi down", "category": "Network",
            "urgency": "high", "affected_users": 12, "priority": "critical",
            "status": "open", "assigned_to": None
        }]

    def test_assignment(self):
        result = assign_ticket(self.tickets, "T001", "  Ada  ")
        self.assertEqual(result["assigned_to"], "Ada")

    def test_blank_staff_does_not_modify_ticket(self):
        with self.assertRaises(ValueError):
            assign_ticket(self.tickets, "T001", "   ")
        self.assertIsNone(self.tickets[0]["assigned_to"])

    def test_unknown_id(self):
        with self.assertRaises(ValueError):
            assign_ticket(self.tickets, "T999", "Ada")

    def test_unassigned_cannot_start(self):
        with self.assertRaises(ValueError):
            update_status(self.tickets, "T001", "in_progress")
        self.assertEqual(self.tickets[0]["status"], "open")

    def test_assigned_ticket_progresses(self):
        assign_ticket(self.tickets, "T001", "Ada")
        update_status(self.tickets, "T001", "in_progress")
        update_status(self.tickets, "T001", "resolved")
        self.assertEqual(self.tickets[0]["status"], "resolved")

    def test_invalid_transition_is_rejected(self):
        assign_ticket(self.tickets, "T001", "Ada")
        with self.assertRaises(ValueError):
            update_status(self.tickets, "T001", "resolved")
        self.assertEqual(self.tickets[0]["status"], "open")

    def test_resolved_requires_explicit_reopen(self):
        assign_ticket(self.tickets, "T001", "Ada")
        update_status(self.tickets, "T001", "in_progress")
        update_status(self.tickets, "T001", "resolved")
        with self.assertRaises(ValueError):
            assign_ticket(self.tickets, "T001", "Ben")
        with self.assertRaises(ValueError):
            update_status(self.tickets, "T001", "open")
        reopen_ticket(self.tickets, "T001")
        assign_ticket(self.tickets, "T001", "Ben")
        self.assertEqual(self.tickets[0]["assigned_to"], "Ben")

    def test_cannot_reopen_open_ticket(self):
        with self.assertRaises(ValueError):
            reopen_ticket(self.tickets, "T001")
