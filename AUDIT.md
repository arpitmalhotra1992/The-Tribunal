# Build record
## 18 December 2026 · framing
ChatGPT drafted the specification and context from the course materials. The reader retains judgment, so the product has no voting or summary stage. The first test target is isolation because a plausible verdict could hide contamination. These choices await student review.

## 18 December 2026 · offline orchestration
ChatGPT implemented sequential calls with copied inputs so later calls cannot mutate earlier evidence. Three synthetic tests passed with python3 -m unittest -v. They check isolated payloads, a blocked judge stage after timeout and rejection of unknown verdicts. The caller must still enforce fresh provider sessions and complete response schemas. No live model was called.

## 23 December 2026 — Development preparation

The public repository was submitted to the course
reviewer. Five of six structural checks passed.

The outstanding check concerned development history
being concentrated on one day.

The existing starter was generated with ChatGPT Codex.
Further implementation will be directed through OpenCode.

A separate development branch has been created to
isolate implementation work from the existing main branch.

The first OpenCode task is an architectural review
before implementation.

Task reference:
docs/agent-runs/001-architecture-review.md

OpenCode execution and verification remain pending.

## 23 December 2026 — Run 001, Attempt 01

OpenCode attempted the architectural review using
the local Qwen 3.5 4B Q8 model.

Execution failed because the available context
window was insufficient.

The active context was verified at 4096 tokens.

A dedicated Tribunal model configuration was created
with 32768 tokens and verified using Ollama.

Decision: Retry the architectural review using the
larger context window while retaining the same model.

The first failure has been retained in the audit trail.

Evidence:
- docs/agent-runs/001-attempt-01.md
- docs/lessons/context-window.md

## 23 December 2026 — Run 001, Attempt 02

OpenCode completed the architectural review using the
local 32K context model.

Two attempted external-directory reads were rejected
by the permission system. The agent subsequently read
the correct repository files.

The working tree remained clean after execution.

Review identified incorrect recommendations concerning
judge inputs, existing payload isolation and the
advocate closing-statement word limit.

References:
- docs/agent-runs/001-attempt-02.md
- docs/decisions/001-architecture-review.md

Proposed next task: specification-based validation tests.

## 23 December 2026 — Run 002 preparation

Decision: Generate validation tests independently
from the implementation.

Reason: Tests derived from implementation can
reproduce the same underlying mistake.

A dedicated validation contract defines the public
interface, expected behaviour and boundary cases.

An isolated working directory will provide OpenCode
with the specifications without production code.

References:
- docs/validation-contract.md
- docs/agent-runs/002-validation-tests.md

Execution pending.

## 23 December 2026 — Run 002, Attempt 01

Independent test generation failed during model resolution.

Direct inference confirmed that the local model works.
Model discovery differed between the project directory
and the isolated test workspace.

Decision: Retain test isolation and retry using the
background service after confirming model discovery.

Reference: docs/agent-runs/002-attempt-01.md

## 23 December 2026 — Test generation decomposition

Run 002 Attempt 02 encountered two response timeouts
after successfully reading the specification.

Decision: Divide the test-generation workload into
three independently verifiable tasks.

Run 002A will address charge sheet validation.

The selected development model is
opencode/deepseek-v4.1-flash-free.

The model change is intended to evaluate an alternative
to the local model that encountered generation timeouts.

References:
- docs/agent-runs/002-attempt-02.md
- docs/agent-runs/002A-charge-tests.md

## 23 December 2026 — Run 002A, Attempt 01

The hosted DeepSeek model was selected to evaluate
an alternative to local generation.

The provider rejected the request because its free
usage allowance had been exhausted.

No test code was generated.

Pre-run commit: c437e36

Decision: Return to the existing local Qwen model
and retain the smaller, decomposed task scope.

The next attempt will generate charge validation
tests only, using a concise implementation.

## 23 December 2026 — Run 002A completed

OpenCode produced 14 independent charge validation tests.

Review identified a missing import, insufficient mutation
detection and incomplete type validation coverage.

The corrected suite contains 22 test methods.

Original output and reviewed tests have been retained.

The initial test execution demonstrated the absence
of the production validation module.

## 23 December 2026 — Run 003A preparation

Decision: Implement charge validation directly from
the specification in a separate working directory.

The implementation agent will not be supplied with
the independently generated tests.

Acceptance will be determined by independent tests
and subsequent code review.

## 23 December 2026 — Run 003A accepted

OpenCode implemented charge sheet validation from
the written validation contract in an isolated
implementation workspace.

The independent validation suite passed 22/22 tests.
The workflow regression suite passed 3/3 tests.

A controlled negative verification experiment disabled
list validation in a temporary copy.

Eight tests detected the injected defect.

The original implementation subsequently passed
all 25 tests.

Decision: Accept the validator following code review,
independent verification and negative testing.

Reference:
docs/agent-runs/003A-result.md

## 23 December 2026 — Run 002B

OpenCode generated advocate validation logic and
20 associated tests.

The agent exceeded its intended task scope and
modified production code during test generation.

Review identified incorrect word-count fixtures
and a duplicated validation helper.

ChatGPT-assisted corrections were applied and
additional boundary checks were performed.

Two deliberately incorrect word limits were tested
in temporary directories. Both were detected.

The generated tests are classified as regression
tests because the agent also saw the implementation.

Evidence:

