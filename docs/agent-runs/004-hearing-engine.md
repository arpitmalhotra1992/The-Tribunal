# Run 004 — Validated Tribunal hearing engine

## Goal

Connect the existing orchestration and validation
modules into a complete seven-agent hearing.

The reader must retain responsibility for the
final moral judgment.

## Required implementation

Create hearing.py only.

Read workflow.py, validation.py and SPEC.md.

Provide this public interface:

run_hearing(charge, call)

Import and reuse:

- workflow.run
- workflow.ADVOCATES
- workflow.JUDGES
- workflow.RunFailed
- validation.validate_charge
- validation.validate_advocate
- validation.validate_judge

## Behaviour

Validate the charge before any model call.

Wrap the supplied call function with response
validation appropriate to each role.

Delegate orchestration to workflow.run.

Preserve the existing independent payloads.

All four advocate responses must pass validation
before any judge receives a request.

Each judge must receive the same charge and
all four validated arguments.

Judges must never receive another judge's ruling.

Return the existing workflow result containing
arguments and rulings.

Never compute an aggregate verdict.

## Failure handling

An invalid charge raises ValueError before inference.

Invalid advocate and judge responses must cause
RunFailed identifying the affected role through
the existing workflow error handling.

Timeouts and provider failures must propagate
through the existing RunFailed mechanism.

Never invent missing arguments or rulings.

## Constraints

Use Python standard library only.

Do not modify workflow.py or validation.py.

Do not implement network calls.

Do not access API keys or credentials.

Do not modify tests.

Do not execute shell commands.

Do not commit or push.

Create only hearing.py.

Keep the implementation concise.
