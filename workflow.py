"""Offline orchestration boundary. The caller supplies role prompts and validation."""
from copy import deepcopy

ADVOCATES = ("jon", "tyrion", "daenerys", "grey_worm")
JUDGES = ("duty", "harm", "power")


class RunFailed(Exception):
    pass


def run(charge, call):
    def invoke(role, payload):
        try:
            response = call(role, deepcopy(payload))
            if not isinstance(response, dict) or not response:
                raise ValueError("Empty or malformed response")
            if role in JUDGES and response.get("verdict") not in (
                "JUSTIFIED", "NOT JUSTIFIED"
            ):
                raise ValueError("Invalid verdict")
            return deepcopy(response)
        except Exception as error:
            raise RunFailed(role) from error

    arguments = {role: invoke(role, {"charge": charge}) for role in ADVOCATES}
    record = {"charge": charge, "arguments": arguments}
    rulings = {role: invoke(role, record) for role in JUDGES}
    return {"arguments": arguments, "rulings": rulings}
