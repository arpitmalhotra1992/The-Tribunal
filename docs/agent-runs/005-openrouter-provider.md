# Run 005 — OpenRouter model client

## Goal

Provide a reusable server-side model client for
the seven independent Tribunal roles.

## File

Create provider.py only.

## Public interface

class ProviderError(Exception)

def complete(system_prompt, payload, schema, *,
             model="openai/gpt-4.1-mini",
             timeout=60,
             max_tokens=1200):

Return a parsed Python dictionary containing
the model response.

## Dependencies

Use only the Python standard library.

Use json, os, pathlib and HTTPS request utilities.

## Credential handling

Read OPENROUTER_API_KEY from the environment
when the function is called.

If absent, read the local file:

~/.config/tribunal/openrouter.key

Never hardcode credentials.
Never print credentials.
Never include credentials in exceptions.
Never return credentials to the caller.
Do not read credentials during module import.

## Request

POST to:

https://openrouter.ai/api/v1/chat/completions

Use Bearer authentication.

Use Content-Type application/json.

Construct a fresh messages list for every call.

The first message is the supplied system prompt.

The second message contains the supplied payload
serialized as JSON.

Do not maintain shared conversation history.

Send the selected model and max_tokens.

Use temperature 0.5.

Request structured output through response_format:

{
  "type": "json_schema",
  "json_schema": {
    "name": "tribunal_response",
    "strict": true,
    "schema": supplied_schema
  }
}

Set provider.require_parameters to true.

## Response handling

Require a successful HTTP response.

Extract choices[0].message.content.

Require a non-empty string containing valid JSON.

Parse that JSON and require a non-empty dictionary.

Reject incomplete or truncated completions.

Reject explicit provider errors.

Return the parsed dictionary only.

## Failure handling

Raise ProviderError with safe messages for:

- Missing credentials.
- Authentication failure.
- Insufficient credits.
- Rate limiting.
- Network failure.
- Timeout.
- Missing response content.
- Malformed JSON.
- Invalid response structure.
- Truncated responses.

Do not include raw HTTP response bodies,
credentials or authorization headers in errors.

Never fabricate a response.

No automatic retries.

## Restrictions

Create only provider.py.

Do not modify any existing project files.

Do not access credentials while developing.

Do not make network requests.

Do not run shell commands.

Do not install packages.

Do not create tests.

Do not commit or push.

The engineer will independently verify the
generated implementation before live use.
