#!/usr/bin/env python3
"""Governed Loop — runnable 60-second demo.

Runs one governed task against a toy repo and prints the receipt trail.
This demonstrates the LOOP (gates, ledger, human hinge), not the agent:
the agent step is a deterministic stub you swap for a real model adapter.

Usage:
  python3 loop.py run            # run the demo task once
  python3 loop.py ledger         # show the append-only ledger
  python3 loop.py break-and-run  # show a gate BLOCKING a bad change
No dependencies beyond Python 3.8+ stdlib.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEMO_REPO = HERE / "demo-repo"
LEDGER = HERE / "ledger.jsonl"

# --- the toy repo (created fresh on first run) -------------------------------

BUGGY_CALC = '''def add(a, b):
    return a - b  # BUG: subtraction, seeded on purpose

def mul(a, b):
    return a * b
'''

FIXED_CALC = '''def add(a, b):
    return a + b

def mul(a, b):
    return a * b
'''

BROKEN_CALC = '''def add(a, b):
    return a + b

def mul(a, b):
    return a * b + 1  # BUG: off-by-one smuggled past a naive diff
'''

TESTS = '''import unittest
from calc import add, mul

class T(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
    def test_mul(self):
        self.assertEqual(mul(2, 3), 6)

if __name__ == "__main__":
    unittest.main()
'''

# --- L1: mechanical gates (pre-execution, in code) ----------------------------

def gate_tests(workdir: Path) -> dict:
    """Executed verification: run the referenced code, don't read prose."""
    r = subprocess.run([sys.executable, "-m", "unittest", "-v"],
                       cwd=workdir, capture_output=True, text=True, timeout=60)
    ok = r.returncode == 0
    return {"gate": "executed-verification (unittest)", "pass": ok,
            "detail": r.stderr.strip().splitlines()[-1] if r.stderr else ""}

def gate_diff_scope(workdir: Path, allowed: set) -> dict:
    """Scope discipline: the change may only touch declared files."""
    changed = {p.name for p in workdir.glob("*.py")}
    bad = changed - allowed
    return {"gate": "diff-scope", "pass": not bad,
            "detail": f"files outside scope: {sorted(bad)}" if bad else "in scope"}

# --- the agent step (stub) ----------------------------------------------------

def stub_agent(workdir: Path, task: str) -> str:
    """Deterministic patcher standing in for a model. Swap me for your adapter
    (OpenAI-compatible endpoint / Ollama). The loop does not care who wrote
    the change - only whether it survives the gates."""
    if task == "fix-add":
        (workdir / "calc.py").write_text(FIXED_CALC)
        return "stub patch: add() now adds"
    if task == "smuggle":
        (workdir / "calc.py").write_text(BROKEN_CALC)
        (workdir / "extra_notes.py").write_text("# side quest file\n")
        return "stub patch: claims fixed; actually smuggled extra files"
    raise ValueError(task)

# --- the ledger (L4: append-only) ---------------------------------------------

def ledger_append(entry: dict) -> None:
    entry["ts"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with LEDGER.open("a") as f:
        f.write(json.dumps(entry) + "\n")

def ledger_print() -> None:
    if not LEDGER.exists():
        print("ledger empty"); return
    for line in LEDGER.read_text().splitlines():
        e = json.loads(line)
        print(f"{e['ts']}  task={e['task']:<10} verdict={e['verdict']:<7} "
              f"gates={[g['gate'] for g in e['gates']]}")

# --- the loop ------------------------------------------------------------------

def run(task: str) -> int:
    workdir = DEMO_REPO if DEMO_REPO.exists() else tempfile.mkdtemp(prefix="gloop-demo-")
    workdir = Path(workdir)
    # reset the toy repo to seeded state every run (idempotent demo)
    (workdir / "calc.py").write_text(BUGGY_CALC)
    (workdir / "test_calc.py").write_text(TESTS)
    stray = workdir / "extra_notes.py"
    if stray.exists():
        stray.unlink()

    print(f"== task: {task}")
    patch_note = stub_agent(workdir, task)
    print(f"[agent]  {patch_note}   (stub — swap for your model adapter)")

    gates = [gate_tests(workdir), gate_diff_scope(workdir, allowed={"calc.py", "test_calc.py"})]
    for g in gates:
        print(f"[gate]   {g['gate']:<28} {'PASS' if g['pass'] else 'BLOCK'}  {g['detail']}")

    verdict = "ACCEPT" if all(g["pass"] for g in gates) else "BLOCK"
    ledger_append({"task": task, "verdict": verdict, "gates": gates})

    if verdict == "ACCEPT":
        print("[hinge]  gates green -> artifact staged for HUMAN review.")
        print("         In production this is where the L5 human hinge sits:")
        print("         you (or the senior dev) merge, or bounce it back and")
        print("         the failure becomes taxonomy rule #N. Nothing auto-merges.")
    else:
        print("[hinge]  BLOCKED pre-submission. The failure class gets a numbered")
        print("         taxonomy rule and a gate, so this class is paid once.")
        print("         (Note what did NOT happen: no PR, no CI run, no human time.)")
    print(f"[ledger] appended. See: python3 loop.py ledger")
    return 0

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["run", "break-and-run", "ledger"],
                    help="run: normal governed task | break-and-run: watch the gates block a bad change | ledger: show the ledger")
    a = ap.parse_args()
    if a.cmd == "ledger":
        ledger_print(); return 0
    return run("fix-add" if a.cmd == "run" else "smuggle")

if __name__ == "__main__":
    sys.exit(main())
