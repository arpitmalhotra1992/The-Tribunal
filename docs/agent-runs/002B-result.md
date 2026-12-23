# Run 002B — Advocate validation review

## Objective

Generate advocate validation tests from the
written validation contract.

## Agent

OpenCode with local Ollama tribunal-qwen:32k.

## Observed behaviour

The agent generated both tests and implementation
inside the project repository despite the intended
separate workspace.

The intended independence between test generation
and implementation was therefore lost.

The generated tests are retained as regression tests.

## Review findings

- Duplicate string validation helper.
- The 119-word closing contained 29 words.
- The 120-word closing contained 29 words.
- The 121-word closing contained 125 words.
- The 121-word doubt contained 29 words.

All generated tests had passed despite these defects.

## Corrections

ChatGPT assisted with reviewing the generated code,
removing the duplicate helper, correcting fixtures
and preparing additional verification checks.

Word counts are constructed deterministically.

Original agent output is retained in artifacts
with trailing whitespace normalized.

## Verification

- Complete offline unittest suite.
- Separate boundary checks.
- Input integrity checks.
- Injected 119-word maximum.
- Injected 121-word maximum.

Both injected faults were detected.

## Remaining limitations

Structural checks cannot verify factual accuracy,
the philosophical quality of an argument or whether
the position is a meaningful single sentence.

Judge validation and workflow integration remain pending.
