# Run 001 — Attempt 02

Date: 23 December 2026

Agent: OpenCode Plan

Model: ollama/tribunal-qwen:32k

Pre-run commit: 205956e

Status: Review generated, subject to human review.

The following is the captured agent response. Its recommendations require verification.

## Architectural Review: Tribunal (TRB-JS-001)

### 1. Acceptance Criteria Analysis

#### ✅ Satisfied (Current Implementation)
| # | Criterion | Status | Evidence |
|---|-----------|--------|----------|
| 1 | Charge sheet with all fields, missing-field explanation before model call | ⚠️ Partial | SPEC requires structure but `workflow.py` has no charge schema validation |
| 2 | Four advocates (Jon, Tyrion, Dany, Grey Worm) with strict format: 1 sentence + 3 points + counterarg + response + doubt ≤120 words | ⚠️ Partial | `ADVOCATES` tuple defined; no word-length validator |
| 3 | Fresh context per judge; isolation of verdicts; Kant/Mill/Arendt framing (no impersonation) | ❌ Not implemented | Sequential flow in `run()` but no "fresh context" or judge-specific prompts |
| 4 | Three-column display: JUSTIFIED/NOT JUSTIFIED, principle, reasons + objection + doubt | ❌ Not implemented | No UI/rendering layer; output format not enforced |
| 5 | State management (ready/in progress/failed/complete); timeout → failure with role identification; clean retry | ⚠️ Partial | `RunFailed` exception exists; but no state machine or timeout handling |
| 6 | Audit trail + checkpoint verification | ❌ Not implemented | `AUDIT.md` tracks history, but automated audit is missing |

#### ❌ Incomplete / Missing
| # | Criterion | Gap |
|---|-----------|-----|
| 1 | Charge schema validation before model call | No schema enforcement in workflow |
| 2 | Advocate format validators (word count, required fields) | Only response type checked |
| 3 | Fresh context isolation per judge | Current flow passes shared state; judges may see prior rulings |
| 4 | Three-column verdict display | Requires frontend or structured output spec |
| 5 | State machine with timeout detection | No `RunInProgress`, timeouts, or retry logic |
| 6 | Automated audit trail verification | Manual only; no CI checks |

---

### 2. Architectural Risks

| Risk | Severity | Origin | Impact Mitigation |
|------|----------|--------|-------------------|
| **Context contamination** | 🔴 Critical | Judges receive arguments from *previous* run | Need "fresh context" slice per judge; reset shared state before invoking each judge |
| **Timeout masking** | 🔴 Critical | No timeout detection → silent verdicts | Implement per-call timeout with explicit `RunFailed(role)` signal |
| **Word-count bypass** | 🟠 High | Advocates can exceed 120-word limit if unvalidated | Add post-prompt validator before model call; fail fast on violation |
| **Judge cross-talk** | 🔴 Critical | Judge B may see Judge A's output if state shared | Use fresh copies; never pass `rulings` to subsequent judge invocations |
| **Model fallback** | 🟠 High | Single-model dependency in `opencode.jsonc` | Add model registry; graceful degradation on failure |
| **No retry logic** | 🟡 Medium | Timeout/failure doesn't trigger clean restart | Implement `retry_until_complete()` pattern per role |

---

### 3. Missing Validation Checks

1. **Charge schema validation** — Verify all required fields before any model call.
2. **Advocate input validator** — Enforce: exactly one sentence, three bullet points, one counterarg/response pair, one doubt ≤120 words.
3. **Output schema enforcement** — Each role must return valid dict with expected keys; unknown verdicts rejected.
4. **Fresh context guardrail** — Ensure judges never see prior run data or other judges' outputs.
5. **Timeout per invocation** — Detect hangs, mark affected role as failed, block downstream roles.
6. **State transition guards** — Only allow `ready → in-progress → success` or `ready → in-progress → failed`.

---

### 4. Agent Independence Analysis

Current `workflow.py` issues:

```python
# Problematic: judges receive shared arguments dict
rulings = {role: invoke(role, record) for role in JUDGES}  # Line 28
```

- **Shared state**: `record` passed to all judges includes prior advocate outputs.
- **No isolation**: If advocates share state, judges see full conversation history.
- **Fix**: Each judge call must receive a *copy* of charge + their specific advocate subset only.
- **Rule from AGENTS.md**: "Never give the model shared chat history."

---

### 5. Recommended Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Orchestrator Layer                      │
│  (workflow.py + orchestrator.py + state machine)           │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ Advocate │→ │ Judge A  │→ │ Judge B  │→ │ Judge C  │   │
│  │ (jon)    │  │ (duty)   │  │ (harm)   │  │ (power)  │   │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘   │
│       │             │             │             │          │
│       └─────────────┼─────────────┴─────────────┘          │
│                    ▼                                       │
│                Shared charge copy                         │
└─────────────────────────────────────────────────────────────┘
```

**Key architectural principles:**

1. **Fresh context slice** — Each judge receives *only* their assigned advocate's output, no prior rulings or shared conversation history.
2. **State machine per role** — `ready → in_progress → success/failure` with timeout detection.
3. **Strict schema enforcement** — All inputs/outputs validated before model calls and after returns.
4. **Fail-fast strategy** — Any advocate failure blocks all subsequent roles; no partial verdicts.
5. **Retry on clean slate** — Failed run triggers full restart per acceptance criterion #5.

---

### 6. Implementation Stages (Small, Verifiable Iterations)

#### Stage 1: Schema & Input Validation (Acceptance Criteria 1–2)
- Add `ChargeSchema` validation class.
- Implement advocate format validator (sentence count, word limit).
- Acceptance test: Reject malformed charge; pass valid one.

#### Stage 2: Fresh Context Per Judge (Criterion 3)
- Modify `run()` to copy charge into isolated context per judge.
- Ensure judges never see other judges' outputs.
- Test: Verify judge isolation with shared state injection.

#### Stage 3: Timeout & State Machine (Criterion 5)
- Implement `RunInProgress` state; add timeout decorator or middleware.
- Detect hangs and emit `RunFailed(role)` + no downstream calls.
- Acceptance test: Simulate timeout → verify judges not invoked.

#### Stage 4: Retry Logic & UI Output (Criterion 5–4)
- Add retry pattern on failure (max 1 clean restart).
- Define three-column output format for verdicts.
- Test: Failed advocate triggers full clean rerun.

---

### 7. Decisions Requiring Human Judgment

| Decision | Why | Options |
|----------|-----|---------|
| **Model selection** | Performance vs reasoning balance | Ollama Qwen 3.5 4B (current) vs larger models for complex roles |
| **Frontend vs CLI** | Criterion #4 requires "three-column display" | Interactive terminal UI vs external web app integration |
| **Timeout strategy** | Aggressive timeouts may block valid long responses | Timeout values per role; retry thresholds |
| **Storage format** | Audit trail persistence (Criterion 6) | JSON files vs database vs git history checks |
| **"Agreed facts" handling** | SPEC cites HBO S8E6 only — how to inject this? | Hardcode fact array, load from external source, or manual entry |

---

### Summary

The Tribunal project requires **strict isolation**, **validated input/output**, **timeout-aware execution**, and **clean state transitions**. The current `workflow.py` provides a foundation but lacks:

1. Input format validation
2. Fresh context per judge
3. Timeout/state management
4. Three-column verdict display logic

**Next recommended step**: Implement Stage 1 (schema validation) and verify against acceptance criteria 1–2 before proceeding to isolation concerns in Stage 2.

---

*This review satisfies the constraints in the architecture review task: no modifications, no dependencies installed, no external calls.*
