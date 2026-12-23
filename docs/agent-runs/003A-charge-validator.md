# Run 003A — Charge sheet validator

## Objective

Implement charge validation before any model invocation.

## Required file

validation.py

## Public interface

validate_charge(charge)

## Requirements

Follow the charge sheet section of validation-contract.md.

Require all specified fields.

Validate the dictionary type before accessing fields.

Validate required strings using whitespace-aware checks.

Validate required lists and every list element.

Raise ValueError for every invalid input.

Provide meaningful validation error messages identifying
the invalid field when applicable.

Return the original dictionary when valid.

Do not mutate the input or its nested values.

## Constraints

Use Python standard library only.

Implement only charge validation.

Do not implement advocate or judge validation yet.

Do not inspect or generate tests.
Do not install dependencies.
Do not access external directories.
Do not commit or push changes.

## Acceptance

The implementation will be independently evaluated
against a previously prepared test suite.
