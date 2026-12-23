# Run 005B — Correct OpenRouter provider

The original implementation failed independent
offline verification.

Modify provider.py only.

Preserve the complete() interface and ProviderError.

Required corrections:

1. Use the correct provider configuration:
   "provider": {"require_parameters": True}

2. Remove the placeholder HTTP-Referer.

3. Handle HTTP errors explicitly:
   401 and 403 authentication failure.
   402 insufficient credits or spending limit.
   429 rate limiting.
   500 and above provider unavailable.

4. Never include credentials, raw response bodies
   or raw exception details in error messages.

5. Convert TimeoutError and URLError into safe
   ProviderError exceptions.

6. Reject missing, empty or whitespace-only keys.
   Handle unreadable credential files safely.

7. Require the outer response to be a dictionary.

8. Reject explicit provider errors.

9. Require choices to be a non-empty list.

10. Require the first choice to be a dictionary.

11. Require finish_reason to equal stop.
    Reject truncated and incomplete responses.

12. Require message to be a dictionary.

13. Require content to be a non-empty string.

14. Parse content as JSON.

15. Require the parsed result to be a non-empty
    dictionary. Reject arrays, null, empty objects
    and scalar values.

16. Handle malformed JSON and Unicode decoding
    errors through ProviderError.

17. Preserve fresh messages and strict JSON schemas.

18. Keep the module-level urlopen import for mocking.

19. Do not retry automatically.

Use Python standard library only.

Do not read actual credentials.
Do not make network requests.
Do not execute shell commands.
Do not modify other files.
Do not install dependencies.
Do not commit or push.

Create the corrected implementation and stop.
