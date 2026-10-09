import unittest

from campusflow.tickets import calculate_priority, validate_ticket_data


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


class TestValidateTicketData(unittest.TestCase):

    def test_valid_ticket_data(self):
        result = validate_ticket_data(
            "Internet is down", "NETWORK", "HIGH", 12
        )

        self.assertEqual(result["title"], "Internet is down")
        self.assertEqual(result["category"], "Network")
        self.assertEqual(result["urgency"], "high")
        self.assertEqual(result["affected_users"], 12)

    def test_blank_title_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ticket_data("   ", "Network", "high", 5)

    def test_invalid_category_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ticket_data("Broken laptop", "Furniture", "high", 2)

    def test_invalid_urgency_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ticket_data("Broken laptop", "Hardware", "urgent", 2)

    def test_zero_affected_users_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ticket_data("Broken laptop", "Hardware", "low", 0)

    def test_non_integer_affected_users_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_ticket_data("Broken laptop", "Hardware", "low", 2.5)


if __name__ == "__main__":
    unittest.main()