- docs/agent-runs/002B-result.md
- docs/verification/002B-test-results.txt
- docs/verification/002B-boundaries.txt
- docs/verification/002B-negative-tests.txt

Next task is judge validation followed by integration
of the validation gates into the hearing workflow.

## 23 December 2026 — Judge validation preparation

Prepared 26 judge validation test methods with
ChatGPT assistance from the validation contract.

The existing 45 regression tests passed before
preparing the judge implementation task.

The intended implementation will be generated
through OpenCode in a separate temporary clone.

Judge tests are excluded from the implementation
workspace to reduce implementation bias.

Acceptance requires passing tests and manual review.

Reference:

- test_judge.py
- docs/agent-runs/003C-judge-validator.md

Implementation pending.

## 23 December 2026 — Judge validator accepted

OpenCode implemented judicial response validation
using the written validation contract.

Pre-run commit: 19e7b09

The generated implementation was reviewed against
the contract and verified using separately prepared
tests.

Verification included 71 passing offline tests
and three detected injected faults.

The original implementation of charge and advocate
validation was preserved.

Evidence:

- docs/agent-runs/003C-judge-validator.md
- docs/agent-runs/003C-result.md
- docs/agent-runs/artifacts/003C-generated-validator.txt
- docs/verification/003C-test-results.txt
- docs/verification/003C-negative-tests.txt

Next objective is connecting all three validators
to the four-advocate and three-judge workflow.

## 23 December 2026 — Hearing engine preparation

The three response validation functions have
passed their offline verification gates.

The next implementation connects charge, advocate
and judge validation with the existing orchestration.

Decision to retain workflow.run as the single
orchestration mechanism avoids duplicating the
four-advocate and three-judge sequencing logic.

OpenRouter authentication has been verified
separately. No credentials are stored in the
repository.

No live inference is required for this task.

Reference:

- docs/agent-runs/004-hearing-engine.md

Implementation pending.

## 23 December 2026 — Validated hearing engine

Pre-run commit: 07ad679

OpenCode implemented the hearing engine by
reusing workflow.run and the existing validators.

A separate verification workspace was used
before integration.

The complete offline suite passed 75 tests.

A synthetic hearing completed all four advocate
calls and three judicial calls.

No aggregate verdict was generated.

No OpenRouter credits were consumed by the
offline hearing.

References:

- docs/agent-runs/004-result.md
- docs/verification/004-test-results.txt
- docs/verification/004-offline-hearing.txt

Next objective is role-specific instructions
and server-side model integration.

## 23 December 2026 — OpenRouter provider preparation

The offline hearing engine passed 75 tests.

The initial model selected for evaluation is
openai/gpt-4.1-mini because of its structured
output support and published token pricing.

A single reusable provider client will serve
all seven roles through fresh request contexts.

Credentials remain outside the repository.

The provider must reject malformed responses
and propagate explicit failures.

Automatic retries are excluded to control
unexpected expenditure.

Reference:

- docs/agent-runs/005-openrouter-provider.md

Implementation pending.

## 23 December 2026 — Run 005 rejected

The generated OpenRouter provider passed syntax
verification but failed independent offline review.

ChatGPT-assisted verification identified incorrect
routing configuration, insufficient timeout handling,
incomplete response validation and unsafe exception
handling.

The implementation was rejected before integration.

The original candidate has been preserved.

Run 005B will address these defects through OpenCode.

References:

- docs/agent-runs/artifacts/005-original-provider.txt
- docs/agent-runs/005B-provider-corrections.md

Correction pending.

## 23 December 2026 — OpenRouter provider integration

Pre-run commit: 3a773bd

OpenCode produced a revised provider implementation.

Further review revealed that syntax validation
had passed despite a runtime import failure.

Additional ChatGPT-assisted corrections addressed
credential validation, provider errors and network
connection failures.

Five offline provider test methods were added.

All 80 offline tests passed before acceptance.

No live inference was performed during these tests.

References:

- docs/agent-runs/005B-result.md
- docs/verification/005B-provider-tests.txt
- docs/verification/005B-all-tests.txt

## 23 December 2026 — First live provider verification

The provider successfully returned a structured
courtroom announcement through OpenRouter.

The response passed the expected status,
non-empty content and word-count checks.

Reference:

- docs/verification/005B-live-inference.md

## 23 December 2026 — Role profile preparation

Prepared seven role specifications informed by
the official Jon Snow Case Asset Pack.

ChatGPT assisted with translating the character
and philosophical requirements into implementation
instructions.

The four advocates should present distinctive,
evidence-grounded arguments.

The three judges must reason independently and
must not be assigned predetermined verdicts.

The application will retain the final judgment
for the reader.

Reference:

- docs/agent-runs/006-role-profiles.md

Implementation pending.

## 23 December 2026 — Role profiles accepted

Pre-run commit: 47e47ed

OpenCode generated seven distinct role profiles.

Runtime review identified unresolved instruction
placeholders despite successful syntax verification.

ChatGPT-assisted corrections ensured that each
role receives its identity, shared evidence rules
and appropriate output instructions.

The source episode and advocate field count
were corrected.

All 85 offline test methods passed.

References:

- roles.py
- test_roles.py
- docs/agent-runs/006-result.md
- docs/verification/006-role-tests.txt
- docs/verification/006-profile-roster.txt
- docs/verification/006-all-tests.txt
