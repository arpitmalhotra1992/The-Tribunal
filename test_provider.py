import io
import json
import os
import unittest

from unittest.mock import patch
from urllib.error import HTTPError, URLError

import provider as p


def answer(text='{"ok":true}', finish="stop"):
    return {
        "choices": [{
            "finish_reason": finish,
            "message": {"content": text}
        }]
    }


class Provider(unittest.TestCase):

    def setUp(self):
        self.enterContext(
            patch.dict(os.environ, OPENROUTER_API_KEY="dummy")
        )

        self.http = self.enterContext(
            patch.object(p, "urlopen")
        )

    def send(self, data):

        self.http.return_value = io.BytesIO(
            json.dumps(data).encode()
        )

        return p.complete(
            "role",
            {"case": 1},
            {"type": "object"}
        )

    def test_request(self):

        self.assertEqual(
            self.send(answer()),
            {"ok": True}
        )

        body = json.loads(
            self.http.call_args.args[0].data
        )

        self.assertEqual(
            body["provider"],
            {"require_parameters": True}
        )

        self.assertTrue(
            body["response_format"]["json_schema"]["strict"]
        )

        self.assertEqual(len(body["messages"]), 2)

    def test_invalid(self):

        for data in [
            [],
            {"choices": [None]},
            answer("[]"),
            answer("{}"),
            answer("null"),
            answer("bad"),
            answer(finish="length"),
            dict(answer(), error={"message": "private"})
        ]:

            with self.subTest(data=data):
                with self.assertRaises(p.ProviderError):
                    self.send(data)

    def test_failures(self):

        for error in [
            TimeoutError(),
            URLError("private"),
            ConnectionResetError(),
            HTTPError(
                "url", 402, "private", {}, io.BytesIO()
            )
        ]:

            self.http.reset_mock()
            self.http.side_effect = error

            with self.subTest(error=type(error)):

                with self.assertRaises(p.ProviderError) as ctx:
                    self.send({})

                self.assertEqual(self.http.call_count, 1)
                self.assertNotIn("private", str(ctx.exception))

    def test_key(self):

        for key in ["   ", "bad\nkey", ""]:

            with self.subTest(key=key):

                with patch.dict(
                    os.environ,
                    OPENROUTER_API_KEY=key
                ):

                    with self.assertRaises(p.ProviderError):
                        self.send(answer())

        self.http.assert_not_called()

    def test_file(self):

        del os.environ["OPENROUTER_API_KEY"]

        with patch.object(
            p.Path, "home", return_value=p.Path("/fake")
        ), patch.object(
            p.Path, "read_text", side_effect=PermissionError()
        ), self.assertRaises(p.ProviderError):

            self.send(answer())

        self.http.assert_not_called()


if __name__ == "__main__":
    unittest.main()
