
import unittest
from datetime import date, timedelta
from algorithm import calculate_priority


class TestPriorityAlgorithm(unittest.TestCase):

    def get_deadline(self, days):
        return (
            date.today() + timedelta(days=days)
        ).isoformat()

    def test_high_priority(self):

        result = calculate_priority(
            self.get_deadline(1),
            "Hard",
            3
        )

        self.assertEqual(result["score"], 95)
        self.assertEqual(result["auto_priority"], "High")

    def test_medium_priority(self):

        result = calculate_priority(
            self.get_deadline(3),
            "Medium",
            2
        )

        self.assertEqual(result["score"], 64)
        self.assertEqual(result["auto_priority"], "Medium")

    def test_low_priority(self):

        result = calculate_priority(
            self.get_deadline(10),
            "Easy",
            1
        )

        self.assertEqual(result["score"], 15)
        self.assertEqual(result["auto_priority"], "Low")

    def test_overdue_task(self):

        result = calculate_priority(
            self.get_deadline(-2),
            "Hard",
            3
        )

        self.assertEqual(result["score"], 100)
        self.assertEqual(result["days_left"], -2)

    def test_due_today(self):

        result = calculate_priority(
            self.get_deadline(0),
            "Medium",
            1
        )

        self.assertEqual(result["score"], 80)
        self.assertEqual(result["days_left"], 0)

    def test_maximum_score(self):

        result = calculate_priority(
            self.get_deadline(0),
            "Hard",
            5
        )

        self.assertEqual(result["score"], 100)

    def test_minimum_score(self):

        result = calculate_priority(
            self.get_deadline(30),
            "Easy",
            0.5
        )

        self.assertEqual(result["score"], 12)

    def test_score_range(self):

        for days in [-5, 0, 1, 3, 7, 30]:

            for difficulty in ["Easy", "Medium", "Hard"]:

                for hours in [0.5, 1, 2, 3, 10]:

                    result = calculate_priority(
                        self.get_deadline(days),
                        difficulty,
                        hours
                    )

                    self.assertGreaterEqual(
                        result["score"], 0
                    )

                    self.assertLessEqual(
                        result["score"], 100
                    )


if __name__ == "__main__":
    unittest.main()
