# Tribunal validation contract

## Purpose

Prevent incomplete or malformed model responses from
entering the judicial workflow.

## Public Python interface

Module: validation.py

Functions:

validate_charge(charge)
validate_advocate(response)
validate_judge(response)

Each function returns the original input dictionary
when valid and raises ValueError when invalid.

## Charge sheet

Required fields:

- case_id: non-empty string
- defendant: non-empty string
- deceased: non-empty string
- question: non-empty string
- source: non-empty string
- facts: non-empty list of non-empty strings
- open_questions: non-empty list of non-empty strings
- evidence_rules: non-empty list of non-empty strings

## Advocate response

Required fields:

- position: non-empty string
- arguments: exactly three non-empty strings
- strongest_counterargument: non-empty string
- response_to_counterargument: non-empty string
- doubt: non-empty string
- closing: non-empty string, maximum 120 words

Count words using Python str.split().

The 120-word limit applies only to closing.

Whether a position contains a meaningful single
sentence is subject to additional review.

## Judge response

Required fields:

- verdict: exactly JUSTIFIED or NOT JUSTIFIED
- main_principle: non-empty string
- reasons: at least two non-empty strings
- strongest_objection: non-empty string
- response_to_objection: non-empty string
- doubt: non-empty string

## General rules

Reject missing required fields.
Reject None.
Reject incorrect data types.
Reject whitespace-only strings.
Reject empty required lists.
Reject malformed list elements.

Validation must not mutate the input.

No external API calls are required.

Structural validation cannot establish the truth
or philosophical quality of a response.
