# Run 002A — Charge sheet validation tests

Date: 23 December 2026

## Objective

Generate independent automated tests for the
charge sheet validation contract.

## Required implementation

Create only test_charge.py.

Use Python unittest and standard library modules.

Import:

from validation import validate_charge

Test the following:

1. Valid charge sheet.
2. Missing case_id.
3. Missing defendant.
4. Missing deceased.
5. Missing question.
6. Missing source.
7. Empty facts list.
8. Empty open_questions list.
9. Missing evidence_rules.
10. Whitespace-only required strings.
11. Incorrect field types.
12. None input.
13. Invalid list elements.
14. Input remains unchanged.

All invalid inputs must raise ValueError.

## Constraints

Read validation-contract.md before implementation.
Do not create validation.py.
Do not inspect production code.
Do not install dependencies.
Do not access external directories.
Do not execute tests.
Do not commit or push.

Create the actual Python test file.
