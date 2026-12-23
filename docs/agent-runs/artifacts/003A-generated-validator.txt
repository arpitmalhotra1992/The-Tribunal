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
