# The Tribunal · TRB-JS-001
Draft for Arpit Malhotra to review. Sources are the case asset pack v1.0 and Session 4 slides 3–8, 18–23.

A reader who may never have seen Game of Thrones should be able to weigh competing reasons and decide whether Jon Snow was justified in intentionally killing Daenerys after the fall of King's Landing. Judge the act using what Jon could reasonably know then. Leave the final judgment to the reader.

## Acceptance criteria
1. Offer the agreed charge sheet for review and submission. Show the ID, source, defendant, deceased, act, question, permitted verdicts, kind of judgment, agreed facts, open questions and evidence rules. Explain missing fields before any model call.
2. Give the same charge separately to Jon and Tyrion for the defence and Daenerys and Grey Worm for the prosecution. Give each only their own profile and output instructions. Require a one-sentence position, exactly three supported points, strongest counterargument and response, a doubt and a closing of at most 120 words.
3. Only after all four arguments pass validation, send the same charge and all four arguments to each judge in a fresh context with that judge's profile and format. Never share a ruling between judges. A examines duty and right (Kant), B harm and liberty (Mill), C power and responsibility (Arendt). Do not impersonate philosophers or prescribe conclusions.
4. Each ruling contains JUSTIFIED or NOT JUSTIFIED, a main principle, at least two factual reasons, the strongest objection and reply, and a doubt that could change the verdict. Display three equally prominent columns with reasons, access to the arguments and no aggregate verdict, even on unanimity.
5. Distinguish ready, in progress, failed and complete states. A timeout, missing output or invalid response must mark the run failed and identify the affected role. Never substitute a verdict. A retry starts a clean run.
6. Verify the deployed app and public GitHub repository with an audit trail. Checkpoint 22 December 2026 noon requires specification, context file and first build commits. Final 24 December 2026 at 23:59.

## Evidence review
Use agreed facts and HBO series through S8E6 only. Exclude hindsight, novels, interviews, fan theories and modern criminal law. Label forecasts and counterfactuals. Check urgency, necessity, authority, motive, proportionality and responsibility. Review alternative actions against time, feasibility, control of Drogon and armies, and cost of failure. Manually check claims against sources. Passing a format check cannot establish truth.

## Open decisions
Confirm the charge input format with course guidance. Select models, hosting and storage after the offline protocol tests. The first prototype uses Python and a replaceable caller. A full browser run, model integration and deployment remain pending.
