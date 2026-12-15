---
name: poc
description: Build and exercise an end-to-end proof of concept, then produce an evidence-backed findings report and decision agenda. Use for a technical proof-out with real integrations, failure testing and a retain-or-discard review.
---

# Proof of concept

A PoC answers whether a proposed system works across its important boundaries. Deliver executable evidence and a reviewable findings report; a rendered diagram, green unit test or successful final response alone is not proof of the whole path.

## Frame the experiment

Recover the user's intended scenario, accepted decisions, constraints and existing evidence. Define an acceptance matrix before building: claim, test, required integration, expected observation and evidence location. Keep temporary choices separate from accepted architecture. If the user is unavailable, select reasonable bounded defaults inside the authorized scope and record their consequences.

When the user names an issue tracker as the source of truth, read its scope and acceptance criteria before selecting work. Keep the local evidence ledger subordinate to those records and update the existing issues with measured outcomes. State the completion target explicitly; a plan or a successful slice is not completion of unexecuted required cases.

Identify repository ownership and publication constraints. Keep experimental code visibly isolated and uncommitted when requested. Treat permission to commit deployment manifests separately from permission to retain application code. Follow the environment's deployment convention; local execution against an existing cluster is different from deploying a new controller. Preserve unrelated work.

## Build the path

Implement the smallest complete scenario that exercises the proposed contracts, including identity, configuration resolution, execution and result retrieval where relevant. Reuse native integrations. Make provider-specific details visible at adapters, and identify any provider assumptions that leak into public contracts.

Use real dependencies for claims about integration. Use explicit fixtures for deterministic failures and contract tests. Record which mode produced each result; a fixture never silently substitutes for a failed live test. When credentials or a service are unavailable, continue independent work and identify the exact blocked claim.

## Prove the behavior

Do not call a successful vertical slice a complete platform proof. Map every requested stage to live, fixture, render-only, blocked or untested evidence before stating completion.

For cancellation, record public workflow closure and downstream termination separately. A completed cancellation API response is not proof that a native task, model call or Kubernetes Job stopped. Retain remote identifiers and observe finite cleanup or explicit uncertainty.

Test both outcomes and boundaries. Select cases relevant to the claim: invalid identity/scope, duplicate submission, changed input under the same key, capacity bounds, interrupted execution, lost acknowledgments, persistence/restart, cancellation and inaccessible downstream services. Inspect engine/server history or durable state where a final answer could conceal repeated work. For denial tests, establish a valid protocol session and successful allowed control first; a malformed-request error is not authorization evidence.

For MCP boundaries, verify initialization/discovery and actual tool execution separately. Startup may lack invocation identity. Prove scoped context reaches a real tool call, then test invalid authority using that working protocol session. When a server creates an upstream client, exercise supported protocol versions and preserve cancellation without leaking server-session metadata into client negotiation.

For agent workflows, verify the returned conclusions against recorded tool or deterministic-step evidence. A completed engine run proves execution, not a correct answer. Unsupported claims, absent tool calls, or requests for facts the scenario should supply remain failed semantic checks. Keep diagnostic text separate from a typed, validated action proposal.

Inspect failure semantics across protocol adapters: a bridge may flatten a failed native task into ordinary text while returning transport success. Exercise a real downstream denial and verify the public workflow fails without an answer. Label any text-envelope compatibility check separately from preservation of authoritative task state.

When testing workflow strategies or dynamic plans, compare the recorded invocation graph with the declared contract. Verify that authorization and retry budgets understand every executable step kind, and test an out-of-scope plan before claiming bounded delegation. A strategy label alone is not execution evidence.

For strategy comparisons, hold the downstream task, approved bindings and result criteria constant; report sample sizes and actual token usage. An initial queued response is not proof of overload: observe the concurrency limit with additional accepted work awaiting execution. Separate controller/allocation delay from inference duration and shared resource snapshots from per-request costs.

For interruption experiments, state whether the fault happened before dependencies ran, after real work but before its reply, or after durable completion. Preserve CLI/startup failures and verify the corrected deployed artifact before counting an experiment as executed.

A pre-header observation does not guarantee that a process dies before a fast reply wins the race. Verify actual retry/closure in engine history. When needed, use a finite transport hold after a real upstream response, recording its usage independently before dropping the caller. Preserve guard-side unknown usage rather than converting it to zero or silently overwriting it with a fixture receipt. Distinguish worker readiness from reclaim of a pending Activity; inspect heartbeat and start-to-close settings. Normalize null diagnostic maps only as unsettled observations, never as proof of zero downstream work. After a collector failure, continue the same accepted handle and restore temporary routes only after public and downstream closure.

