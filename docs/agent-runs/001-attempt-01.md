# Run 001 — Attempt 01

Date: 23 December 2026
Agent: OpenCode Plan
Model: ollama/qwen3.5:4b-q8_0
Pre-run commit: 9b6c95c
Status: Failed

## Objective

Review the architecture and identify gaps against
the Tribunal specification.

## Observed error

Error: the prompt is longer than the context length
currently available to the model; shorten the prompt,
adjust the context length in settings, or use a model
with a longer context length

## Engineering decision

Increase the active context window using a dedicated
local model configuration before retrying.

## Related documentation

- docs/agent-runs/001-architecture-review.md
- docs/lessons/context-window.md

No architectural review was produced.
