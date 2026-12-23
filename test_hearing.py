"""Offline hearing checks using synthetic responses."""
import unittest
from copy import deepcopy
from hearing import run_hearing
from workflow import RunFailed

A = ("jon", "tyrion", "daenerys", "grey_worm")
J = ("duty", "harm", "power")


def reply(role):
    if role in A:
        return dict(
            position=role,
            arguments=["a", "b", "c"],
            strongest_counterargument="risk",
            response_to_counterargument="reply",
            doubt="uncertainty",
            closing="end"
        )

    return dict(
        verdict="JUSTIFIED",
        main_principle=role,
        reasons=["a", "b"],
        strongest_objection="risk",
        response_to_objection="reply",
        doubt="uncertainty"
    )


class Hearing(unittest.TestCase):

    def setUp(self):
        self.charge = dict(
            case_id="TRB-JS-001",
            defendant="Jon Snow",
            deceased="Daenerys",
            question="Justified?",
            source="HBO",
            facts=["fact"],
            open_questions=["why?"],
            evidence_rules=["rule"]
        )

    def test_bad_charge_blocks_every_call(self):

        seen = []

        with self.assertRaises(ValueError):
            run_hearing({}, lambda r, p: seen.append(r))

        self.assertEqual(seen, [])

    def test_seven_isolated_calls_and_no_aggregate(self):

        before = deepcopy(self.charge)
        seen = []
        args = {r: reply(r) for r in A}

        def call(role, payload):

            seen.append(role)

            expected = {"charge": before}

            if role in J:
                expected["arguments"] = args

            self.assertEqual(payload, expected)

            payload["charge"]["facts"].clear()

            if role in J:
                payload["arguments"]["jon"].clear()

            return reply(role)

        result = run_hearing(self.charge, call)

        self.assertEqual(seen, list(A + J))
        self.assertEqual(self.charge, before)

        self.assertEqual(
            result,
            {
                "arguments": args,
                "rulings": {r: reply(r) for r in J}
            }
        )

    def test_malformed_output_stops_at_each_role(self):

        for target in A + J:

            with self.subTest(role=target):

                seen = []

                def call(role, payload):

                    seen.append(role)
                    data = reply(role)

                    if role == target:
                        del data["doubt"]

                    return data

                with self.assertRaises(RunFailed) as error:
                    run_hearing(self.charge, call)

                self.assertEqual(str(error.exception), target)

                self.assertEqual(
                    seen,
                    list((A + J)[:len(seen)])
                )

                self.assertEqual(seen[-1], target)

    def test_timeout_and_clean_retry(self):

        seen = []

        def call(role, payload):

            seen.append(role)

            if role == "grey_worm":
                raise TimeoutError()

            return reply(role)

        with self.assertRaisesRegex(RunFailed, "grey_worm"):
            run_hearing(self.charge, call)

        self.assertEqual(seen, list(A))

        seen.clear()

        run_hearing(
            self.charge,
            lambda r, p: seen.append(r) or reply(r)
        )

        self.assertEqual(seen, list(A + J))


if __name__ == "__main__":
    unittest.main()