For nested agent calls, require the child result and final answer to correlate to the same parent invocation. A child completion followed by a different parent retry is not successful aggregation. Exercise actual nested deadlines, retain children that continue after caller timeouts, and distinguish a short replay-control task from repeating the original investigation.

For invocation-lifetime fences, test reuse after the call returns while the workflow remains active and the original capability is unexpired. Correlate the exact denial reason with durable closure markers and unchanged admission counters. Distinguish new-admission rejection from termination of already-running work, and record crash-before-cleanup separately.

When proving budgets, distinguish admitted invocation claims from physical downstream work and from model/token/tool consumption. Use a real admitted run as the control, record concurrent winners and duplicate/exhaustion responses, and independently count actual downstream completions. Counter-only probes must never be described as additional agent executions.

For context or resource entitlements, distinguish application grants from the subset selected by a run. Prove a granted-but-unselected resource is denied between successful allowed calls, with unchanged counters and no downstream delivery. Test omission versus explicit empty selection through the real request fingerprint. When enriching prompts at an adapter, preserve the caller correlation contract and record the effective prompt separately; exercise the deployed worker-to-adapter boundary so a context change cannot silently trigger duplicate inference.

When measuring model usage, preserve reservation allowance separately from provider-reported consumption. Correlate every receipt to its physical request and invocation, including failed attempts. Missing or interrupted usage is unknown, not zero; cancellation and a plausible answer are not evidence of completed billing or required tool use.

Do not equate the number of Activity-start events with physical downstream attempts when a history exposes a retry counter. Correlate that counter with target receipts. For deliberate post-inference response faults, retain provider usage that never reached the successful answer list, and distinguish it from returned results and independent GPU/billing measurement.

For code-authored artifact workflows, verify the actual worker image against the pinned executable, and compare the actual validator Pod termination message with the public receipt. Pair artifact-owner access with a foreign denial. After replacement, preserve artifact hashes, source and Job UIDs, snapshot/engine mapping and Activity counts; a new healthy Pod alone does not establish durable replay.

Measure elapsed time, attempts, concurrency and resource use where available. Distinguish measured efficiency from hypotheses. Record component versions, commands, run identifiers, outcomes and scoped deployment changes. Keep credentials and sensitive payloads outside evidence and source control. When auditing deliverables, discover newly named private credential files rather than relying only on older filename prefixes. Use synthetic credentials to regression-test detection and report the actual comparison scope; never seed real credentials into public evidence to test the scanner.

For retries and event delivery, count physical attempts separately from logical effects. Preserve an initial failure even when later runs pass; a passing rerun does not establish the original failure's cause. Measure inference spent on failed attempts when evaluating retry policy.

When recovery depends on an internal authorization service, exercise its outage during real execution. Distinguish policy denial from verification unavailability. Check nested connection, HTTP and operation deadlines together. Retry the same one-time authority only when evidence establishes that delivery never occurred; do not replay an uncertain consumed claim just to obtain a green test.

When proving scaling, record declared slots, actual replica counts, assigned instance identities and invocation intervals. A Service routing two requests is not proof of two free slots. Identify artificial latency used to expose overlap and do not present it as an inference benchmark. Verify both one-slot replica growth and safe multi-slot reuse where the design promises them.

Distinguish API or adapter intervals that include capacity waiting from physical runtime execution intervals. A successful cold-scale request can still reuse a freed original slot before a new instance becomes ready. Do not infer simultaneous work from overlapping request envelopes. Preserve that failed placement assertion, then use an explicitly labelled finite response hold after real upstream completion when sustained demand is needed to prove distinct-instance routing. Join signed lease coordinates to returned instance/slot receipts, and verify that intermediary workers preserve the timing fields through serialization.

When retained evidence fills the test store, measure logical and physical limits before admitting more work. Preserve existing records and verified backups; do not silently shorten retention or restore an old snapshot over new admissions. If a temporary encoding/schema extension buys experiment headroom, prove old-format reads, corruption/size bounds, native CAS behavior, reopen, diagnostic-reader compatibility and rollback limitations. Keep this extension separate from the production storage decision.

For changed fixtures, prove the actual payload revision through the data path and match it to the invocation's trusted result receipts. Replacement-Pod-only logs are insufficient. Use [the fixture revision procedure](references/fixture-revisions.md), including exact restoration and separate operator controls.

For transport recovery proofs, identify each run's actual backend before collecting history. A quick local execution has no Temporal history. Preserve accepted run IDs across collector corrections, and distinguish disabling an API adapter from stopping the underlying engine. Exercise terminal, partial and artifact reads during the outage, then verify the same run mapping and unchanged Activity scheduling after recovery.

