# Feature planning and Linear handoff

## Build the plan

When asked for a plan or Linear handoff, use the current design, decision record, goal traceability and build order. Write `plan.md` alongside the design unless the project has another convention. Identify features by an outcome a person or downstream system can verify. Keep implementation steps within their feature. Give each feature an outcome, its prerequisites, and links to the design sections that define its boundaries and acceptance criteria. Put prerequisite features and required risk validation ahead of the work they enable.

Carry unresolved inputs into the affected feature with the information needed, an owner or TBD, and the work that depends on the answer. Preserve the design's readiness status and label any plan that relies on pending review as a draft. Independent features can be drafted while those decisions are pending.

## Prepare the Linear project

For design and implementation together, default to two linked projects. Reuse the existing design project and its decisions. Put delivery milestones and feature tickets in Implementation. Link each feature to the relevant decision and design section. Track the decision, its owner, evidence and approval state as work proceeds. Reopen any affected decision before changing its approved scope. Verify project membership and dependencies after publishing. Follow an explicit user preference for a shared project.

Draft a project name and a short description of the shared outcome, with links to the design and plan. Write one issue per feature in plain language. Use an outcome-oriented title and include these sections in each issue:

- **Problem** explains who is affected, what happens today, and what outcome the feature should deliver.
- **Acceptance criteria** state observable pass/fail conditions grounded in the design and how to verify them. Label proposed targets and checks that still need confirmation.
- **Required information** gives the inputs an implementer needs, including relevant constraints, decisions, dependencies and open questions. Identify the owner or TBD for missing inputs and which work they block. Omit irrelevant implementation detail.
- **Design links** point directly to the relevant views, decisions, contracts or goal criteria. Use links the intended readers can access. Flag unavailable shared links before publication.

Draft locally when write authorization is absent. Design approval, plan approval and review of issue text leave Linear write authorization unchanged. Before writing, use the authorized workspace, team and project scope. Resolve material destination ambiguity with the user. Check for existing matching projects and issues when access permits, and reuse them within the authorized scope. Link prerequisites using Linear dependencies when available and authorized, or name them in the issue body. Verify the resulting project membership and issue count, and report the project and issue links. If a write only partially succeeds, reconcile what exists before retrying and report any remaining gaps.

## Example

This example uses local Markdown paths for draft links. Use accessible equivalents for a shared Linear handoff.

**Project** — Webhook operator recovery

**Plan** — Ship delivery failure visibility first, then internal replay. Replay depends on the delivery status and failure reason defined by the first feature.

**Issue** — Show operators why webhook delivery failed

### Problem

On-call operators have to search worker logs to find out why an order webhook failed. They need to see the latest delivery outcome and failure reason in the operator console.

### Acceptance criteria

- After a test endpoint returns HTTP 503, the console shows the delivery ID, the failed attempt, and HTTP 503 as its reason. Verify with a controlled endpoint and inspect the delivery detail.
- After a retry succeeds, the same detail shows the successful outcome and retains the failed attempt in history. Verify by changing the endpoint to return HTTP 204 before the retry.

### Required information

- Use the delivery ID and attempt statuses from the Dispatcher contract. The delivery history already stores the response status.
- Confirm which operator role can view delivery details with the console owner before implementing the access check.

### Design links

- [Delivery visibility goal and verification](DESIGN.md#delivery-visibility)
- [Dispatcher delivery history contract](3-components/dispatcher.md#delivery-history)
