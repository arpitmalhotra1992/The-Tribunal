import unittest
from workflow import ADVOCATES, JUDGES, RunFailed, run


class Protocol(unittest.TestCase):
    def test_independent_inputs(self):
        seen = []
        charge = {"id": "TRB-JS-001"}
        arguments = {name: {"marker": name} for name in ADVOCATES}

        def fake(role, data):
            seen.append(role)
            if role in ADVOCATES:
                self.assertEqual(data, {"charge": charge})
                data["charge"].clear()
                return arguments[role]
            self.assertEqual(data, {"charge": charge, "arguments": arguments})
            data["arguments"]["jon"].clear()
            return {"verdict": "JUSTIFIED", "marker": role}

        result = run(charge, fake)
        self.assertEqual(seen, list(ADVOCATES + JUDGES))
        self.assertEqual(charge, {"id": "TRB-JS-001"})
        self.assertEqual(result["arguments"], arguments)
        self.assertEqual(set(result), {"arguments", "rulings"})
        self.assertEqual(set(result["rulings"]), set(JUDGES))
        for role in JUDGES:
            self.assertEqual(result["rulings"][role]["marker"], role)

    def test_failed_advocate_blocks_judges(self):
        seen = []
        def fake(role, data):
            seen.append(role)
            if role == "tyrion":
                raise TimeoutError()
            return {"marker": role}
        with self.assertRaisesRegex(RunFailed, "tyrion"):
            run({}, fake)
        self.assertFalse(set(seen).intersection(JUDGES))

    def test_invalid_ruling_fails_run(self):
        with self.assertRaisesRegex(RunFailed, "duty"):
            run({}, lambda role, data: {"verdict": "UNKNOWN"})
