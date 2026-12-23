import unittest
from copy import deepcopy

from validation import validate_judge


class JudgeValidationTests(unittest.TestCase):

    def setUp(self):
        self.valid = {
            "verdict": "JUSTIFIED",
            "main_principle": "Prevention of further harm.",
            "reasons": [
                "The destruction of King's Landing.",
                "The declared intention to continue conquest."
            ],
            "strongest_objection": "Jon lacked formal authority.",
            "response_to_objection": "The urgency may have limited alternatives.",
            "doubt": "Whether another intervention was feasible."
        }

    def reject(self, field, value):
        data = deepcopy(self.valid)
        data[field] = value
        before = deepcopy(data)
        with self.assertRaises(ValueError):
            validate_judge(data)
        self.assertEqual(data, before)

    def test_justified(self):
        self.assertIs(validate_judge(self.valid), self.valid)

    def test_not_justified(self):
        self.valid["verdict"] = "NOT JUSTIFIED"
        self.assertIs(validate_judge(self.valid), self.valid)

    def test_unknown_verdict(self):
        self.reject("verdict", "UNDECIDED")

    def test_lowercase_verdict(self):
        self.reject("verdict", "justified")

    def test_extra_verdict_whitespace(self):
        self.reject("verdict", " JUSTIFIED ")

    def test_empty_verdict(self):
        self.reject("verdict", "")

    def test_boolean_verdict(self):
        self.reject("verdict", True)

    def test_unhashable_verdict(self):
        self.reject("verdict", ["JUSTIFIED"])

    def test_missing_fields(self):
        for field in self.valid:
            with self.subTest(field=field):
                data = deepcopy(self.valid)
                del data[field]
                with self.assertRaises(ValueError):
                    validate_judge(data)

    def test_none_fields(self):
        for field in self.valid:
            with self.subTest(field=field):
                self.reject(field, None)

    def test_whitespace_fields(self):
        for field in self.valid:
            if field != "reasons":
                with self.subTest(field=field):
                    self.reject(field, " \t\n ")

    def test_wrong_string_types(self):
        for field in self.valid:
            if field != "reasons":
                with self.subTest(field=field):
                    self.reject(field, 123)

    def test_no_reasons(self):
        self.reject("reasons", [])

    def test_one_reason(self):
        self.reject("reasons", ["Only one reason"])

    def test_three_reasons(self):
        self.valid["reasons"].append("A third factual reason.")
        self.assertIs(validate_judge(self.valid), self.valid)

    def test_reasons_as_string(self):
        self.reject("reasons", "Two reasons")

    def test_reasons_as_tuple(self):
        self.reject("reasons", ("First", "Second"))

    def test_empty_reason(self):
        self.reject("reasons", ["Valid", ""])

    def test_whitespace_reason(self):
        self.reject("reasons", ["Valid", "   "])

    def test_numeric_reason(self):
        self.reject("reasons", ["Valid", 42])

    def test_none_reason(self):
        self.reject("reasons", ["Valid", None])

    def test_nested_reason(self):
        self.reject("reasons", ["Valid", ["Nested"]])

    def test_invalid_inputs(self):
        for value in [None, [], "text", 1, True, ()]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_judge(value)

    def test_empty_dictionary(self):
        with self.assertRaises(ValueError):
            validate_judge({})

    def test_input_unchanged(self):
        before = deepcopy(self.valid)
        result = validate_judge(self.valid)
        self.assertIs(result, self.valid)
        self.assertEqual(self.valid, before)

    def test_long_doubt_allowed(self):
        self.valid["doubt"] = " ".join(["word"] * 150)
        self.assertIs(validate_judge(self.valid), self.valid)


if __name__ == "__main__":
    unittest.main()
