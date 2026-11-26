
import unittest
from validation import validate_task


class TestValidation(unittest.TestCase):

    def check_task(self, **changes):

        task = {
            "title": "Python Homework",
            "subject": "Computer Science",
            "deadline": "2030-12-01",
            "difficulty": "Medium",
            "estimated_time": 2,
            "priority": "Medium"
        }

        task.update(changes)

        return validate_task(**task)

    def test_valid_task(self):
        self.assertIsNone(self.check_task())

    def test_empty_title(self):
        self.assertIsNotNone(
            self.check_task(title="")
        )

    def test_empty_subject(self):
        self.assertIsNotNone(
            self.check_task(subject="")
        )

    def test_invalid_deadline(self):
        self.assertIsNotNone(
            self.check_task(deadline="invalid")
        )

    def test_negative_time(self):
        self.assertIsNotNone(
            self.check_task(estimated_time=-1)
        )

    def test_invalid_time(self):
        self.assertIsNotNone(
            self.check_task(estimated_time="abc")
        )

    def test_invalid_difficulty(self):
        self.assertIsNotNone(
            self.check_task(difficulty="Unknown")
        )

    def test_invalid_priority(self):
        self.assertIsNotNone(
            self.check_task(priority="Unknown")
        )


if __name__ == "__main__":
    unittest.main()
