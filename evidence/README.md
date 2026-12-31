# Evidence policy

The fixed probes live here, outside the projects under test. They cover public, synthetic engineering cases only. Read [the per-case log](run.json) for all three source revisions, suite hashes and exit codes. This snapshot used GitHub source files at the listed revisions on Linux with Python 3.12.16. Install Pydantic 2.13.4, PyYAML 6.0.3, PyMuPDF 1.26.6 and python-docx 1.2.0. From a fresh checkout of this profile in Bash run:

```bash
python -m pip install pydantic==2.13.4 PyYAML==6.0.3 PyMuPDF==1.26.6 python-docx==1.2.0
read -r BASE GOLD DOC < <(python -c 'import json; print(*json.load(open("evidence/run.json"))["commits"])')
git clone https://github.com/Jialin-Eddie/gold-forecast-agent.git current
git -C current checkout --detach "$GOLD"
git -C current worktree add --detach ../old "$BASE"
git clone https://github.com/Jialin-Eddie/DocTranslate.git doc
git -C doc checkout --detach "$DOC"
python tools/benchmark.py old current doc > measured.json
diff -u evidence/run.json measured.json
```

For the latest reviewed numbers use the three SHAs from run.json in baseline, candidate, document order. For each document case the first code is coverage and the second is QA precheck. Code 2 blocks the output. The clean control must pass. A warning with exit 0 counts as a miss. The translation text is fixed, without model calls.

## From a benchmark to the profile

[GitHub Actions](../.github/workflows/evidence.yml) checks the default branches weekly and on manual dispatch. A changed suite, failed control or regression stops the proposal. The job has read-only repository permissions. It uploads the measured file and a suggested patch, with no automatic push or merge.

A reviewer checks the run, exact commits, raw cases, limitations and public data rights. Reproduce in a clean environment, check the patch only touches the profile and evidence, then apply on a review branch, update the case study if needed and submit a PR. Archive superseded measurements in Git history. Never infer a score from project prose, a badge, an agent receipt or a private experiment. This check does not certify the integrity of upstream code.

## Adding another project

Register a public, versioned fixture, comparator, exact command, failure policy, evaluation owner and license scope. Save per-case results and costs, then add an explicit adapter and negative tests. Research claims require a frozen protocol, point-in-time inputs, a separate evaluator, untouched holdout and uncertainty estimates. Return only development errors for the next iteration. Retire opened holdouts. Document negative outcomes alongside improvements. No private names, data, credentials or raw sessions enter this repository.
