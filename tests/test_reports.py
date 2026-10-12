import unittest
from campusflow.reports import get_work_queue, generate_report


def ticket(identifier, priority, status="open"):
    return {"id": identifier, "priority": priority, "status": status}


class TestReports(unittest.TestCase):
    def test_queue_priority_then_numeric_id(self):
        tickets = [
            ticket("T010", "high"),
            ticket("T002", "critical"),
            ticket("T003", "high"),
            ticket("T001", "critical"),
            ticket("T004", "low"),
            ticket("T005", "medium"),
        ]
        result = get_work_queue(tickets)
        self.assertEqual(
            [item["id"] for item in result],
            ["T001", "T002", "T003", "T010", "T005", "T004"]
        )

    def test_queue_excludes_in_progress_and_resolved(self):
        tickets = [
            ticket("T001", "critical", "resolved"),
            ticket("T002", "high", "in_progress"),
            ticket("T003", "medium"),
        ]
        self.assertEqual([item["id"] for item in get_work_queue(tickets)], ["T003"])

    def test_queue_does_not_mutate_source_order(self):
        tickets = [ticket("T002", "low"), ticket("T001", "critical")]
        get_work_queue(tickets)
        self.assertEqual([item["id"] for item in tickets], ["T002", "T001"])

    def test_empty_report(self):
        report = generate_report([])
        self.assertEqual(report["total"], 0)
        self.assertEqual(report["by_status"]["open"], 0)
        self.assertEqual(report["by_priority"]["critical"], 0)

    def test_report_counts(self):
        tickets = [
            ticket("T001", "critical"),
            ticket("T002", "high", "in_progress"),
            ticket("T003", "high", "resolved"),
        ]
        report = generate_report(tickets)
        self.assertEqual(report["total"], 3)
        self.assertEqual(report["by_status"], {
            "open": 1, "in_progress": 1, "resolved": 1
        })
        self.assertEqual(report["by_priority"], {
            "critical": 1, "high": 2, "medium": 0, "low": 0
        })
