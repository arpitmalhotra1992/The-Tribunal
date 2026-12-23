# Run 003C — Judge response validator

## Objective

Prevent incomplete or malformed judicial rulings
from entering the completed Tribunal results.

## Implementation

Read validation.py and docs/validation-contract.md.

Add validate_judge(response) to validation.py.

Reuse existing validation helpers where appropriate.

Required fields:

- verdict
- main_principle
- reasons
- strongest_objection
- response_to_objection
- doubt

Only JUSTIFIED and NOT JUSTIFIED are valid verdicts.

Require at least two non-empty string reasons.

All remaining textual fields must be non-empty strings.

Reject incorrect types, missing fields, null values,
empty values and whitespace-only values.

Raise ValueError for every invalid input,
including lists or dictionaries as verdict values.

Return the original dictionary unchanged when valid.

Do not impose a word limit on judicial rulings.

## Restrictions

Change only validation.py.
Preserve charge and advocate validation behavior.
Do not duplicate existing helper functions.
Do not create tests.
Do not execute shell commands.
Do not access other directories.
Do not install dependencies.
Do not use external APIs.
Do not commit or push.

## Verification

The engineer will run separately prepared tests
and review the implementation before acceptance.
