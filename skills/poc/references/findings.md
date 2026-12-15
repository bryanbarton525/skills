# Findings review

Scale the report to the experiment. Link raw evidence and runnable artifacts rather than repeating all logs.

Keep a resumed proof tied to its original admission key and saved remote identifiers. Before resending a human-review signal, read the run's current state; a lost acknowledgement may follow successful completion. Preserve collector failures separately from system failures. Authorization assertions should accept the provider's documented denial range while retaining the exact observed status, rather than demand one arbitrary HTTP code.

Reconcile aggregate acceptance status with every required variant. A successful drift repair does not complete a case that also requires invalid-reference and unavailable-dependency readiness. Observe the actual fault, restore the approved configuration to Ready, and verify scoped cleanup before promoting that case.

Keep the primary scenario's participant count and behavior when repeating it across providers. A passing single-agent run does not replace a required investigator/reviewer run. If a reviewer is rejected for absent evidence, inspect per-invocation reservations, successful deliveries and reported model usage; distinguish no calls from failed delivery. Retain prior answers and inference spent on rejected output.

When that primary scenario gains deterministic steps or real artifact validation, repeat those steps across providers too. Correlate every Activity result and the actual validator's input and receipt. A store-reopen pass, isolated same-provider logical restore, cross-provider migration and coordinated engine disaster recovery establish different claims; do not merge them. Reconcile acceptance status against the required variants while preserving older failed implementation variants by name.

For network tests, distinguish TCP connection success, HTTP delivery and successful protected work. Compare the actual workload's service account, network labels and node with an operator-created probe; a role-labelled Pod is not execution inside the original container. Capture transport errno, application-positive controls and actual elapsed timing before attributing an intermittent result to policy startup. A later denial does not explain an earlier reachable path. Avoid inference requests when nonmutating protocol observations can answer the immediate question.

Before publishing cloned fixtures, validate identities across the complete rendered resource set; renamed selectors alone do not prevent two templates from targeting the same object. Choose new registry versions against durable publication history, not only a restored Git bundle. Preserve a correctly rejected immutable collision instead of overwriting the old record.

When removal can collect artifacts immediately after completion, start independent receipt collection before releasing the final wait. Keep a missed observation distinct from a failed workload. Use a known existing discovery reference as a positive control when asserting retirement; absence after a failed or empty protocol setup is not proof.

For workflow input bugs, check that published step prompts and caller context survive role-specific branches. Validate corrections with a regression test and replay a captured pre-change history. Consult the SDK's versioning rules: changing Activity arguments differs from changing the command graph; do not add markers automatically. A corrected deterministic bug is not proof of the sole cause of a model's behavior.

Derive a proof Job's approved image-pull references and PVC/node constraints from the serving deployment. A container that never starts has not exercised its proof binary. Retain that deployment failure, remove terminal resources and use a distinct corrected execution; avoid expanding credential scope or publishing a private artifact just to make it pullable.

1. **Verdict and scope:** what works, what does not, and what was actually tested. Explicitly distinguish local processes, deployed components, fixtures and rendered-only resources.
2. **Reproduction:** entry command, prerequisites, addresses, identity setup, dependency versions and expected visible result. Reference secret locations without exposing contents.
3. **Acceptance matrix:** claim, mode/dependencies, test or run ID, observed result and evidence. For AI outputs, record semantic correctness separately from transport and workflow completion. Include negative and interruption cases, not only the happy path.
4. **Findings:** evidence, engineering consequence, correction if made, and remaining limitation. Document failure windows and uncertain external outcomes precisely.
5. **Security:** trust boundaries exercised, denied operations, bypass paths, credential handling, scope propagation and untested enforcement. A read-only fixture does not prove mutation authorization.
6. **Efficiency:** measured latency/attempts/concurrency and bottlenecks. Label optimization ideas and expected token/cost savings as hypotheses unless measured.
7. **Decisions needing ADRs:** decision, alternatives, recommended experiment or direction, supporting evidence, tradeoff and consequence. Keep implementation defaults separate from user acceptance.
8. **Retention assessment:** files/components worth keeping, scaffolding candidates, rewrites and disposable assets. State commit status explicitly.
9. **Blockers and next tests:** exact missing capability or evidence, impact and smallest follow-up that resolves it.
10. **Operational ledger:** resources/processes changed, deployment commits, remaining running components, expiry/retention and precise cleanup/reversal steps.

