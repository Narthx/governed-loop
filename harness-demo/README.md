# Governed Loop — 60-second runnable demo

**What this is:** the loop, running. Not slides — a working governed task cycle
you can execute in one command with zero dependencies (Python 3.8+ stdlib only).

**What it demonstrates:** the parts that are *yours to adopt* — mechanical
pre-submission gates, executed verification (run the code, don't read the
prose), scope discipline, the append-only ledger, and the human hinge. The
agent step is a deterministic **stub**: the loop does not care who wrote the
change, only whether it survives the gates. Swap the stub for your model
adapter (OpenAI-compatible endpoint, Ollama, etc.) and this is the skeleton of
the real pipeline.

**What it is not:** the production harness. There is no model call, no PR
plumbing, no CI integration here — those are the venue-specific and
company-specific parts described in `EVALUATION.md` and
`docs/harness-review.md`. This is the smallest thing that makes the loop's
*shape* concrete.

## Run it

```
cd harness-demo

python3 loop.py run
# task: fix a seeded bug in a toy calculator repo
# gates run BEFORE any submission; green gates -> staged for human review

python3 loop.py break-and-run
# the "agent" claims success but smuggles an out-of-scope file and a
# defective change past a naive diff. Watch the gates BLOCK it
# pre-submission: no PR, no CI run, no human minutes burned.

python3 loop.py ledger
# the append-only ledger (L4): every attempt, verdict, and gate result
```

Expected shape of the second command:

```
[gate]   executed-verification (unittest) BLOCK  FAILED (failures=1)
[gate]   diff-scope                   BLOCK  files outside scope: ['extra_notes.py']
[hinge]  BLOCKED pre-submission. The failure class gets a numbered
         taxonomy rule and a gate, so this class is paid once.
```

## Map to the spec

| Demo component | Spec layer |
|---|---|
| `gate_tests()` — runs the test suite | L1b executed verification |
| `gate_diff_scope()` — declared-files-only | L1 mechanical gate |
| `stub_agent()` — pluggable change author | the thing being governed |
| `ledger_append()` — JSONL, no edits | L4 append-only ledger |
| the ACCEPT/BLOCK verdict handoff | L5 human hinge |

Cost note: the stub makes zero model calls, so the demo's settled cost is
$0.00 — the point is the loop's shape, and the shape is model-agnostic.
