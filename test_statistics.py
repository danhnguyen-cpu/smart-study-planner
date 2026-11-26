
import unittest
from statistics_utils import calculate_statistics


class TestStatistics(unittest.TestCase):

    def test_empty_tasks(self):

        result = calculate_statistics([])

        self.assertEqual(result["total_tasks"], 0)
        self.assertEqual(result["completion_rate"], 0)
        self.assertEqual(result["remaining_time"], 0)

    def test_mixed_tasks(self):

        tasks = [
            {
                "completed": 1,
                "days_left": -2,
                "estimated_time": 3
            },
            {
                "completed": 0,
                "days_left": -1,
                "estimated_time": 2
            },
            {
                "completed": 0,
                "days_left": 5,
                "estimated_time": 1
            }
        ]

        result = calculate_statistics(tasks)

        self.assertEqual(result["total_tasks"], 3)
        self.assertEqual(result["completed_tasks"], 1)
        self.assertEqual(result["pending_tasks"], 2)
        self.assertEqual(result["overdue_tasks"], 1)
        self.assertEqual(result["completion_rate"], 33.3)
        self.assertEqual(result["remaining_time"], 3)

    def test_all_completed(self):

        tasks = [
            {
                "completed": 1,
                "days_left": 0,
                "estimated_time": 2
            },
            {
                "completed": 1,
                "days_left": -3,
                "estimated_time": 4
            }
        ]

        result = calculate_statistics(tasks)

        self.assertEqual(result["completion_rate"], 100)
        self.assertEqual(result["pending_tasks"], 0)
        self.assertEqual(result["overdue_tasks"], 0)
        self.assertEqual(result["remaining_time"], 0)


if __name__ == "__main__":
    unittest.main()
