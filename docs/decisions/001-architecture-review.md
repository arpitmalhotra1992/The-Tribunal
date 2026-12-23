# Architecture review — proposed engineering decisions

Date: 23 December 2026
Related run: 001, Attempt 02

## Recommendations to accept

- Validate charge sheets before model invocation.
- Validate advocate and judge responses.
- Handle timeouts and malformed responses explicitly.
- Display independent judicial verdicts.
- Maintain separate model conversation contexts.

## Recommendations to reject

### Restricting judges to selected advocates

The official case specification requires every judge
to receive all four advocate arguments.

Judicial independence prevents sharing other judges'
rulings. It does not restrict the advocate evidence.

### Existing payload isolation

The agent overlooked deepcopy(payload) in workflow.py.

Payload isolation already exists at the orchestration
boundary. Model conversation isolation still requires
verification when the provider is integrated.

### Closing statement word limit

The 120-word maximum applies to the advocate's closing
statement, not the doubt field.

### Unbounded retries

Retries should be bounded to control cost and latency.
A persistent failure must remain visible.

## Design direction

- Browser-based courtroom experience.
- Python backend.
- Replaceable LLM provider.
- Four independent advocate submissions.
- Three independent judicial evaluations.
- Human retains final judgment.
- No automatic aggregation of verdicts.

## Verification approach

Independent specification-based tests, malformed
response injection, regression testing and human review.

## Review provenance

The OpenCode output was evaluated with assistance from
ChatGPT against the course materials and starter code.
