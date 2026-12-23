# Run 006 — Seven independent role profiles

## Objective

Create distinct advocate and judge instructions
based on the Jon Snow Case Asset Pack version 1.0.

## Coding agent

OpenCode using local Ollama tribunal-qwen:32k.

## Initial findings

Seven role profiles were generated.

Runtime inspection established that shared
instructions remained unresolved placeholders.

The generated implementation also contained
an incorrect episode title and an incorrect
advocate output field count.

## Review corrections

ChatGPT assisted with correcting prompt construction,
role identity inclusion, source references and
judicial neutrality.

The original implementation was preserved.

## Verification

Five additional test methods verified:

- Role identity.
- Shared evidence instructions.
- Appropriate output contracts.
- Separation of individual profiles.
- Rejection of unknown roles.

The complete offline suite passed 85 tests.

## Remaining limitations

Structural prompt checks cannot establish the
quality, accuracy or philosophical depth of
live model responses.

Live product evaluation remains pending.