End with a short review agenda ordered by the decisions that unblock the most subsequent work. When implementation planning follows the review, identify which decisions establish scope, which artifacts may be retained, and which unresolved findings require follow-up experiments before estimates or implementation commitments. Do not report an untested requirement as complete merely because adjacent tests passed.


When a stage fails, stop dependent execution before later experiments mutate shared deployments. Reconcile already accepted work to terminal or explicitly unknown state before resuming; do not interpret missing prerequisite artifacts as independent integration failures. Exercise runner failure behavior with an actual failed command and a later mutation marker, including the original frozen runner when available. A CLI exit alone is not proof that child restoration finished.

Size observation windows against the engine's actual Activity/retry bounds and credential lifetime. Preserve an observer timeout separately from a later engine timeout or completion. Compare source-revision and event timestamps before attributing failure to a rollout. An isolated passing repetition does not establish the original timeout's cause, and an extra captured history is not another agent execution.


For hashed evidence, preserve the exact byte contract at each boundary. Parsing and reserializing JSON can change whitespace, escaping or key order while preserving values; compare raw bytes when available, or explicitly label reconstruction from the actual fixture serializer. Keep full protocol-envelope hashes distinct from embedded payload hashes. Correct the collector against the same accepted run rather than rerunning work to obtain matching hashes.

Choose proof helpers by their required observation capabilities as well as their image version. A successful byte-identical restore may omit the per-invocation receipts required for a stronger claim. Retain that narrower pass, verify the helper source/digest, and collect the missing evidence from the same terminal source without resubmitting its workflow.


For validator Jobs, prove that the mounted input derives from the actual recorded upstream result, not a constant fixture. Correlate exact Activity inputs, immutable source bytes/digest, owned Job arguments and the real Pod termination receipt. A successful process or a schema-valid receipt must not substitute a different proposal. Exercise changed-input collisions and lost-create acknowledgments separately.

When a registry changes logical versions, verify compatibility at management reconciliation as well as catalog resolution. Preserve rejected immutable definitions; publish a corrected version or runtime identity rather than weakening conflict detection. Apply required startup-config replacements, observe the desired revision, and label live probe-fixture mistakes separately from the policy behavior they failed to exercise.

For long acceptance runs, use an explicit resumable journal with configuration and manifest identity, passed-verdict hashes, a process-held lock, separate failed-attempt logs, and append-only stage extensions. Test the actual CLI failure/resume path with an execution counter. Never fill missing live case mappings from historical ledger passes. Record stage start/finish timestamps; filesystem times are only collection observations. Before retrying a failed integration stage, reconcile accepted requests and restoration, retain its original evidence, and inspect whether the selected harness fixture implements the recovery behavior under test.

Discover service routing before declaring an emulator unavailable. An obsolete scaled-down workload may coexist with a running replacement behind the same Service. Pair a signed supported-service control with the unsupported operation and retain response classification without credentials. Keep emulator edition/capability gaps separate from unfinished provider adapter code, and use an isolated instance for destructive persistence experiments against shared test infrastructure.

Before mutating a proxy configuration, inspect the actual serving container arguments and volume mounts. A legacy ConfigMap, init-container copy and matching Pod checksum can be unrelated to the generated file the proxy reads. Identify the operator-owned base and management-generated publication separately; change the correct owner input, observe the generated serving revision or response marker, and prove a successful authenticated request through that exact route. Preserve an unused-file false-readiness failure; do not weaken authentication to compensate for editing the wrong file.

For configurable agent behavior, separate configuration delivery from model adherence. Inspect the actual runtime instructions and immutable catalog digests, then check the returned behavior. Make default/override precedence explicit; prompt preferences are not deterministic policy. Preserve a semantically failed workflow result and usage even when its engine status is successful. Choose typed deterministic parameters for invariants rather than weakening the semantic assertion until a prompt passes.

