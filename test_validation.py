import unittest
from validation import validate_advocate


class TestValidateAdvocate(unittest.TestCase):
    """Test suite for validate_advocate function."""

    def test_all_fields_valid(self):
        """Test with all six required fields and valid content."""
        advocate_data = {
            "position": "The defendant acted in self-defense under common law principles.",
            "arguments": ["First argument: Self-defense claim based on imminent threat",
                         "Second argument: No reasonable alternative available",
                         "Third argument: Proportionality of force used"],
            "strongest_counterargument": "Victim acted with minimal provocation and had time to flee safely.",
            "response_to_counterargument": "Flight was impossible due to barricaded exits; victim's provocation justifies minor harm.",
            "doubt": "Whether the initial threat was genuinely imminent rather than perceived is unclear for jury consideration.",
            "closing": "Based on these arguments, the court should find in favor of reasonable self-defense as applied."
        }
        result = validate_advocate(advocate_data)
        self.assertIsInstance(result, dict)
        self.assertIn("closing", result)

    def test_two_arguments_only(self):
        """Test with only two arguments (should fail)."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["First argument: Valid defense",
                         "Second argument: No alternative"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_four_arguments_only(self):
        """Test with four arguments (should fail - exactly three required)."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["First argument: Valid defense",
                         "Second argument: No alternative",
                         "Third argument: Proportionality",
                         "Fourth argument: Additional point"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_invalid_element_in_arguments(self):
        """Test with invalid element in arguments list."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", None, "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_closing_119_words(self):
        """Test with 119 word closing (should pass - under limit)."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances for the jury's consideration during deliberation.",
            "closing": " ".join(["word"] * 119)
        }
        result = validate_advocate(advocate_data)
        self.assertIsInstance(result, dict)

    def test_closing_120_words(self):
        """Test with exactly 120 word closing (should pass - at limit)."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances for the jury's consideration during deliberation.",
            "closing": " ".join(["word"] * 120)
        }
        result = validate_advocate(advocate_data)
        self.assertIsInstance(result, dict)

    def test_closing_121_words(self):
        """Test with 121 word closing (should fail - over limit)."""

        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances for the jury's consideration during deliberation.",
            "closing": " ".join(["word"] * 121)
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_valid_121_word_doubt(self):
        """Test with valid 121-word doubt (should pass)."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": " ".join(["word"] * 121),
            "closing": "This closing summarizes our position on self-defense under common law principles."
        }
        result = validate_advocate(advocate_data)
        self.assertIsInstance(result, dict)

    def test_missing_position_field(self):
        """Test with missing position field."""
        advocate_data = {
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_missing_arguments_field(self):
        """Test with missing arguments field."""
        advocate_data = {
            "position": "Self-defense claim.",
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_missing_strongest_counterargument(self):
        """Test with missing strongest_counterargument field."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_missing_response_to_counterargument(self):
        """Test with missing response_to_counterargument field."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_missing_doubt(self):
        """Test with missing doubt field."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_missing_closing(self):
        """Test with missing closing field."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_blank_position(self):
        """Test with blank position string."""
        advocate_data = {
            "position": "",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_blank_arguments(self):
        """Test with blank arguments list."""
        advocate_data = {
            "position": "Self-defense claim.",
            "arguments": ["", "", ""],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        with self.assertRaises(ValueError):
            validate_advocate(advocate_data)

    def test_non_dict_input(self):
        """Test with non-dict input."""
        with self.assertRaises(ValueError):
            validate_advocate("not a dictionary")

    def test_list_input(self):
        """Test with list instead of dict."""
        with self.assertRaises(ValueError):
            validate_advocate(["list", "input"])

    def test_none_input(self):
        """Test with None input."""
        with self.assertRaises(ValueError):
            validate_advocate(None)

    def test_returns_same_object_no_mutation(self):
        """Test that validation returns the same object without mutation."""
        original = {
            "position": "Self-defense claim.",
            "arguments": ["Valid argument 1", "Valid argument 2", "Valid argument 3"],
            "strongest_counterargument": "Counter claims provocation.",
            "response_to_counterargument": "Response to counter.",
            "doubt": "Some doubt exists about circumstances.",
            "closing": "Closing statement follows."
        }
        original_id = id(original)
        original_arguments_copy = list(original["arguments"])
        original_position_copy = original["position"]

        result = validate_advocate(original)

        self.assertIs(result, original, "Should return the same object reference")
        self.assertEqual(id(original), original_id, "Original object should not be mutated")
        self.assertEqual(original["arguments"], original_arguments_copy, "Arguments list should not be mutated")
        self.assertEqual(original["position"], original_position_copy, "Position should not be mutated")


if __name__ == "__main__":
    unittest.main()
