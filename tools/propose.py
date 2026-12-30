"""Generate a local, review-only patch from a completed benchmark."""
import difflib
import json
from pathlib import Path
import re
import sys


def render(r, approved):
    base, new, doc = r["commits"]
    if not all(re.fullmatch("[0-9a-f]{40}", s) for s in (base, new, doc)):
        raise ValueError("invalid source")
    if (base != approved["commits"][0] or r["suite_sha256"] != approved["suite_sha256"]
            or r["baseline"] != approved["baseline"]
            or r["candidate"].keys() != approved["baseline"].keys()
            or len(r["candidate"]) != 9 or set(r["candidate"].values()) != {"ok"}):
        raise ValueError("suite drift or regression")
    codes = r["document_exit_codes"]
    if (codes["clean"] != [0, 0] or codes["missing"] != [2, 2]
            or set(codes) != {"clean", "missing", "empty", "reverse"}
            or any(v not in ([0, 0], [0, 2], [2, 0], [2, 2]) for v in codes.values())):
        raise ValueError("invalid document controls")
    detected = sum(2 in codes[k] for k in ("missing", "empty", "reverse"))
    prev = approved["document_exit_codes"]
    if any(2 in prev[k] and 2 not in codes[k] for k in codes):
        raise ValueError("lost detection")
    before = list(r["baseline"].values()).count("ok")
    url = "https://github.com/Jialin-Eddie/"
    return (f"**Gold** · {before}/9 checks passed on the [baseline]({url}gold-forecast-agent/tree/{base})"
            f" and 9/9 on the [candidate]({url}gold-forecast-agent/tree/{new}). "
            f"**DocTranslate** · [Two scripts]({url}DocTranslate/tree/{doc}) blocked "
            f"{detected}/3 injected faults. [Inspect every case](evidence/run.json).")


def proposal(new):
    old = json.loads(Path("evidence/run.json").read_text())
    text = Path("README.md").read_text()
    prior = render(old, old)
    if text.count(prior) != 1:
        raise ValueError("profile drift")
    line = render(new, old)
    parts = []
    for path, after in [("README.md", text.replace(prior, line)),
                        ("evidence/run.json", json.dumps(new, sort_keys=True, indent=2) + "\n")]:
        parts.extend(difflib.unified_diff(Path(path).read_text().splitlines(True),
                     after.splitlines(True), "a/" + path, "b/" + path))
    return "".join(parts)


if __name__ == "__main__":
    print(proposal(json.loads(Path(sys.argv[1]).read_text())), end="")
