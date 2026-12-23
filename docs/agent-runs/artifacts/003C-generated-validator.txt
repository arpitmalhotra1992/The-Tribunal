def validate_charge(charge):
    if not isinstance(charge, dict):
        raise ValueError("charge must be a dictionary")

    required_fields = ["case_id", "defendant", "deceased", "question",
                       "source", "facts", "open_questions", "evidence_rules"]

    for field in required_fields:
        if field not in charge:
            raise ValueError(f"missing required field: {field}")

    for field in ["case_id", "defendant", "deceased", "question", "source"]:
        value = charge[field]
        _validate_string(value, field)

    _validate_list_of_strings(charge["facts"], "facts")
    _validate_list_of_strings(charge["open_questions"], "open_questions")
    _validate_list_of_strings(charge["evidence_rules"], "evidence_rules")

    return charge


def _validate_string(value, field):
    if value is None:
        raise ValueError(f"field '{field}' must not be None")
    if not isinstance(value, str):
        raise ValueError(f"field '{field}' must be a string")
    if not value.strip():
        raise ValueError(f"field '{field}' must not be empty or whitespace-only")


def _validate_list_of_strings(lst, field_name):
    if lst is None:
        raise ValueError(f"field '{field_name}' must not be None")
    if not isinstance(lst, list):
        raise ValueError(f"field '{field_name}' must be a list")
    if len(lst) == 0:
        raise ValueError(f"field '{field_name}' must not be empty")

    for i, item in enumerate(lst):
        if item is None:
            raise ValueError(f"field '{field_name}[{i}]' must not be None")
        if not isinstance(item, str):
            raise ValueError(f"field '{field_name}[{i}]' must be a string")
        if not item.strip():
            raise ValueError(f"field '{field_name}[{i}]' must not be empty or whitespace-only")


def validate_advocate(response):
    """Validate advocate response with six required fields.

    Required:
        - position: non-empty string
        - arguments: exactly three non-empty strings
        - strongest_counterargument: non-empty string
        - response_to_counterargument: non-empty string
        - doubt: non-empty string
        - closing: non-empty string, maximum 120 words

    Returns the original input dictionary when valid.
    Raises ValueError when invalid.
    """
    if not isinstance(response, dict):
        raise ValueError("response must be a dictionary")

    required_fields = ["position", "arguments", "strongest_counterargument",
                       "response_to_counterargument", "doubt", "closing"]

    for field in required_fields:
        if field not in response:
            raise ValueError(f"missing required field: {field}")

    # Validate position
    value = response["position"]
    _validate_string(value, "position")

    # Validate arguments (exactly three non-empty strings)
    arguments = response["arguments"]
    if not isinstance(arguments, list):
        raise ValueError("arguments must be a list")
    if len(arguments) != 3:
        raise ValueError(f"arguments must have exactly 3 elements (has {len(arguments)})")
    for i, arg in enumerate(arguments):
        _validate_string(arg, f"arguments[{i}]")

    # Validate strongest_counterargument
    value = response["strongest_counterargument"]
    _validate_string(value, "strongest_counterargument")

    # Validate response_to_counterargument
    value = response["response_to_counterargument"]
    _validate_string(value, "response_to_counterargument")

    # Validate doubt
    value = response["doubt"]
    _validate_string(value, "doubt")

    # Validate closing (max 120 words)
    closing = response["closing"]
    _validate_string(closing, "closing")
    _validate_closing_word_count(closing, "closing")

    return response


def _validate_closing_word_count(closing, field_name="closing"):
    """Validate closing has exactly up to 120 words."""
    if not isinstance(closing, str):
        raise ValueError(f"field '{field_name}' must be a string")

    word_list = closing.split()
    if len(word_list) > 120:
        raise ValueError(f"field '{field_name}' exceeds maximum of 120 words (has {len(word_list)})")


def validate_judge(response):
    """Validate judge response with six required fields.

    Required:
        - verdict: exactly "JUSTIFIED" or "NOT JUSTIFIED"
        - main_principle: non-empty string
        - reasons: at least two non-empty strings
        - strongest_objection: non-empty string
        - response_to_objection: non-empty string
        - doubt: non-empty string

    Returns the original input dictionary when valid.
    Raises ValueError when invalid.
    """
    if not isinstance(response, dict):
        raise ValueError("response must be a dictionary")

    required_fields = ["verdict", "main_principle", "reasons",
                       "strongest_objection", "response_to_objection", "doubt"]

    for field in required_fields:
        if field not in response:
            raise ValueError(f"missing required field: {field}")

    # Validate verdict (exactly "JUSTIFIED" or "NOT JUSTIFIED")
    verdict = response["verdict"]
    if not isinstance(verdict, str):
        raise ValueError("verdict must be a string")
    if verdict not in ("JUSTIFIED", "NOT JUSTIFIED"):
        raise ValueError(f"verdict must be exactly 'JUSTIFIED' or 'NOT JUSTIFIED', got '{verdict}'")

    # Validate main_principle (non-empty string)
    _validate_string(response["main_principle"], "main_principle")

    # Validate reasons (at least two non-empty strings)
    _validate_judge_reasons(response["reasons"], "reasons")

    # Validate strongest_objection (non-empty string)
    _validate_string(response["strongest_objection"], "strongest_objection")

    # Validate response_to_objection (non-empty string)
    _validate_string(response["response_to_objection"], "response_to_objection")

    # Validate doubt (non-empty string)
    _validate_string(response["doubt"], "doubt")

    return response


def _validate_judge_reasons(reasons, field_name="reasons"):
    """Validate reasons is a list of at least two non-empty strings."""
    if not isinstance(reasons, list):
        raise ValueError(f"field '{field_name}' must be a list")
    if len(reasons) < 2:
        raise ValueError(f"field '{field_name}' must have at least 2 elements (has {len(reasons)})")
    for i, reason in enumerate(reasons):
        _validate_string(reason, f"{field_name}[{i}]")
