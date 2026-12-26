"""pytest-compatible tests wrapping the tools' self-tests."""
import os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def run(*args):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr

def test_validate(): run("scripts/validate.py")
def test_size(): run("tools/suture_size.py", "--self-test")
def test_select(): run("tools/select_suture.py", "--self-test")
def test_test_data(): run("tools/test_data.py", "--self-test")
