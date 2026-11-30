# Design doc layout

Follow the repository's existing docs convention when it has one. Otherwise create:

```
docs/design/<system-slug>/
├── DESIGN.md                    spine: statements, status, decisions, traceability, build order
├── 1-context.md                 level 1 diagram and notes
├── 2-containers.md              level 2 diagram and notes
├── 3-components/<container>.md  one per container designed at level 3
├── 4-code/<component>.md        one per component designed at level 4
├── flows.md                     end-to-end sequence diagrams
└── deployment.md                when placement, identity or failure boundaries matter
```

Create docs for views in the agreed scope as they are drafted. Use `DESIGN.md` as the index for saved artifacts. List required views without links until their files exist.

## DESIGN.md

```markdown
# <System name> design

Status: <framing | level N in progress | in review | blocked | ready for planning> · Updated: <date>

## Problem statement
<What hurts today, for whom, and what it costs.>

## Proposed solution
<The approach and named technologies, as the hypothesis this design tests.>

## Goals
- G1: <observable outcome>

## Non-goals
- <explicitly out of scope>

## Constraints
- <platform, budget, team, compliance, deadline>

## Current state
<What already exists that this design touches, with paths. Omit for a greenfield system.>

## Design map
| View or target | Scope | Doc | Status |
| --- | --- | --- | --- |
| 1 Context | required | [1-context.md](1-context.md) | approved <date> |
| 2 Containers | required | [2-containers.md](2-containers.md) | in review |
| 3 Components · Management API | required | | not started |
| 4 Code · Request handler | deferred · Level 3 contract is sufficient | | |
| Flows | required | | not started |
| Deployment | omitted · <reason> | | |

## Glossary
| Term | Meaning |
| --- | --- |

## Decisions
| # | Level | Decision | Alternatives considered | Reason |
| --- | --- | --- | --- | --- |

## Open questions
| # | Question | Classification | Affected work | Owner |
| --- | --- | --- | --- | --- |

## Accepted risks
| # | Uncertainty and impact | User acceptance | Owner | Validation step | Must precede |
| --- | --- | --- | --- | --- | --- |

## Traceability
| Goal | Delivered by | Acceptance criterion | Verification method and conditions | Evidence/status |
| --- | --- | --- | --- | --- |

## Build order
<Filled at hand-off: slices in dependency order, with the risks to prove first.>
```

Record a decision in the table when it is made. When the repository keeps ADRs, write decisions that are hard to reverse and the result of a real trade-off as ADRs in its format, and link them from the table.

Approval statuses describe the current contents. Reopen materially changed artifacts and affected dependents as specified in [the review loop](../SKILL.md#2-descend-the-levels). Record deferred scope and its reason in the design map so an intentional omission remains distinguishable from unfinished work.

Classify open questions and record accepted risks using [the handoff criteria](../SKILL.md#4-hand-off). Traceability should specify observable pass/fail criteria and how to check them. For example: `p95 event delivery <= 10s at 100 events/s with healthy endpoints`, verified by a timed integration load test; mark it `proposed` until measured. A validation plan is not evidence that the design has passed it.

## Review publication

When the user has authorized a GitHub review, reuse the agreed design branch and draft PR. Publish only the authorized design docs and diagram assets. Keep the PR in draft during design review and link `DESIGN.md`, the artifact under review, and its preview from the PR description. Share links pinned to the reviewed revision. Update the same PR as the design changes.

If publication is unavailable, share the local doc and preview or source so review can continue. Keep one preview per diagram in each doc and link to its editable source.

## Level docs

```markdown
# Level <N>: <Context | Containers | Components of X | Code of Y>

Zooms into: <link to the parent element's doc> · Status: <in review | approved date>

## Diagram
<A single rendered structural view with separately linked source, scope, title and legend.>

## Elements
| Element | Type | Technology | Responsibility |
| --- | --- | --- | --- |

## Relationships
| From | To | Purpose | Protocol | Failure behaviour |
| --- | --- | --- | --- | --- |

## Assumptions
- <stated without a user answer; confirm or replace during review>

## Deferred to the next level
- <detail deliberately left out>
```

Level 4 docs add the signatures, schemas and state tables in code blocks beneath the diagrams.

## flows.md

Record review status. Use one section per scenario: a sentence stating the trigger and the outcome, a `sequenceDiagram` whose participants are named as they appear in the level diagrams, and a short list of the failure branches with what the caller observes in each. Trace each participant to its deepest agreed level and identify intentionally deferred detail.

## deployment.md

When needed, record the environment, review status and a Mermaid deployment view following [the deployment guide](c4-levels.md#supporting-view-deployment). Link each runtime instance to its logical container doc and explain the relevant placement, identity and failure boundaries. Link the operational flows and acceptance criteria this view supports.
