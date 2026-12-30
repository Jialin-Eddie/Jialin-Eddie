"""Local sources only. Run from the profile root against two Gold trees and DocTranslate."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

BASE = "c28ad2efde685d46e3a40426ac47eb72b42ad006"
DOC = "3e9732c7dd3db8b98715cadf3b0ebce219fb3a78"
GOLD = "5149c94bab2b28ef9d81d726cf3d12117fdd03d5"


def revision(path):
    def git(*args):
        return subprocess.check_output(["git", "-C", path, *args], text=True).strip()
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("use clean checkouts")
    return git("rev-parse", "HEAD")


def gold(path):
    run = subprocess.run([sys.executable, "tools/gold_probe.py", "-v"],
                         env={**os.environ, "PYTHONPATH": str(Path(path).resolve() / "src"),
                              "PYTHONDONTWRITEBYTECODE": "1"},
                         capture_output=True, text=True, timeout=60)
    rows = re.findall(r"^(test_\w+) .*? \.\.\. (ok|FAIL|ERROR)$", run.stderr, re.M)
    if len(dict(rows)) != 9 or len(rows) != 9 or any(v == "ERROR" for _, v in rows):
        raise RuntimeError(run.stderr)
    if run.returncode != int(any(v == "FAIL" for _, v in rows)):
        raise RuntimeError(run.stderr)
    return dict(rows)


def measure(old, current, doc):
    a, b = gold(old), gold(current)
    if a.keys() != b.keys() or sum(v == "ok" for v in a.values()) != 2:
        raise ValueError("baseline changed")
    d = json.loads(subprocess.check_output(
        [sys.executable, "tools/document_probe.py", doc], timeout=90, text=True))
    if d["clean"] != [0, 0] or d["missing"] != [2, 2]:
        raise ValueError("document control failed")
    return {"suite_sha256": {k: hashlib.sha256(Path("tools", k).read_bytes()).hexdigest()
                             for k in ("gold_probe.py", "document_probe.py", "benchmark.py")},
            "baseline": a, "candidate": b, "document_exit_codes": d}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("old", "candidate", "doc"):
        parser.add_argument(key)
    args = parser.parse_args()
    refs = [revision(p) for p in (args.old, args.candidate, args.doc)]
    if refs[0] != BASE:
        raise ValueError("unexpected baseline")
    result = measure(args.old, args.candidate, args.doc)
    result["commits"] = refs
    print(json.dumps(result, indent=2, sort_keys=True))
