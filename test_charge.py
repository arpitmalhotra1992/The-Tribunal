"""Test charge sheet validation per validation-contract.md."""
import unittest
from copy import deepcopy
from validation import validate_charge


class ChargeValidationTestCase(unittest.TestCase):

    VALID_FIXTURE = {
        'case_id': 'CASE-2026-001',
        'defendant': 'John Doe',
        'deceased': 'Jane Smith',
        'question': 'Was the death accidental?',
        'source': 'Police Report',
        'facts': ['Evidence A', 'Evidence B', 'Evidence C'],
        'open_questions': ['Point 1', 'Point 2'],
        'evidence_rules': ['Rule 1', 'Rule 2']
    }

    def test_01_valid_charge_sheet(self):
        """Test case 1: Valid charge sheet."""
        result = validate_charge(self.VALID_FIXTURE)
        self.assertEqual(result, self.VALID_FIXTURE)

    def test_02_missing_case_id(self):
        """Test case 2: Missing case_id."""
        invalid = {k: v for k, v in self.VALID_FIXTURE.items() if k != 'case_id'}
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_03_missing_defendant(self):
        """Test case 3: Missing defendant."""
        invalid = dict(self.VALID_FIXTURE)
        del invalid['defendant']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_04_missing_deceased(self):
        """Test case 4: Missing deceased."""
        invalid = dict(self.VALID_FIXTURE)
        del invalid['deceased']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_05_missing_question(self):
        """Test case 5: Missing question."""
        invalid = dict(self.VALID_FIXTURE)
        del invalid['question']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_06_missing_source(self):
        """Test case 6: Missing source."""
        invalid = dict(self.VALID_FIXTURE)
        del invalid['source']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_07_empty_facts_list(self):
        """Test case 7: Empty facts list."""
        invalid = self.VALID_FIXTURE.copy()
        invalid['facts'] = []
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_08_empty_open_questions_list(self):
        """Test case 8: Empty open_questions list."""
        invalid = self.VALID_FIXTURE.copy()
        invalid['open_questions'] = []
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_09_missing_evidence_rules(self):
        """Test case 9: Missing evidence_rules."""
        invalid = dict(self.VALID_FIXTURE)
        del invalid['evidence_rules']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_10_whitespace_only_strings(self):
        """Test case 10: Whitespace-only required strings."""
        invalid = self.VALID_FIXTURE.copy()
        invalid['case_id'] = '   '
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_11_incorrect_field_types(self):
        """Test case 11: Incorrect field types."""
        invalid = self.VALID_FIXTURE.copy()
        invalid['facts'] = ['fact', 123, None]
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_12_none_input(self):
        """Test case 12: None input."""
        with self.assertRaises(ValueError):
            validate_charge(None)

    def test_13_invalid_list_elements(self):
        """Test case 13: Invalid list elements (empty strings)."""
        invalid = self.VALID_FIXTURE.copy()
        invalid['facts'] = ['valid', '', 'another']
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_14_input_unchanged(self):
        """Test case 14: Input remains unchanged (immutability)."""
        original = deepcopy(self.VALID_FIXTURE)
        snapshot = deepcopy(original)
        result = validate_charge(original)
        self.assertEqual(original, snapshot)
        self.assertIs(original, result)



    def test_15_invalid_defendant_type(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        invalid["defendant"] = 123
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_16_invalid_facts_type(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        invalid["facts"] = "A single string"
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_17_missing_facts(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        del invalid["facts"]
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_18_missing_open_questions(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        del invalid["open_questions"]
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_19_empty_evidence_rules(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        invalid["evidence_rules"] = []
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_20_whitespace_list_element(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        invalid["open_questions"] = ["   "]
        with self.assertRaises(ValueError):
            validate_charge(invalid)

    def test_21_invalid_dictionary_input(self):
        with self.assertRaises(ValueError):
            validate_charge(["invalid"])

    def test_22_invalid_evidence_rule_type(self):
        invalid = deepcopy(self.VALID_FIXTURE)
        invalid["evidence_rules"] = [True]
        with self.assertRaises(ValueError):
            validate_charge(invalid)


if __name__ == '__main__':
    unittest.main()
