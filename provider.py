"""OpenRouter model client using only Python standard library."""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


class ProviderError(Exception):
    """Exception raised for provider-related errors."""
    pass


def _get_api_key():
    key = os.getenv("OPENROUTER_API_KEY")
    if key is None:
        try:
            key = (Path.home() / ".config/tribunal/openrouter.key").read_text(encoding="utf-8")
        except (OSError, UnicodeError, RuntimeError):
            raise ProviderError("API credentials unavailable.") from None
    key = key.strip()
    if not key or not key.isascii() or any(not 33 <= ord(c) <= 126 for c in key):
        raise ProviderError("Invalid API credentials.")
    return key


def _build_messages(system_prompt, payload):
    """Construct fresh messages list for the request."""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": json.dumps(payload)}
    ]
    return messages


def complete(
    system_prompt,
    payload,
    schema,
    *,
    model="openai/gpt-4.1-mini",
    timeout=60,
    max_tokens=1200
):
    """Request a completion from OpenRouter.

    Args:
        system_prompt: System instruction for the model.
        payload: User payload to process (serialized as JSON).
        schema: JSON schema for structured output response.
        model: Model identifier (default: openai/gpt-4.1-mini).
        timeout: Request timeout in seconds (default: 60).
        max_tokens: Max tokens to generate (default: 1200).

    Returns:
        dict: Parsed response dictionary from the model.

    Raises:
        ProviderError: For any authentication, network, or parsing issues.
    """
    api_key = _get_api_key()

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "X-Title": "Tribunal Provider",
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    messages = _build_messages(system_prompt, payload)

    body = json.dumps({
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": 0.5,
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "tribunal_response",
                "strict": True,
                "schema": schema
            }
        },
        "provider": {"require_parameters": True}
    }).encode("utf-8")

    req = Request(url, data=body, headers=headers, method="POST")

    try:
        with urlopen(req, timeout=timeout) as response:
            response_body = response.read()
            try:
                response_data = json.loads(response_body.decode("utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                raise ProviderError("Invalid JSON response.")

    except HTTPError as e:
        status = e.code
        if status == 401 or status == 403:
            raise ProviderError("Authentication failed.")
        elif status == 402:
            raise ProviderError("Insufficient credits or spending limit.")
        elif status == 429:
            raise ProviderError("Rate limit exceeded.")
        elif status >= 500:
            raise ProviderError("Service unavailable.")
        else:
            raise ProviderError(f"HTTP {status}.")

    except TimeoutError:
        raise ProviderError("Request timed out.")
    except OSError:
        raise ProviderError("Network failure.")

    if not isinstance(response_data, dict):
        raise ProviderError("Response must be a dictionary.")

    if "error" in response_data:
        raise ProviderError("Provider reported an error.")

    choices = response_data.get("choices")
    if not isinstance(choices, list) or len(choices) == 0:
        raise ProviderError("Missing or empty choices list.")

    first_choice = choices[0]
    if not isinstance(first_choice, dict):
        raise ProviderError("First choice must be a dictionary.")

    if "error" in first_choice:
        raise ProviderError("Provider reported a choice error.")

    finish_reason = first_choice.get("finish_reason")
    if finish_reason is None or finish_reason != "stop":
        raise ProviderError("Invalid finish_reason. Expected 'stop'.")

    message = first_choice.get("message")
    if not isinstance(message, dict):
        raise ProviderError("Message must be a dictionary.")

    content = message.get("content")
    if not isinstance(content, str) or not content.strip():
        raise ProviderError("Content must be a non-empty string.")


    try:
        parsed_content = json.loads(content)
    except json.JSONDecodeError:
        raise ProviderError("Malformed JSON in response.")

    if not isinstance(parsed_content, dict):
        raise ProviderError("Result must be a non-empty dictionary.")

    if len(parsed_content) == 0:
        raise ProviderError("Result cannot be an empty object.")

    return parsed_content
