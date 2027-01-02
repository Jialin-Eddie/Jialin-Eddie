# Research cases

[Profile](README.md) · [Reproduction guide](evidence/README.md) · [Raw results](evidence/run.json)

I separate three questions in a research review. What was observable when the decision was made? Which output should change if an input changes? Which result would invalidate the claim?

[Agent forecasts](#agent-forecasts) · [Equities](#equity-risk) · [ETFs](#market-data) · [Execution](#trade-execution) · [Credit](#credit-risk) · [Electricity](#electricity-prices) · [Documents](#document-workflows) · [Memory](#research-memory) · [Research communication](#research-communication)

## Agent forecasts

**A probability can sum correctly and still describe the wrong event.** The original gold router sorted the two probabilities by size. A single 70% bearish opinion therefore produced a 70% chance of a rise. The router already converted votes to a common up probability. The fix preserves the event labels when writing the result.

[Typed cards](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/src/gold_agent/schemas.py) → [Weighted probability](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/src/gold_agent/agents/router.py) → [SQLite record](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/src/gold_agent/memory/db.py) → [Reviewed lessons](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/src/gold_agent/agents/reviewer.py)

| Synthetic replay | Original | Corrected |
| --- | ---: | ---: |
| Weekly mismatches | 12 / 26 | 0 / 26 |
| Monthly mismatches | 12 / 26 | 0 / 26 |
| All-abstain cases rejected | 2 / 2 | 2 / 2 |

The [replay](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/scripts/replay_router.py) enumerates all combinations of up, down and abstain for three researchers at fixed confidence. The two all-abstain combinations are outside the error denominator. A [separate suite](tools/gold_probe.py) checks nine behaviors including duplicate writes. Re-running initialization also has to [preserve settled records](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/tests/test_forecast_integrity.py).

Run `python scripts/replay_router.py` in the [Gold project](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/README.md). Both a live researcher loop and a comparison against an equal-weight pool on settled forecasts remain open. [Evaluation protocol](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/docs/experiments/G26.md)

## Equity risk

**A decision dated August used a September return.** The [label builder](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/src/data_loader.py) attaches next month’s return to the decision month for settlement. The original [risk calculation](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/optimizer.py#L372-L378) included the current label. The [corrected window](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/src/optimizer.py) stops before that row for both covariance and conditional value at risk (CVaR).

![Weight at the August close with and without the forward return](assets/timing.svg)

With an equal-weight benchmark of ten stocks, one favored stock can reach its 20% cap. It then loses 60%, costing the portfolio 12%. Once that shock is observable, one loss makes up the worst 5% of 20 scenarios. A 2% active CVaR budget gives a maximum weight of 10% + 2% / 60% = 13.33%. The original code applied that limit one month early.

Run `python -m tests.test_risk_timing` in the [equity project](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/README.md). The [test](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/tests/test_risk_timing.py) holds predictions fixed. Feature release dates, trading costs and historical performance require a separate backtest.

## Market data

**A one-day execution lag cannot repair a price already copied from the future.** In a five-ETF panel, I changed one first quote from 100 to 125. Each leading gap was tested once per asset. Before the change, backward filling rewrote 5 × (1 + 2 + 5 + 10) = 90 earlier cells. The [loader](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/9351ae8ca5acf42cca00ba872b5a28e06c2efd30/src/data/loader.py) now leaves leading gaps unfilled on retained dates.

Run `python -m unittest tests.test_data.test_loader -v` in the [multi-asset project](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/9351ae8ca5acf42cca00ba872b5a28e06c2efd30/README.md). [Tests](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/9351ae8ca5acf42cca00ba872b5a28e06c2efd30/tests/test_data/test_loader.py) also cover duplicate dates and truncation. A forward-filled quote can still be stale. A trading simulation must check whether an order could actually execute.

## Trade execution

**A weekly backtest made no scheduled trades in 2024.** The [old engine](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/566f2577d5742d818a927ff6859cf15a7f660079/src/backtest/engine.py) looked for Sundays. Its monthly rule also missed any month that opened on a weekend or holiday. I changed the rule to the first observed session of each period.

![The monthly rule skipped January, June, September and December. The corrected dates were January 2, June 3, September 3 and December 2.](assets/sessions.svg)

**How I counted trades.** I used the [2024 NYSE calendar and synthetic baskets](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/b17de49ac47ed1c8b8ccb45a91346d11b6cbc03a/tests/test_session_schedule.py) with flat prices. Each day had a different target, so every scheduled rebalance caused turnover. Two prior sessions kept the initial purchase outside the count. Each of four paths went from 0 to **53 weekly trades**, from 8 to **12 monthly trades** and stayed at **252 daily trades**. December 30 starts ISO week 1 of 2025 and falls inside the calendar year under review.

**What changed in the ledger?** I gave two assets equal weights and let one gain 20% while the other stayed flat. Restoring equal weights the next day required trading **1/11 of portfolio value** across both legs. The old engine charged nothing. [Reconcile the holdings](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/b17de49ac47ed1c8b8ccb45a91346d11b6cbc03a/tests/test_settled_weights.py)

**Could a later shock change the bill?** Adding 60 volatile sessions used to change the fee on a 7% shock day from 18.32 to 5 basis points. I restricted both the volatility estimate and its reference median to prior closes. The fee is now 5 basis points on the shock day and 18.32 the following day in both samples. [Check the ten-day calculation and the separate entry and exit test](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/b17de49ac47ed1c8b8ccb45a91346d11b6cbc03a/tests/test_cost_timing.py)

Run these checks from the multi-asset repository with its dependencies and pytest installed.

```bash
python -m pytest -q tests/test_session_schedule.py tests/test_settled_weights.py tests/test_cost_timing.py
```

A missing price row can still look like a holiday. The tests check accounting and timing. They do not establish executable fills or historical returns.

## Credit risk

**Market weight alone missed the largest source of spread risk.** I repriced four fictional zero-coupon bonds against an equal-weight benchmark. With rates fixed and spreads 100 bp wider, issuer A (45%, two years) lost 85.3 bp of book value. Issuer B (30%, four years) lost 111.9 bp. Exact repricing gave a 383.5 bp portfolio loss, compared with 526.2 bp for the benchmark and a linear portfolio estimate of 395.9 bp.

Run `python examples/credit.py` in the [credit project](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/README.md). [Positions](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/examples/credit.csv) · [Valuation](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/examples/credit.py) · [Tests](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/tests/test_credit.py). The example changes sector weights and duration together. It cannot isolate an industry effect or estimate default losses.

## Electricity prices

**What does an extreme-price miss cost?** I use a small arithmetic reference before comparing forecasts. For four synthetic hours there is one true positive, one false positive and one false negative. MAE is 16.25, RMSE is √(2275/4), F1 is 0.5 and the mean 90% interval score is 57.75.

Run `python tools/price_fixture.py` in a fresh profile checkout. The [fixture](tools/price_fixture.py) writes three CSVs, extends the example to 48 hours and checks 23- and 25-hour local days. The [ENRE project](https://github.com/Jialin-Eddie/ENRE-Backtester) separates evaluation from development. These are internal scoring conventions and synthetic controls.

## Document workflows

**A page marker can survive when the content is lost.** A six-page PDF is split into three chunks. On fixed translations, the [coverage check](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/check_coverage.py) and [QA precheck](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate/scripts/qa_precheck.py) let a clean control pass. Both blocked the missing third chunk. Neither blocked an empty body with a marker or a prohibition reversed into permission.

Run `python tools/document_probe.py doc` after [setup](evidence/README.md). [Fault injection](tools/document_probe.py) · [Exit codes](evidence/run.json). The probe runs scripts locally, without an end-to-end model review. The next test should distinguish valid blank pages from missing translations.

## Research memory

[Quant-Brain](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/README.md) separates [retrieval](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/search.py) from [suggested changes](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/storage.py). A suggestion stays in a review queue. It cannot promote itself into curated memory. The [MCP server](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) can be started with `python mcp-server/server.py`. An earlier smoke test recorded successful startup with MCP 1.30.0 and a failure with 2.x. Retrieval quality remains unmeasured.

## Agent Evolution Lab

![Proposed architecture for candidate generation, independent evaluation and reviewed memory](assets/lab.svg)

This diagram is a research plan. The public harness tests software behavior. Comparing fresh sessions, persistent memory, supervision and delegation requires separate runs with matched tools, models and budgets. I would retain first submissions and retries, isolate unseen tasks and compare failure recurrence alongside cost. The public probes do not rank agent architectures.

## Research communication

**From a reproducible number to a readable visual.** The [gold jewelry premium report](https://github.com/Jialin-Eddie/gold-jewelry-premium-report/blob/0fb376744cc02dc6c9ff1283d9a7e7adbfa9f1af/README.md) separates the quoted jewelry purchase price, recycling price and the underlying market price. These are distinct data contracts: retail observations are snapshots, spot and futures prices are not interchangeable, and raw data must be reacquired under the relevant permissions. [Analysis script](https://github.com/Jialin-Eddie/gold-jewelry-premium-report/blob/0fb376744cc02dc6c9ff1283d9a7e7adbfa9f1af/analyze_gold.py).

Independently, the [Video Production demo](https://github.com/Jialin-Eddie/video-production/blob/04a75e983621e8a3024787dea5b8b3cc238e91b2/subskills/motionfx/specs/quarterly.json) renders a 12-second synthetic chart with three values (1.2%, 1.4%, 1.1%). It keeps the axes and comparison context visible and computes the second-minus-first difference as 0.2 percentage points. The [version 2.5.1 README](https://github.com/Jialin-Eddie/video-production/blob/04a75e983621e8a3024787dea5b8b3cc238e91b2/README.md) documents existing AI visual evaluations and engineering checks; audience-level learning and preference have not been established.

These are two existing, separate examples. The proposed next demonstration would connect a licensed public financial input to an auditable chart and then to an animation, using the existing render pipeline. It is not a completed end-to-end evaluation.