A running receipt may deliberately omit its terminal result. Use documented phase/progress fields and independent engine history to prove completed steps; do not dereference a result merely because the workflow reached a wait. Before retrying a failed proof client, reconcile the original admitted execution, explicitly cancel bounded waiting fixtures when appropriate, and retain their histories. A corrected proof client is not a platform bug fix.

When observing Kubernetes resources, distinguish Deployment metadata labels from Pod-template labels. A selector that works for Pods can silently return no Deployments. Record actual owner, generation, image and effective configuration before deleting disposable resources. A zero-row observation is a collector gap, not evidence that no workload existed.

For lifecycle intent races, distinguish an observation update from an idempotent command. Reproduce a concurrent engine observation between authorization/read and command persistence before blaming the backend. A revision fence may correctly reject stale observations while an HTTP handler incorrectly surfaces the conflict as500. Preserve that failure; test an atomic intent mutation against both a newer nonterminal observation and concurrent terminal completion, including repeated commands. A client retry against the saved ID can recover cleanup but does not turn the original failed receipt into a passing test. Retest actual running downstream work after deploying the correction; a later terminal no-op cannot stand in for that lost window.

For registry promotion, hold an accepted workflow at a durable boundary while publishing new immutable versions/defaults. Prove old engine/snapshot bindings remain fixed, new identical-shape requests select the new default, and rollback affects later admissions. Distinguish logical definition changes using a compatible executable from arbitrary binary/SDK upgrade compatibility. Keep old runtime capacity available until the retained run finishes.

For target retries, correlate the actual Kubernetes Job UID and Pod receipt with engine retry attempts; count physical notifications separately from logical target mutations. An emulator's dummy credentials establish neither provider IAM nor production authorization. A destructive queue observer must checkpoint its drained receipts and refuse blind replay after a partial failure.


For capacity tests, distinguish total outstanding admission, active workflow, per-application/environment and per-harness slot/replica limits. Isolate a global-bound rejection with a caller still below its own scope bound, retain Retry-After, and repeat after an observed API replacement. Cancel queued fixtures before releasing active waits when their initial state matters. Do not assume a workflow has one Activity: derive its complete graph from the accepted snapshot and inspect retries separately.

For scale-down during durable waits, correlate actual replica changes and completed capacity markers with independent engine event times. Show the selected agents completed before scale-down and review signals arrived afterward; identify another application's Activity spanning the same interval. This proves workflow overlap and released slots, not simultaneous GPU work.

For emulator persistence gaps, reproduce on an isolated instance with the same pinned image, explicit persistence flags, retained volume and observed process replacement. Pair successful pre-restart API writes with post-restart reads. A verifier that stops at missing S3 state cannot establish whether later DynamoDB/SQS checks would pass; record that limit. Stop the disposable emulator without restarting a shared evidence store. Current edition documentation is context, not a version-matched substitute for the installed-image experiment.


For HA refusal controls, disable unrelated single-process components so the expected failure comes from the boundary being claimed. A local workflow journal's lock does not establish a run-store API ownership fence. Require the exact startup refusal alongside a ready positive control; a random CrashLoop or failed authentication is not a passing HA refusal. Test lock release across process termination, not merely two objects in one process.

For convergent dispatch, count Start attempts separately from workflow executions and physical Activities. Two APIs may deliberately lose successful Start acknowledgments; stable backend IDs can deduplicate those calls. Verify both replicas actually handle requests, replace both observed Pod identities, and compare the accepted snapshot, engine ID, Activity scheduling and Job receipt. Do not promote process replacement to node/database/control-plane availability.

Preserve concurrent admissions incrementally before later negative controls. If a CLI fails after accepting work, resume saved IDs and the same fingerprint/key instead of switching storage away from an active source. Give each provider a new isolated partition and keep original datasets/credentials untouched; read back native invocation/tool/model accounting independently after completion. Record binary provenance at its actual observation time rather than retroactively implying an admission-time hash.
