# Engineering and research evidence

[Profile](README.md) · [Reproduction environment](evidence/README.md) · [Raw regression results](evidence/run.json)

Each study records a specific version. Commands assume the named repository and its dependencies, or the profile root with the checkouts described in the reproduction guide. Counts describe the stated fixtures only.

## Agent Evolution Lab

| Field | Study design |
|---|---|
| Problem | An agent can appear to improve by memorizing review examples. |
| Architecture | Propose one change, separate evaluation from development and require human approval for shared lessons. |
| Benchmark | A planned comparison of fresh sessions, persistent sessions, supervised execution and delegated teams. |
| Baseline | Fresh session with the same written handoff, tools and total budget. |
| Result | Two public software probes are runnable. No ranking of agent architectures has been established. |
| Reproduce | `python tools/benchmark.py old current doc` |
| Evidence | [Test harness](tools/benchmark.py) · [Promotion policy](evidence/README.md) |

Freeze equal budgets and input versions. Keep first submissions, retries and failures. Compare useful deliveries per cost and recurrence of prior mistakes. Evaluate repeated trajectories, keeping correlated rounds together. Use a fresh holdout after opening an evaluation set.

## Gold Forecast Agent — Reviewable forecasting

| Field | Review |
|---|---|
| Problem | Does a bearish view stay bearish, and can retries destroy outcomes? |
| Architecture | Typed cards, deterministic weights and SQLite inserts. |
| Benchmark | Nine synthetic router and write-path checks, same probe on both commits. |
| Baseline | c28ad2e passed only the bullish and all-abstain controls. |
| Result | 5149c94 passed nine. A 70% bearish card now gives 30% up. A colliding write fails and preserves the settled row. Forecast skill remains unmeasured. |
| Reproduce | `PYTHONPATH=current/src python tools/gold_probe.py -v` |
| Evidence | [Source change](https://github.com/Jialin-Eddie/gold-forecast-agent/pull/1) · [Next experiment](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/5149c94bab2b28ef9d81d726cf3d12117fdd03d5/docs/experiments/G26.md) · [Per-test results](evidence/run.json) |

**Design decision.** Keep factor computation and probability aggregation in callable deterministic functions. The language-model layer is designed to supply judgment within a typed contract, so the numerical path and contract can be tested before connecting a model.

## DocTranslate — Resumable document orchestration

| Field | Review |
|---|---|
| Problem | Can missing text survive structural checks? |
| Architecture | Page extraction, chunk manifest, coverage and QA scripts. |
| Benchmark | One six-page synthetic PDF, three chunks, one clean control and three mutations. |
| Baseline | The unchanged scripts at 3e9732c with fixed translated text. |
| Result | Missing chunk blocked. Blank body with marker and a reversed prohibition both exited successfully. No model QA was run. |
| Reproduce | `python tools/document_probe.py doc` |
| Evidence | [Fixture](tools/document_probe.py) · [Exit codes](evidence/run.json) |

**Design decision.** Use deterministic checks for page coverage and patch anchors. Use agent judgment for translation and sampled review. This makes incomplete output visible and keeps localized corrections from triggering unnecessary full-chunk reruns.

**Source.** [Host workflow](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate.js) · [Coverage checker](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/check_coverage.py) · [Patch validation](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/apply_patches.py)

## Portfolio-Traditional-OIS — Benchmark-relative equity research

| Field | Review |
|---|---|
| Problem | Are next-month labels entering current risk estimates? |
| Architecture | Expanding signals, CVXPY constraints and benchmark fallback. |
| Benchmark | Five synthetic checks at 385d71f. A separate source review traced label timing. |
| Baseline | Current rebalance-month cutoff. An availability-aligned comparison remains pending. |
| Result | The synthetic tests do not rule out unavailable forward returns. Performance claims are withheld. |
| Reproduce | `python -m pytest -q tests/test_cvar_drawdown.py` |
| Evidence | [Scenario tests](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/tests/test_cvar_drawdown.py) · [Optimizer inputs](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/main.py#L133-L149) |

**Design decision.** When the optimizer cannot solve under the initial limits, it warns and tries a defined sequence of looser CVaR and tracking-error constraints. If all attempts fail, it returns benchmark weights. Separate checks report weight bounds, benchmark-relative factor exposure, and realized relative drawdown after weights are constructed.

**Verification and scope.** All five repository tests passed on synthetic inputs. The production optimizer receives `fwd_ret`, defined with a one-period lead, and selects observations through the rebalance month for covariance and CVaR. The return stamped with the rebalance month can therefore include a next-month outcome. The synthetic scenario test checks row dates and does not exercise this production label alignment. The reported returns and Sharpe ratios are excluded here pending an availability-aligned rerun. A useful regression test would change the unavailable next-month return and verify that current-month risk estimates and weights are unchanged.

**Source.** [Signal generation](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/signals.py) · [Forward-return construction](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/data_loader.py#L137-L140) · [Optimizer input](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/main.py#L133-L149) · [Optimizer](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/optimizer.py) · [Constraint checks](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/constraints.py) · [Synthetic tests](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/tests/test_cvar_drawdown.py)

## Quant-Brain — A local MCP knowledge server

| Field | Review |
|---|---|
| Problem | How can suggestions be reviewed before promotion? |
| Architecture | FastMCP, Markdown retrieval and a local review queue. |
| Benchmark | Earlier local initialization, retrieval and synthetic draft smoke check. |
| Baseline | Server startup using the declared dependency range. |
| Result | Prior review recorded MCP 1.30.0 working and a 2.x startup failure. No archived latency or retrieval benchmark. |
| Reproduce | `python mcp-server/server.py` |
| Evidence | [Server](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) · Startup only. Full client replay pending. |

**Design decision.** Separate lookup from proposed changes. A client can retrieve existing guidance or submit a draft, while promotion into the curated library remains a manual step.

**Source.** [Server tools](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) · [Search](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/search.py) · [Storage](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/storage.py) · [Dependencies](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/requirements.txt)

## ENRE-Backtester — Design note

| Field | Review |
|---|---|
| Problem | Can four electricity metrics be checked independently? |
| Architecture | Standalone Python arithmetic fixture in this profile. |
| Benchmark | Four hand-checkable rows, a 48-hour extension and two clock-change day lengths. |
| Baseline | Strict two-tail classification, fixed 168-hour history and a 90% interval. |
| Result | Four-row MAE 16.25, RMSE 23.84848, F1 0.5 and Winkler 57.75. Internal reference only. No strategy or competition performance. |
| Reproduce | `python tools/price_fixture.py` |
| Evidence | [Arithmetic](tools/price_fixture.py) · [Design note](https://github.com/Jialin-Eddie/ENRE-Backtester/tree/cf1c38266758fda7a990f1ba178082e021898a45) · Run in a fresh checkout, emits three fixture CSVs. |
