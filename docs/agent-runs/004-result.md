# Run 004 — Validated hearing engine

## Objective

Connect existing validation functions to the
four-advocate and three-judge workflow.

## Implementation

OpenCode generated hearing.py in a separate
temporary repository clone.

The implementation delegates orchestration
to workflow.run and wraps the supplied caller
with role-specific structural validation.

The generated code was retained with trailing
whitespace normalized.

## Verification

Four integration tests were prepared with
ChatGPT assistance following implementation.

The complete suite passed 75 test methods.

Verification covered:

- Invalid charge preventing inference.
- Seven isolated role calls.
- Prevention of cross-role payload mutation.
- Malformed responses at every role.
- Failure identification.
- Timeout handling and clean retry.
- Absence of an aggregate verdict.

An offline hearing completed successfully using
synthetic advocate and judge responses.

## Review observations

The implementation performs an additional deep
copy beyond the existing orchestration boundary.

The unknown-role fallback should be tightened
if the workflow is extended beyond its fixed roles.

## Remaining work

- Role-specific system instructions.
- Server-side OpenRouter integration.
- Evidence and philosophical quality review.
- Browser interface.
- Live hearing verification.
- Deployment.

No live inference was performed during this run.
