---
name: system-design
description: Design or revise software architecture, compare architecture options, prototype uncertain system behavior, and create or review C4 diagrams. Use for a new system, service, platform, or major feature, and for targeted architecture decisions or views.
---

# System design

## Start or resume

- **Full design.** Frame the problem, agree on the design scope, then review the required C4 views in dependency order. Use the approved design as the basis for planning.
- **Focused request.** Deliver the requested decision analysis, view, review, or revision at the requested depth. Read the parent view and relevant decisions when available. Draft from stated assumptions if enough is known. Use the review and reopening rules for any existing design artifacts the request changes.

When working with an **existing design**, read `DESIGN.md`, the requested artifact, and its prerequisites. Resume at the requested step or the earliest affected prerequisite. Record any explicit approval the user has just given for the current version. Reuse settled decisions and matching approvals.

Research facts and cite the evidence that affects the design. Recommend answers to open questions that materially affect architecture or goals. Treat explicit user choices as settled and record reversible drafting assumptions. Ask for user judgment when a material choice remains open or when a required artifact is ready for approval.

Use local docs and accessible previews as the default review surface. When the user authorizes a design branch or draft PR, follow [the publication workflow](references/design-docs.md#review-publication) within that scope.

## 1. Frame

For a full design, write two statements with the user before drafting the context view.

1. **Problem statement**: what hurts today, for whom, and what it costs. It names no technology that is part of the answer, because a problem framed as a solution can only ever be solved one way. If the user's problem statement contains the solution ("we need a management plane"), grill for the pain underneath it.
2. **Proposed solution**: the approach and named technologies the user intends to use, as a hypothesis the design will test. Treating it as a hypothesis lets later levels push back when a technology cannot do what the solution assumes. Add goals as observable outcomes, non-goals, and hard constraints (platform, budget, team, compliance, deadlines). Give each goal an acceptance criterion and a way to verify it, including relevant quality attributes such as reliability, latency or cost. Recommend measurable targets where missing, and confirm them with the user.

Create the design directory and `DESIGN.md` using [the design doc layout](references/design-docs.md). In an existing codebase, survey the parts the solution touches and record the current state. For a full design, propose the views needed to resolve material risks and record agreed coverage and deferrals in the design map. Start with context and containers, cover the custom containers that require component decisions, and select code views where contracts need agreement.

Framing is complete when the recorded problem, proposed solution, and review scope reflect the user’s confirmed intent. Use confirmations already supplied in the request.

## 2. Descend the levels

For a full design, review required views in order from context to code. On entering a level, read its section of [the C4 level guide](references/c4-levels.md) for scope, diagram conventions and exit checks. Use this loop for each required view:

1. **Research.** Gather the facts this level depends on: existing code, the real capabilities and limits of each named technology, deployment environment. A proposed technology that cannot do what the solution assumes is a finding to raise now.
2. **Grill.** If decisions remain, group the material questions that can be answered now in a short numbered round with a recommendation and reason for each. Probe with concrete scenarios and failure cases ("the gateway is down while an agent is mid-task: what does the caller see?"). Before presenting a decision, [prototype uncertain behavior](#prototype-uncertain-behavior) and [get independent model reviews](#review-complex-decisions-with-multiple-models) when their criteria apply. Wait for the user to resolve open choices that materially change the view before asking for approval. Where a choice is still open, a provisional diagram can make the alternatives easier to review.
3. **Draw.** Write the level's diagram and its doc. Use the level guide’s element and relationship labels. Mark unresolved choices and drafting assumptions in the doc.
4. **Review.** Mark the current artifact `in review` and share its doc and inspected preview. If rendering is unavailable, provide the editable source and a plain-language walkthrough. Trace one scenario through the view and call out the decisions, assumptions and scope boundaries that need review.
5. **Refine.** Apply corrections and return the revised view for review. Wait for explicit approval before advancing dependent work in a full design or after reopening an approved artifact. Honor approval of the current version already given by the user.
6. **Record.** Put the artifact’s approval date in its doc and in `DESIGN.md`. Use a commit or revision link when available. Log decisions with alternatives and reasons, and give unresolved items an owner or mark the owner as TBD.

For levels 3 and 4, review the agreed targets in dependency order. Record coverage and deferrals per target.

**Consistency across levels.** Give each expanded element one structural parent. Keep external dependencies outside the expanded boundary. Check that cross-boundary interactions agree with the coarser view and trace them to the relevant internal elements. Use consistent names across diagrams and docs.

**Reopen changed decisions.** When a correction changes approved responsibilities, interfaces, relationships, technology choices or trust boundaries, mark that diagram and its doc `in review` in both the level doc and `DESIGN.md`. If the design was ready for planning, update its overall status using the handoff criteria. Check dependent diagrams, flows and acceptance criteria; mark affected approved artifacts `in review` too, while preserving unaffected approvals. If a lower level exposes an error above it, revise and present the upper level first, explain the impact, and wait for renewed approval before resuming dependent design work. Review affected downstream artifacts in order. Approval applies to the version shown; a rejection or correction starts another review round. Editorial fixes that preserve meaning do not reopen approval.

### Prototype uncertain behavior

At any design stage, default to a prototype when running code can answer an open question about system behavior. Break broad questions into independently observable experiments. When different interpretations would change what to test or what counts as an answer, describe the smallest experiment for each, recommend which to run first, and wait for the user to choose the scope before building. Once the question and observation are clear, write both at the top of the artifact and run the smallest experiment that can produce the observation.

- **Timing, concurrency, or failure.** Use a script or harness with a known starting state. Control timing or inject the failure, then report events and state changes. For a Kubernetes operator, interrupt reconciliation after it creates a child resource and before it writes status, then run reconciliation again and observe whether it converges.
- **State, workflow, or contract the user needs to explore.** Use the interface that helps the reviewer inspect the behavior, such as a CLI, API client, or self-contained HTML demo. Keep behavior separate from the controls. Show relevant state after each action and provide both free exploration and guided cases that reset to a known state. For a DevEx CLI, exercise a partial failure and rerun so the reviewer can see the exit code, output, and resource state.
- **Workflow alternatives.** Compare meaningfully different approaches with the same inputs when the choice could change a requirement, state model, or contract. For a visual workflow, a switcher can make the alternatives easy to compare. Prototype layout-only choices when the user asks.

Make the artifact runnable with one command or by opening one file. Keep it in an isolated scratch location. Use in-memory state or fixtures when they can answer the question. When dependency semantics matter, use a real dependency in an isolated environment if available. If an external or cloud service is unavailable, look for a local substitute that supports the operation and behavior being tested. For example, consider Floci or LocalStack for AWS emulation and Testcontainers for disposable instances of databases, brokers, or emulators. Check the relevant operation and failure semantics before choosing. If the substitute cannot reproduce them, use it for the questions it can answer and record what still needs validation against the real service.

Before cleanup, record the question, how to rerun it, environment and dependency versions, scenarios, observed result, limits, and implications for the design decision. Link a retained runnable artifact when available. Carry the agreed decision into the relevant design view or contract and use the finding in any subsequent model review. If the result is inconclusive, record the remaining uncertainty and the observation needed to resolve it. Keep the prototype separate from production and the design PR.

### Review complex decisions with multiple models

When architecture choices need to work together or a single decision would be costly to reverse, ask three sub-agents using distinct models for independent reviews. For example, an MCP gateway's routing, session storage, and failover may need to be considered together. Changing the retry contract for tool calls after clients rely on it may warrant review on its own. Use supported model IDs and prefer different providers when available. If fewer than three can run, use the available reviews and report which models contributed and where coverage was limited. Continue with a direct analysis if delegation is unavailable.

Run the reviews in parallel when supported. Before reviewers rank options, give each the same decision questions, confirmed constraints, relevant evidence, and available prototype findings with their limits. Keep reviewers' responses independent. Ask each to propose and rank viable options, give pros and cons, and flag assumptions, failure cases, and evidence gaps. Have them consider interdependent choices together so that their recommendations can work as a set.

Read the responses, verify claims that affect the ranking, and merge equivalent proposals. Present the two strongest viable options for each independent decision or compatible set of linked decisions. Give concrete pros and cons for each, name the decisive trade-off and your recommendation, and ask the user to choose. If only one option meets the constraints, explain why the runner-up falls short. Record the decision and its rationale after the user answers.

## 3. Tie it together

After reviewing the agreed structural views, check the design end to end. Use the scenarios the user provided or propose the main success paths, the most important failure, and one operational path (deploy, upgrade or recovery). For each, write a sequence diagram in `flows.md` that follows each hop to its deepest agreed level, using names from the approved diagrams. A component deliberately left out of level 4 remains a component in the flow; record the deferred detail and its reason rather than inventing code elements. Use separate diagrams for different zoom levels when that makes the walkthrough easier to follow.

When infrastructure placement, identity or failure isolation affects the design, add `deployment.md` using [the deployment view guide](references/c4-levels.md#supporting-view-deployment). Start it alongside level 2 when those concerns drive container decisions, and finalize it with the operational flows. Review it with the same loop and keep it consistent with the logical container diagram. An operational sequence explains what happens over time; this view explains where the software runs.

Then complete the traceability table in `DESIGN.md`: each goal mapped to the elements that deliver it, its acceptance criterion and the verification method. Include the workload, failure conditions or baseline needed to make measurements meaningful. Distinguish proposed checks from evidence already collected. Each element must support a goal; a goal with no element is a gap, and an element with no goal is scope to cut or justify. Resolve both with the user.

Finish when every chosen scenario traces through the agreed diagrams without an unexplained element or relationship, every goal has a verification method, and the user has approved the flows and any deployment view. Invite a walkthrough from the user when they want to test their understanding.

## 4. Hand off

Finish `DESIGN.md` with a build order derived from the dependency direction in the diagrams, the risks worth proving early, and the remaining open questions. Classify each question as an architecture blocker or a deferred implementation detail. A question is a blocker if its answer could change feasibility, boundaries, contracts, technology choices or the ability to meet an acceptance criterion.

Mark the design `ready for planning` only when the agreed review scope has current approval and each blocker is resolved or explicitly accepted by the user as a risk. If reviews are pending, keep the design `in review` once the required artifacts are drafted. For each accepted risk, record the uncertainty, impact, owner, validation step and the work it must precede; planning must respect that dependency. If a blocker remains unaccepted, keep the status `blocked` and identify the evidence or decision needed. Deferred implementation details carry an owner and the work they affect.

Write `plan.md` or production code when the user asks, using this design set as the starting point. Throwaway prototypes can run during design to gather evidence for decisions.

When implementation later contradicts the design, update the affected diagram and doc in the same change so the design set stays a true map of the code.
