"""Validated tribunal hearing engine."""
from copy import deepcopy

from workflow import run, ADVOCATES, JUDGES, RunFailed
from validation import validate_charge, validate_advocate, validate_judge


def run_hearing(charge, call):
    """Run a validated tribunal hearing.

    Args:
        charge: Dictionary containing the case details with required fields:
            case_id, defendant, deceased, question, source, facts,
            open_questions, evidence_rules.
        call: Function that accepts (role, payload) and returns a response dict.

    Returns:
        Dictionary with 'arguments' (advocate responses) and 'rulings' (judge decisions).

    Raises:
        ValueError: If charge is invalid before any model calls.
        RunFailed: If advocate or judge responses fail validation.
    """
    # Validate charge before any model calls
    validate_charge(charge)

    # Wrap the caller to validate each response according to role
    def safe_call(role, payload):
        if role in ADVOCATES:
            response = call(role, deepcopy(payload))
            validated = validate_advocate(response)
            return validated
        elif role in JUDGES:
            response = call(role, deepcopy(payload))
            validated = validate_judge(response)
            return validated
        else:
            return call(role, deepcopy(payload))

    # Delegate orchestration to workflow.run with the wrapped caller
    return run(charge, safe_call)
