import unittest

from main import Student, validate_with_retries


class TestReliableJSON(unittest.TestCase):
    def test_valid_data_is_accepted(self):
        data, attempts, errors = validate_with_retries({
            "name": "Asha Sharma",
            "age": 21,
            "course": "BSc IT",
            "email": "asha@example.com",
        })
        self.assertIsNotNone(data)
        self.assertEqual(data["age"], 21)

    def test_age_string_is_repaired(self):
        data, attempts, errors = validate_with_retries({
            "name": "Asha Sharma",
            "age": "21",
            "course": "BSc IT",
            "email": "asha@example.com",
        })
        self.assertIsNotNone(data)
        self.assertEqual(data["age"], 21)

    def test_invalid_age_is_rejected(self):
        data, attempts, errors = validate_with_retries({
            "name": "Asha Sharma",
            "age": 12,
            "course": "BSc IT",
            "email": "asha@example.com",
        })
        self.assertIsNone(data)
        self.assertTrue(errors)

    def test_missing_field_is_rejected(self):
        data, attempts, errors = validate_with_retries({
            "name": "Asha Sharma",
            "age": 21,
            "course": "BSc IT",
        })
        self.assertIsNone(data)

    def test_extra_field_is_rejected(self):
        data, attempts, errors = validate_with_retries({
            "name": "Asha Sharma",
            "age": 21,
            "course": "BSc IT",
            "email": "asha@example.com",
            "hobby": "music",
        })
        self.assertIsNone(data)


if __name__ == "__main__":
    unittest.main()
