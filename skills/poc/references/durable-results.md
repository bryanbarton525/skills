# Durable results, cancellation and retention

Use this procedure when proving partial-result visibility, durable waits, cancellation, or configurable result/key expiry.

## Locate completed work before asserting on a receipt

1. Save the accepted run ID and request fingerprint before checking progress.
2. Inspect the public nonterminal response contract. A waiting workflow can have completed agent Activities while its public receipt has no result body. Do not synthesize a public partial result from engine data.
3. For an operator proof, query the actual engine history. Join Activity completion to its scheduled ID, operation type and admitted snapshot; decode only completed outputs. Keep failed or uncertain attempts separate. Distinguish reading history from replaying workflow code or invoking an agent again.
4. Compare those recorded outputs before and after the fault or wait. Verify actual scheduled operations and execution attempts, not only event-array lengths. A single physical event can report a later retry attempt.
5. Report whether an ordinary application can retrieve partial outputs without engine administration access. Operator visibility does not establish that consumer capability.

Completion: accepted identity, snapshot/engine mapping and actual completed outputs are joined; missing public fields and unknown remote work remain explicit.

## Exercise retention without erasing normal evidence

Use fresh isolated partitions and record the original platform configuration. For every required backend:

1. Configure short but distinct details and request-key TTLs; keep the existing evidence partition on its original durations.
2. Complete real work into a durable wait, then hold it active beyond both test TTLs. Read and duplicate the same request; active details and request mapping must survive.
3. Finish that original run and preserve its result and actual terminal timestamp. Capture provider/Job receipts before any independent cleanup policy can remove them.
4. After details expiry and before key expiry, retrieve an explicit expired-result receipt. An exact retry must resolve the same ID without executing again; conflicting input must remain a conflict.
5. After key expiry, inspect the declared absence/tombstone behavior. Submit after expiry only when the experiment explicitly evaluates that replay policy; do not assume protection beyond the retained key window.
6. Verify history contains no additional execution from retained-key retries. Restore the original configuration and observe its actual serving revision before switching profiles.

Verify normal defaults against the pinned serving source and effective arguments. Keep logical API expiry, physical database erasure, execution-resource retirement and workflow-engine history retention distinct.

Completion: all required backend variants pass, original configuration is observed, and normal retained evidence remains intact. An accelerated clock unit test alone is not a live retention proof.

## Observe cancellation without implying remote abort

Exercise queued, dispatching, running, waiting and terminal phases required by the plan. Separate public cancellation intent, engine terminal state, provider completion, authority closure and resource quiescence.

A finite hold after a real upstream response can expose a deterministic cancellation window. Record actual upstream work and artificial hold duration independently. A closed caller connection does not prove GPU abort or avoided cost. Preserve unknown authoritative usage even when a separate proxy receipt observes upstream tokens. A running finite Job may finish after public cancellation; record its actual terminal state and deadline instead of labelling it immediately stopped.

Restore temporary routes only after the accepted run and required downstream accounting close. A terminal public status alone is insufficient cleanup permission for uncertain remote work.

## Recover a failed observer on the same handle

Preserve the failed source/binary hashes, receipt and log before correcting the collector. Validate its parser against the actual wire data: omitted versus null fields, serialized history IDs, and punctuation or end-of-line boundaries can invalidate assertions.

Resume the same accepted ID when the underlying run remains suitable. Record zero new admissions separately from exact-key duplicate checks. If the intended fault window was missed, retain that run as a failed control; a fresh controlled retest must have a distinct identity and evidence link. Do not change the acceptance condition merely to obtain a pass.
