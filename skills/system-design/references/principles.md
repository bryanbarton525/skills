# Engineering questions for design reviews

Select questions that bear on this decision. Apply them to the observed scenario and record the evidence that would change the recommendation. Respect approved boundaries, external compatibility and the user’s publication choices.

| Principle | Question | Evidence or action |
| --- | --- | --- |
| [attack-the-premise](principles/attack-the-premise.md) | What assumption did both fixes share when they failed the same check? | State it and test a prediction that would differ if it were false. |
| [boundary-discipline](principles/boundary-discipline.md) | Where does untrusted input become a domain value? | Validate and convert it at entry, then keep framework types and input checks out of core logic. |
| [build-the-lever](principles/build-the-lever.md) | How can a reviewer rerun this migration or verify its result? | Complete one case by hand, then prove a small script reproduces it safely. |
| [encode-lessons-in-structure](principles/encode-lessons-in-structure.md) | Which recurring review correction can the system enforce? | Add a check that catches the failure, or document a concrete example when judgment is required. |
| [exhaust-the-design-space](principles/exhaust-the-design-space.md) | Which design handles the hardest scenario best? | Compare two or three competing prototypes side by side on the same scenario before committing. |
| [experience-first](principles/experience-first.md) | Which features help users finish the main task? | Walk through a prototype, test feedback and error recovery, and cut features that distract from that task. |
| [explain-the-number](principles/explain-the-number.md) | What decision would this metric change? | Set a threshold before measuring, report run count and spread, identify the bottleneck, and verify the expected work ran. |
| [fix-root-causes](principles/fix-root-causes.md) | Where did the system first mishandle or create the state? | Reproduce the failure, trace state to that decision, and fix every occurrence of the same fault. |
| [foundational-thinking](principles/foundational-thinking.md) | Which data model fits common access patterns and concurrent updates? | Map reads and writes, isolate conflicting state, and establish shared types before adding features. |
| [guard-the-context-window](principles/guard-the-context-window.md) | How much source material can each design phase handle? | Set file and output limits per phase and carry forward only findings needed for decisions. |
| [laziness-protocol](principles/laziness-protocol.md) | What is the smallest change that solves the problem? | Delete redundant layers and make each repeated decision in one place. |
| [make-operations-idempotent](principles/make-operations-idempotent.md) | Does the operation reach the same state after retries or crashes? | Reconcile current state to the goal and test duplicate runs and recovery after each step. |
| [migrate-callers-then-delete-legacy-apis](principles/migrate-callers-then-delete-legacy-apis.md) | Can every caller switch in one release? | Confirm there are no external dependents, migrate all callers, delete the old API, and test the new contract. |
| [minimize-reader-load](principles/minimize-reader-load.md) | Can a new reader find where a value comes from and what changes it? | Time the trace, remove forwarding layers, and narrow the scope of mutable state. |
| [model-the-domain](principles/model-the-domain.md) | Which invalid combinations can the current model express? | Use explicit states and transitions to rule out those combinations and remove repeated checks. |
| [never-block-on-the-human](principles/never-block-on-the-human.md) | Which decisions can the team undo without losing data or making external commitments? | Proceed with reversible choices, record assumptions, and seek approval for irreversible actions. |
| [outcome-oriented-execution](principles/outcome-oriented-execution.md) | What must work when the migration ends, and which phases can tolerate temporary breakage? | Define phase checks, then run full static and runtime checks at completion. |
| [prove-it-works](principles/prove-it-works.md) | What direct observation would show that the delivered system meets its requirement? | Run the real workflow and compare its output or effects with the expected result. |
| [redesign-from-first-principles](principles/redesign-from-first-principles.md) | How would the system look if this requirement had existed from the start? | Review affected components, then update types, docs, and examples in increments toward that design. |
| [separate-before-serializing-shared-state](principles/separate-before-serializing-shared-state.md) | Do concurrent writers need one shared record? | Give each writer its own key and merge on read. Use a single writer if the record must be shared. |
| [sequence-verifiable-units](principles/sequence-verifiable-units.md) | What check can prove each migration step works before the next begins? | Start from a passing baseline and run the relevant check after each change. |
| [subtract-before-you-add](principles/subtract-before-you-add.md) | Which paths or checks does current usage no longer justify? | Confirm against requirements and usage, then remove dead paths and duplicate checks before adding features. |
| [test-behavior-not-implementation](principles/test-behavior-not-implementation.md) | What result or side effect can a caller observe? | Test through the public interface and confirm the test catches wrong behavior and survives a refactor. |
| [type-system-discipline](principles/type-system-discipline.md) | Which values could be swapped, malformed, or left unhandled? | Parse at boundaries, give distinct meanings distinct types, derive types from schemas, and handle every variant. |

## Worked example

A monitoring agent recommends a GitOps fix. The collector binds the scan to a target, control and observation time. The model can recommend review. A separate routine validates the proposed change, reruns the control and saves a local patch. Test missing evidence, an existing exception, a changed base revision, duplicate scans and an interrupted publication. A scan passing on the patch establishes the manifest result. Runtime compatibility needs separate evidence.

## Source

Each principle name links to its complete local text from cursor/plugins, pstack revision `0a7e681e52d45436846fd182ca728e7d5b5f7435`. The original metadata is retained. The link to the separate benchmark checklist is shown as plain text. [MIT license and attribution](principles/LICENSE).
