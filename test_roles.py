import unittest
import roles as r

NAMES = [
    "Jon Snow",
    "Tyrion Lannister",
    "Daenerys Targaryen",
    "Grey Worm",
    "Judge A",
    "Judge B",
    "Judge C"
]

IDS = [
    "jon",
    "tyrion",
    "daenerys",
    "grey_worm",
    "duty",
    "harm",
    "power"
]


class Roles(unittest.TestCase):

    def test_identity(self):

        self.assertEqual(set(r.PROFILES), set(IDS))

        for key, name in zip(IDS, NAMES):

            self.assertTrue(
                r.get_system_prompt(key).startswith(name + " —")
            )

    def test_evidence(self):

        for key in IDS:

            text = r.get_system_prompt(key)

            self.assertIn(r.SHARED_INSTRUCTIONS, text)

            self.assertIn(
                'Episode 6 "The Iron Throne"',
                text
            )

            self.assertNotIn("{", text)

    def test_contracts(self):

        for key in IDS:

            text = r.get_system_prompt(key)

            self.assertEqual(
                r.ADVOCATE_INSTRUCTIONS in text,
                key in IDS[:4]
            )

            self.assertEqual(
                r.JUDICIAL_INSTRUCTIONS in text,
                key in IDS[4:]
            )

            self.assertIn("six fields", text)

    def test_separation(self):

        for key, name in zip(IDS, NAMES):

            for other in NAMES:

                self.assertEqual(
                    other + " —" in r.get_system_prompt(key),
                    other == name
                )

    def test_unknown(self):

        for key in ["", "herald", None, []]:

            with self.assertRaises(ValueError):
                r.get_system_prompt(key)


if __name__ == "__main__":
    unittest.main()
