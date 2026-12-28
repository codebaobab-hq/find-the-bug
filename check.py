"""Checks that every pull request passes its own tests, hides a real bug, and has a working fix."""

import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent


def passes(folder, tests, target):
    run = subprocess.run(
        [sys.executable, "-m", "unittest", tests],
        cwd=folder, env={**os.environ, "TARGET": target}, capture_output=True, text=True,
    )
    # A crash while loading is not the bug we are looking for.
    if "Ran 0 tests" in run.stderr or "ImportError" in run.stderr:
        raise SystemExit(f"{folder.name}: {tests} did not run\n{run.stderr}")
    return run.returncode == 0


wrong = 0
for folder in sorted(ROOT.glob("[0-9][0-9]-*")):
    results = {
        "its own tests pass": passes(folder, "test_change", "change"),
        "the bug is real": not passes(folder, "test_bug", "change"),
        "the fix passes everything": passes(folder, "test_change", "fixed") and passes(folder, "test_bug", "fixed"),
    }
    failed = [name for name, good in results.items() if not good]
    wrong += bool(failed)
    print(f"{folder.name}: {'ok' if not failed else 'NOT TRUE: ' + ', '.join(failed)}")

sys.exit(1 if wrong else 0)
