#!/usr/bin/env python3
"""Minimal test runner (no pytest dependency)."""
import os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
cmds = [
    [sys.executable, "scripts/validate.py"],
    [sys.executable, "tools/suture_size.py", "--self-test"],
    [sys.executable, "tools/select_suture.py", "--self-test"],
    [sys.executable, "tools/test_data.py", "--self-test"],
]
for c in cmds:
    print("+", " ".join(c))
    r = subprocess.run(c, cwd=ROOT)
    if r.returncode != 0:
        print("FAILED:", c); sys.exit(1)
print("ALL TESTS PASSED")
