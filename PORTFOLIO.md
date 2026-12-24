# Selected Engineering and Quantitative Research Projects

**Jialin (Eddie) Zhao**

| If you are reviewing for | Start here |
| --- | --- |
| Agent Engineering | [Quant-Brain](#quant-brain--a-local-mcp-knowledge-server) for tool interfaces and human review. [DocTranslate](#doctranslate--resumable-document-orchestration) for scheduling, retries, and recovery. |
| Quantitative Research | [Portfolio-Traditional-OIS](#portfolio-traditional-ois--benchmark-relative-equity-research) for signal generation, portfolio construction, and validation of data timing. |
| Model Validation | [Gold Forecast Agent](#gold-forecast-agent--reviewable-forecasting) for contract and probability checks. [Portfolio-Traditional-OIS](#portfolio-traditional-ois--benchmark-relative-equity-research) for a concrete look-ahead finding. |

## Gold Forecast Agent — Reviewable forecasting

**Problem.** A multi-source forecast should retain enough evidence to review the inputs, researcher judgments, and aggregation separately after the outcome is known.

**Implemented.** A Python CLI fetches factor series and spot gold and saves a dated SQLite snapshot. Pydantic cards cap key arguments at three and require an invalidation trigger. The router weights supplied cards, excludes abstentions, and shrinks directional conviction toward 50% on disagreement. SQLite records can retain the source cards alongside predictions. The reviewer stages tagged reflections and requires a confirmed status before saving them through its write method.

**Design decision.** Keep factor computation and probability aggregation in callable deterministic functions. The language-model layer is designed to supply judgment within a typed contract, so the numerical path and contract can be tested before connecting a model.

**Verification and scope.** All 13 repository tests passed locally across factor calculations, router behavior, and contracts. Two additional probes surfaced gaps. Reusing a prediction ID can overwrite its payload and clear previously recorded outcome fields. A single bearish card at 70% produced `p_up=0.70` and `p_down=0.30`, so the output fields need a direction-specific regression test. The CLI's research orchestration raises until an LLM runtime is wired. The router takes scenario quantiles as inputs. Scheduled reconciliation and calibration remain roadmap work.

**Source.** [CLI](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/src/gold_agent/cli.py) · [Card schema](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/src/gold_agent/schemas.py) · [Router](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/src/gold_agent/agents/router.py) · [SQLite writes](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/src/gold_agent/memory/db.py) · [Reviewer](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/src/gold_agent/agents/reviewer.py) · [Architecture decision](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/docs/decisions/ADR-01-hybrid-architecture.md)

## Portfolio-Traditional-OIS — Benchmark-relative equity research

**Problem.** Convert equity signals into long-only weights while controlling where active risk comes from.

**Implemented.** The signal code combines traditional and option-implied features with an expanding-window XGBoost workflow. CVXPY converts estimated returns into weights subject to position and factor-exposure limits, a benchmark-relative tracking-error budget, and a historical-scenario CVaR constraint when sufficient observations exist. A separate robustness module estimates signal sensitivity and transaction-cost drag.

**Design decision.** When the optimizer cannot solve under the initial limits, it warns and tries a defined sequence of looser CVaR and tracking-error constraints. If all attempts fail, it returns benchmark weights. Separate checks report weight bounds, benchmark-relative factor exposure, and realized relative drawdown after weights are constructed.

**Verification and scope.** All five repository tests passed on synthetic inputs. The production optimizer receives `fwd_ret`, defined with a one-period lead, and selects observations through the rebalance month for covariance and CVaR. The return stamped with the rebalance month can therefore include a next-month outcome. The synthetic scenario test checks row dates and does not exercise this production label alignment. The reported returns and Sharpe ratios are excluded here pending an availability-aligned rerun. A useful regression test would change the unavailable next-month return and verify that current-month risk estimates and weights are unchanged.

**Source.** [Signal generation](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/signals.py) · [Forward-return construction](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/data_loader.py#L137-L140) · [Optimizer input](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/main.py#L133-L149) · [Optimizer](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/optimizer.py) · [Constraint checks](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/constraints.py) · [Synthetic tests](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/tests/test_cvar_drawdown.py)

## Quant-Brain — A local MCP knowledge server

**Problem.** Reuse research checks across agent sessions while giving a human control over what enters the curated knowledge base.

**Implemented.** A FastMCP server exposes retrieval over Markdown entries and resource templates via stdio. The search code indexes YAML metadata and ranks keyword matches. The suggestion flow writes reviewable drafts to a local pending queue. The repository also contains standalone quantitative diagnostics.

**Design decision.** Separate lookup from proposed changes. A client can retrieve existing guidance or submit a draft, while promotion into the curated library remains a manual step.

**Verification and scope.** A local stdio smoke test initialized a client, retrieved a benchmark-related note, and wrote a synthetic suggestion to the pending queue. The repo's dependency range admits MCP 2.x, which failed to start the current FastMCP entry point in local verification. The working smoke test used MCP 1.30.0.

**Source.** [Server tools](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) · [Search](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/search.py) · [Storage](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/storage.py) · [Dependencies](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/requirements.txt)

## DocTranslate — Resumable document orchestration

**Problem.** A failed translation chunk should be recoverable without restarting a long document. Terminology corrections should be traceable to specific text.

**Implemented.** A host workflow dispatches page-addressable chunks with bounded concurrency and retries. It checks coverage before assembly and routes review findings into targeted text patches or chunk rework. Python helpers check expected page markers and validate patch anchors against existing text before writing.

**Design decision.** Use deterministic checks for page coverage and patch anchors. Use agent judgment for translation and sampled review. This makes incomplete output visible and keeps localized corrections from triggering unnecessary full-chunk reruns.

**Verification and scope.** Synthetic fixtures verified missing-page detection, rejection of an invalid patch batch without file writes, and successful application of a valid patch. The agent workflow requires a compatible host and was not run end to end in this review. Coverage confirms marker presence, and quality review is sampled.

**Source.** [Host workflow](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate.js) · [Coverage checker](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/check_coverage.py) · [Patch validation](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/apply_patches.py)

## ENRE-Backtester — Design note

The public repository proposes separating strategy development from independent validation, with scenario tests, loss analysis, and parameter sensitivity checks on the validation side. The reviewed public snapshot contains a README and license. This is an architecture proposal. [Public design note](https://github.com/Jialin-Eddie/ENRE-Backtester/blob/cf1c38266758fda7a990f1ba178082e021898a45/README.md)
