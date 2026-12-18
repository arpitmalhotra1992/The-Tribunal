# Build record
## 18 December 2026 · framing
ChatGPT drafted the specification and context from the course materials. The reader retains judgment, so the product has no voting or summary stage. The first test target is isolation because a plausible verdict could hide contamination. These choices await student review.

## 18 December 2026 · offline orchestration
ChatGPT implemented sequential calls with copied inputs so later calls cannot mutate earlier evidence. Three synthetic tests passed with python3 -m unittest -v. They check isolated payloads, a blocked judge stage after timeout and rejection of unknown verdicts. The caller must still enforce fresh provider sessions and complete response schemas. No live model was called.
