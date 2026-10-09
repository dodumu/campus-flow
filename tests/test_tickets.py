import validate_ticket_data
import unittest
from campusflow.tickets import calculate_priority


class TestCalculatePriority(unittest.TestCase):

    def test_critical_priority(self):
        self.assertEqual(calculate_priority("high", 12), "critical")

    def test_high_urgency(self):
        self.assertEqual(calculate_priority("high", 2), "high")

    def test_ten_affected_users(self):
        self.assertEqual(calculate_priority("low", 10), "high")

    def test_medium_urgency(self):
        self.assertEqual(calculate_priority("medium", 1), "medium")

    def test_three_affected_users(self):
        self.assertEqual(calculate_priority("low", 3), "medium")

    def test_low_priority(self):
        self.assertEqual(calculate_priority("low", 2), "low")


if __name__ == "__main__":
    unittest.main()

