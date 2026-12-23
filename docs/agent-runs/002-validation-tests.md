# Run 002 — Independent specification-based tests

Date: 23 December 2026

## Objective

Create automated tests from the validation contract
before implementing production validators.

## Instructions

Read validation-contract.md and SPEC.md.

Create exactly one Python file named test_validation.py.

Use Python's standard unittest framework.

Import the following functions from validation:

- validate_charge
- validate_advocate
- validate_judge

Create independent valid sample dictionaries.

Test all required fields, invalid data types, empty
strings, whitespace-only strings, empty lists and
incorrect list elements.

Include explicit boundary tests for:

- Exactly three advocate arguments.
- Two and four advocate arguments.
- Closing statements of 119, 120 and 121 words.
- A doubt longer than 120 words.
- Both permitted judicial verdicts.
- An unknown judicial verdict.
- One, two and three judicial reasons.
- Input dictionaries remaining unchanged.

Use at least 20 meaningful test methods.

## Constraints

Do not read implementation code.
Do not create validation.py.
Do not create production code.
Do not install dependencies.
Do not contact external services.
Do not modify the specifications.
Do not commit or push.
Do not attempt to fix missing implementation.

Return a summary of the tests created and identify
any ambiguities in the specification.