For restart tests, record the old instance identity, verify the desired revision is actually observed, wait for the replacement's readiness, then inspect durable state. A successful rollout command can observe the previous generation if GitOps has not reconciled yet. PVCs and persistence flags alone do not prove persistence. Preserve the original failure and distinguish recovery during rollout from the completed restart verdict.

For uninstall/drain proofs, test the deployment controller's actual prune policy, not only a finalizer in isolation. Fence new admissions atomically with the outstanding-run count, preserve capacity for later steps of accepted workflows, and observe removal of owned descendants and external registrations. Check whether configuration is loaded only at startup before claiming a worker replacement; retain every required controller restart in the evidence.

A resource reported Pruned can remain pending foreground deletion while its controller recreates children. Compare child UIDs and creation times, observe the parent's controller-reported deletion status, and inspect pinned reconciliation code before asserting a cause. Record a pruning-convention workaround separately from an upstream fix, then run a fresh complete lifecycle to verify the normal path. Do not remove finalizers or read protected objects merely to make cleanup look green.

When testing external scaling ownership, verify the upstream replica field is actually omitted, actual replica counts survive template reconciliation, replacement instance identities are observed, and field ownership matches the intended scaler. Ready/status observations can race a rollout; wait for both expected instance identities and record them. Keep this infrastructure proof separate from actual request placement, overlap and context isolation.

When network policy selects workloads by labels, test whether an untrusted workload creator can remove those labels or add labels that grant another role. A passing connectivity matrix does not establish that admission protects its selectors. Test the valid control and forbidden specifications with the actual caller identity; preserve exact policy errors rather than assuming one HTTP denial code.

For cold-start isolation, prewarm the exact pinned probe image with a no-network command, then attempt forbidden routes before health checks, discovery, interpreter initialization or other warmup. Preserve actual monotonic times rather than treating scheduled epochs as measurements. Test Service and Pod addresses, including the final upstream worker. Require denied paths from first execution and independently valid allowed controls; an accidentally forbidden control invalidates the test. Distinguish delayed source enforcement from established destination controls, and test newly created backends separately. Preserve registry-pull/setup failures without counting them as network denials.

When testing identity lifecycle, include dependent gateway startup after registration removal. A deleted provider can leave stale verification-key configuration that prevents another deployment from becoming ready. Verify the serving configuration revision and both enabled and restored-disabled authentication modes.

After retirement, recreate the same application/environment and test the previous unexpired JWT and previous client credential against the new registration. An issuer, audience or subject may be reused. A temporary denial while the registration is absent does not prove revocation across recreation. Use a valid new-generation control and record which boundary rejects the old authority.

Automate a bounded lifecycle sequence when credential lifetime is part of the assertion. Record remaining lifetime at the actual comparison, not only at setup. An expired-token observer is a failed test window, even if the request is denied; preserve it and use a fresh controlled lifetime rather than silently attributing expiry to revocation. During drain tests, capture completed Activity outputs and actual Job/Pod receipts before scope garbage collection. Keep the workflow explicitly nonterminal at its wait, then join those observations to the later final response.

For readiness and authentication probes, verify the response contract and redirect destination as well as HTTP status. A browser login page reached through a redirect can return200 without proving that the intended API or serving configuration was observed.

For shared agent persistence, test workload identity and per-invocation record ownership separately. A valid Pod token does not authorize every session. Pair a real workflow control with two-owner create/read/overwrite probes against the actual persistence service. Restrict unproved API surfaces, and inspect whether delegated context appears in database owner fields or logs before publishing evidence.

For credential delivery, retain the verified client and registration generation through authentication; an application/environment pair alone can lose the retirement boundary. Bind acknowledgement to operator-owned target metadata and the exact operation/reference. Exercise concurrent duplicate receipts and journal unavailability through the authenticated HTTP path. Distinguish consumer acknowledgement from proof that a new secret was installed or used; separately label live identity verification and fixture-only secret mutation.

When a credential starts returning an authorization-looking error, distinguish expiry or invalidity from missing permissions using the provider's normal self/identity endpoint and existing bootstrap metadata. Repair within the approved identity and permission scope; record renewal and expiry ownership as an operational requirement. Never describe permission removal without evidence.

For optimistic storage retries, keep the caller's expected record revision immutable between attempts. Exercise both an unrelated partition write and a concurrent update to the same record through the actual adapter. A direct stale-version test alone can miss a callback that accidentally changes its expected version and overwrites newer state.

When an integration fixture narrows registry eligibility, preserve unrelated dependencies needed by the application's configured reconciliation. Distinguish an outdated test pool from a policy bypass. Correlate capacity allocation and invocation authorization with public phase timing; fixing an independently reproduced bug does not establish that it caused a separate timeout. Retain accepted calls that finish after the proof client fails.

