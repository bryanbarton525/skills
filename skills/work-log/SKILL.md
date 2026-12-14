---
name: work-log
description: Keep a local, evidence-backed decision log for multi-task engineering work, parallel agents, design reviews, and unattended runs. Use when asked to log work, resume a task, or provide an audit trail.
---

# Work log

Keep one append-only TSV per project and task. Use a user-specified path or a private file under `$HOME/.local/state/agent-work/<project>/<task>/decisions.tsv`. Read the latest rows before resuming. Record a start row on a new run that picks up an existing task, identifying the prior checkpoint. Keep logs local unless publication is authorized.

Use [the template](references/decision-log-template.tsv) and run [log.py](scripts/log.py) relative to this skill with Python 3 on POSIX. The helper supplies a UTC timestamp, serializes appends and protects spreadsheet cells. On other systems use the same header, single-line fields and a single writer. Quote formula-like cell prefixes with an apostrophe.

```sh
python3 scripts/log.py "$log" verify "Retried the same request" \
  "A lost reply could duplicate an order" "tests/replay_test.go" "One order after two calls"
```

- Begin with the intended outcome and a check that would show it. Log meaningful choices, delegated scopes and models, failed checks, changes of course, completed checks and unresolved gaps as they occur.
- Record public rationale and evidence pointers. Omit private deliberations, raw transcripts, secrets, user data and noisy command dumps. Treat evidence from another worker as a claim until checked.
- The lead owns the consolidated log. Workers return their changes, observations and limitations separately. Add a correction row pointing to the earlier entry when a result changes.
- At handoff, check the entries against this task's actual artifacts and command results. Distinguish simulated, live, blocked and untested outcomes. Link the log and state what remains.

Format inspired by [pstack's show-me-your-work](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/show-me-your-work).
