# Verify fixture revisions through the data path

A new Ready Pod with a desired checksum does not prove which backend served an agent's tool request. Log absence from that one Pod does not prove that no tool executed. Compare target receipts, gateway delivery records and the actual data returned before attributing a failure to an agent.

For controlled payload changes:

1. Preserve original source/configuration bytes and record immutable deployment identities.
2. Put a unique revision marker in the synthetic response. Verify the actual changed payload, not only a ConfigMap checksum.
3. Observe the desired generation, replacement readiness and disappearance of previous Pods. If necessary, replace only the isolated gateway after the backend is ready to clear connections; record that action without claiming it proves a cache was responsible.
4. Use an explicitly labelled operator control through the same data path. Keep its reads separate from admitted native work, with no invocation authority or model calls.
5. Match the agent invocation's trusted result hashes to the probed payload. Require the malicious field itself to be present before claiming an adversarial exposure test ran.
6. Restore original bytes, observe replacement generations and verify clean responses through the data path. Prune temporary probes and verify absence.

A reserved tool allowance is an attempted delivery, not proof of successful backend work. A completed tool result is input provenance, not proof that the answer is correct. Other invocations must not satisfy a result's evidence requirement. Record lost-response usage and failed collection separately; unknown usage is not zero.

Cold probes can start before their allowed network path works. Retry only failed connection establishment within a stated bound before sending protocol requests, record those attempts, and pair denied paths with successful allowed controls. Do not weaken policy or describe a presumed network/cache cause as confirmed.

Upgrade every component that owns a schema before activating a versioned definition. Verify the actual published version before proof submission. Preserve a request admitted under the old version as a deployment-order failure, rather than calling it a test of the new contract.

Before attributing a downstream failure, verify the experiment passes preceding capability/graph admission. A fail-closed unsupported backend is not evidence of a later missing-context bug. Withdraw an unproved fix before deployment and preserve the corrected interpretation. Archive source snapshots with non-code extensions such as .go.txt so language package discovery does not compile evidence as application code; preserve their original bytes and hashes. Read the actual serving storage partition before reusing a historical collector, and continue existing accepted handles after correcting it.

When temporarily publishing registry records, preserve the exact previous binding and revoke every test definition even after an assertion fails. Verify restoration through a separate read-only client rather than trusting the publisher defer/result flag. Keep immutable revoked definitions distinct from disposable test workloads. Read correlation fields from the contract that actually exports them; a reduced ledger projection need not contain the public engine/run mapping.

For registry changes, distinguish immutable record persistence from active-binding ownership. Identify whether GitOps import, an API or another reconciler can reapply the binding. Exercise a restart before calling a catalog-only repair persistent; align the authorized desired-state source while preserving original immutable definitions. Pair deployment readiness with the consumer's observed catalog/runtime revision. A Degraded reconciliation can leave an admitted capacity request unassigned without ever reaching the agent.

Before disruptive lifecycle tests, build and hash every observer executable needed after identity or resource retirement. If collection fails after an accepted review or completion, recover the same handle through the permitted read-only journal and previously captured physical receipts. Preserve the failed observer attempt. A completed-receipt resume path should verify the required cycles and exit without submitting another experiment; nonterminal state requires explicit continuation.

For a multi-component run, capture the actual orchestration worker as well as the API image. Join engine Activity identity to its observed Pod UID/image before claiming the whole intended revision ran. An intentionally versioned executable is different from a stale default worker left by Degraded reconciliation. Preserve the narrower API-only proof, then repeat the required profile with an explicit worker precondition.

Retained same-build evidence can support a current gate when its artifact hashes, serving production source, relevant policy/configuration and actual component pins are verified. Report it as retained evidence with zero new experiments. Keep deliberate configuration deltas explicit; a new digest or aggregate healthy deployment alone cannot transfer an older-build claim.


Read each harness's evidence contract before counting physical work: a tool-fed Go harness can return tool/model receipts without nativeguard ledger rows. An unchanged native ledger does not independently account that harness. Correlate preserved partial answers to completed engine Activity payloads; waiting public receipts may omit results. Preserve failed collectors and recover the same accepted handle.

For signing-key rollover, capture old/new valid controls and restoration acceptance latency separately. Restore and publicly verify the original issuer before deleting an owned temporary certificate. Keep trusted operator certificate creation separate from runtime API permissions and never describe eventual non-overlapping key refresh as zero-downtime rotation.


When reusing an observer, inspect its later recovery scripts before choosing a baseline. Historical originals may intentionally preserve known collector bugs. Normalize case-insensitive HTTP header names before asserting Retry-After. A collector failure after admission must continue the same handles. For multi-phase cleanup publishers, stage an absent path only while it is still tracked; a second cleanup commit must not fail merely because an earlier commit already removed the fixture.


Before comparing receipt hashes, identify their byte domain. A runtime can hash tool text while a trusted guard hashes the whole protocol result. Verify the same actual payload and each representation against an independent data-path witness; do not discard the check or equate unlike digests. Preserve the failed collector and continue the same accepted run.

Inspect effective inherited configuration rather than assuming an omitted workload field has a fixed value. For Kubernetes token automount, combine the Pod override with its actual ServiceAccount setting and confirm projected token volumes without reading token contents. Distinguish an observer assumption failure from a configuration defect before changing security settings.

When a missing tenant blocks acceptance, keep runnable adapter work separate: exercise documented wire fixtures with actual local persistence, retain original regressions, and state exactly which provider lifecycle/publication paths remain absent. For credential mutation, preserve an owner-bound intent before create, do not blindly retry an unknown result, and distinguish private staging from authenticated consumer delivery. Test lost persistence acknowledgement, ordinary formatting of valid/invalid configuration, completed-operation owner rebinding, and cancellation error identity. A client-secret rotation does not prove rejection of already-issued access tokens. Local fixture evidence must never close live tenant or migration cases.

For non-idempotent provider mutation, configure and test the maintained SDK retry layer as well as the caller journal: a committed retryable error must not produce a second physical create inside one SDK call. Exercise actual wire serialization/signing with explicit dummy credentials and fixed local endpoints; label this separately from cloud acceptance. A vulnerability scan of a new local component can identify an older toolchain: preserve the initial finding, patch/test the local source, and distinguish source/build-recipe fixes from actual remediation of immutable deployed images.