When a shared tool fixture gains resource selectors or other authority-sensitive arguments, retest every legacy route that can reach it. A guarded new route does not protect an older unguarded route to the same backend. If routes are isolated, pair successful tool delivery with alternate Service/Pod connectivity denials, and distinguish guard-labelled network probes from real scoped invocation through the guard.

For directed runtime placement, distinguish validating a signed assignment before delivery from checking the returned instance after work. If addresses can be reused, require the approved runtime to reject a mismatched expected instance before slots, tools or models are consumed. Treat this as delivery fencing, not authentication or hostile-runtime attestation. Pair local regression tests with a real in-flight claim, record that authority remains open/unexpired during negative probes, and independently verify final downstream counts. Explicitly distinguish simulated stale identity from actual address reassignment.

When deriving an invocation capability for a live probe, verify both its signature and the producer's exact resolver key. A signed raw call ID can be valid cryptographically yet fail to resolve an admitted application/environment/run/call composite. Check the resolver digest before sending probes; an open durable claim alone does not establish that the supplied token names it. Preserve and correct earlier stronger claims if this join fails.

For workflow retries, distinguish history event count from execution-attempt count. A server can record the final started attempt after intermediate retries without one started event per physical call. Join scheduled Activity identity, final attempt and independent invocation/delivery records. Continue the same accepted handles after a collector assertion error; do not resubmit an experiment to make its expected event count pass.

For layered queues, distinguish public workflow admission from later physical runtime capacity. Record where a retryable rejection occurs, and prove pending expiry cannot restart its deadline through an automatic retry. Use the authoritative creation time and preserve the signed terminal decision, downstream zero-work evidence and later peer progress. A finite response hold exposes scheduling; it is not a latency benchmark.

For finite operator probes that reuse a serving network-role label, ensure they cannot accidentally join that role's Ready Service endpoints. Keep private operator authority isolated, avoid store mutations where read-only observation suffices, and prune the observer through the deployment convention after preserving its evidence. Missing pull-secret setup is a failed setup, never a tested denial.

For resource retirement, distinguish transient execution objects from retained results, idempotency receipts and artifacts. Prove that active durable waits preserve resources beyond the test TTL, one consumer's cleanup preserves another, and repeat cycles return new successful-run resources to baseline while duplicate lookup still resolves the same run. Record old unmarked evidence and held failures separately; successful TTL cleanup is not a bound on indefinite failure growth. Whole-workflow terminal status must not stand in for per-operation quiescence, especially for optional or compensated steps. For saturation and hard-ceiling proofs, use the [resource-bound experiment procedure](references/resource-bounds.md).

Keep lifecycle markers on their intended owner objects. Copying owner labels onto a Pod template can violate an admission allowlist or alter network selection. Preserve the denial, fix the label propagation and retest without relaxing the security policy merely to admit new metadata. Capture physical receipts before cleanup; if an observer stops and objects disappear, retain that evidence gap rather than reconstructing an uncaptured original object.

When authorizing retirement, join the exact completed provider operation to the run, step, source UID and current provider UID. Whole-workflow success can coexist with optional or compensated failures; failed/cancelled workflows can contain completed steps. Test missing/foreign/ambiguous receipts and provider replacement before treating terminal status as cleanup permission. Unexpected children must remain guarded even for resource kinds that normally have none.

For partial results, durable waits, cancellation or result/key expiry, use the [durable-result procedure](references/durable-results.md). A public waiting receipt may omit completed outputs; operator engine-history visibility is not a consumer API capability. Preserve the same accepted handle across collector corrections, and verify failed/cancelled terminal events directly rather than relabelling them successful.

Fix failures within the experiment's scope and preserve the discovery and regression check. Do not expand an unsuccessful experiment into an unrelated upgrade or production redesign. If a boundary cannot be proven safely, mark it blocked or untested and explain what would establish it.

## Deliver and retain deliberately

Use [the findings structure](references/findings.md) for the review artifact. Every acceptance item ends with a supported pass, fail, blocked or untested outcome. Separate the prototype's demonstrated behavior from the proposed product's readiness.

Inventory created processes, ports, credentials, database files, cluster resources and Git changes. Stop disposable test workloads; preserve a runnable demonstration only when useful and authorized, with restart/cleanup instructions and no unexpected public exposure. Do not delete existing shared resources during cleanup.

When the requested endpoint is a findings review, prepare an agenda that turns evidence into implementation decisions. Keep provisional PoC choices separate from accepted ADRs and leave implementation planning for that review.

Recommend specific code worth retaining, code to rewrite, and experiments to discard. Identify needed ADRs as proposed decisions with alternatives and evidence, not accepted decisions. Honor the user's commit policy; storing a report does not imply permission to commit the prototype.
