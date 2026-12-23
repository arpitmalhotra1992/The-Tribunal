# Run 003C — Judge validation

## Objective

Reject incomplete or malformed judicial rulings
before they enter the completed hearing.

## Coding agent

OpenCode using local Ollama tribunal-qwen:32k.

## Development approach

The implementation was generated in a separate
temporary Git clone with test files removed
from the working tree.

The original development working tree remained clean
during generation.

The candidate was reviewed against the validation
contract before integration.

## Implemented behaviour

- Accept exactly JUSTIFIED and NOT JUSTIFIED.
- Require at least two factual reasons.
- Require all six ruling fields.
- Reject malformed values and empty strings.
- Preserve the original input dictionary.
- Raise ValueError for invalid responses.

## Verification

All 71 offline tests passed in a temporary
verification workspace before integration.

Three deliberately injected faults were detected.

1. Accepting a single reason.
2. Rejecting two valid reasons.
3. Accepting an unknown verdict.

The implementation was integrated after verification.

## Remaining limitations

Structural validation cannot establish factual
accuracy or philosophical quality.

Integration with the complete seven-agent
workflow remains pending.
