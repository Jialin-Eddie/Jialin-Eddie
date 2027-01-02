![Jialin (Eddie) Zhao · Quantitative research, AI agents and model validation](assets/jialin.svg)

I’m **Jialin (Eddie) Zhao**. I build AI agents for financial research and validate portfolio models. I’ve worked on clearing risk at Eurex, fixed income at Tecta Invest and financial AI evaluation at iFinD.

**[Case studies](PORTFOLIO.md)** · [Run tests](evidence/README.md) · [LinkedIn](https://www.linkedin.com/in/link-Jialin-Zhao)

## A reversed gold forecast

In my [Gold Forecast Agent](https://github.com/Jialin-Eddie/gold-forecast-agent), a 70% probability of a **fall** became a 70% probability of a **rise**. The router sorted the two probabilities by size. They still summed to one, so the error was easy to miss.

[![Synthetic replay. The original router missed 12 of 26 cases at each horizon. The corrected router matched all 52.](assets/votes.svg)](PORTFOLIO.md#agent-forecasts)

I kept each probability attached to its event and replayed 26 synthetic vote combinations at both the one-week and one-month horizons. Routing errors fell from **24/52 to 0/52**. Forecast accuracy remains untested.

[Method](PORTFOLIO.md#agent-forecasts) · [Replay](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/scripts/replay_router.py) · [Router code](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/src/gold_agent/agents/router.py)

## Portfolio research

### [Equity model validation](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS)

In a ten-stock simulation, the optimizer reported an **8% loss instead of 12%** because it used next month’s return. I held the signal fixed and excluded returns that were still unknown.<br>
[Compare the weights](PORTFOLIO.md#equity-risk) · [Timing test](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/tests/test_risk_timing.py)

### [Multi-asset backtesting](https://github.com/Jialin-Eddie/Multi-Asset-Strategy)

A Sunday trigger skipped **all 53 weekly trades** in a 2024 calendar test. I switched to observed trading days. In a separate test, removing backward fills cut the count of prices affected by future quotes from **90 to 0**.<br>
[Trading calendar](PORTFOLIO.md#trade-execution) · [Price audit](PORTFOLIO.md#market-data)

### [Credit spread risk](https://github.com/Jialin-Eddie/Portfolio_Managment)

I widened credit spreads by 100 bp on four fictional bonds. The four-year bond cost **111.9 bp** of portfolio value at a 30% weight. The two-year bond cost **85.3 bp** even at a 45% weight.<br>
[Compare issuers](PORTFOLIO.md#credit-risk) · [Repricing code](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/examples/credit.py)

_These studies use synthetic prices and positions to isolate model behavior. Historical performance remains unverified._

## Agent evaluation

I run [independent software checks](tools/benchmark.py) against fixed revisions. The [weekly workflow](.github/workflows/evidence.yml) produces a proposed update for review.

<!-- evidence:start -->
**Gold** · 2/9 checks passed on the [baseline](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/c28ad2efde685d46e3a40426ac47eb72b42ad006) and 9/9 on the [candidate](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/c33b59b34b40bd0e71d088e88db515b2674bbc82). **DocTranslate** · [Two scripts](https://github.com/Jialin-Eddie/DocTranslate/tree/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78) blocked 1/3 injected faults. [Inspect every case](evidence/run.json).
<!-- evidence:end -->

The document checks caught a missing chunk but accepted a blank page and a reversed instruction.<br>
[Inspect the failures](PORTFOLIO.md#document-workflows) · [Research memory](PORTFOLIO.md#research-memory)

## Financial research communication

A quantitative result is useful only if its assumptions, units and limitations survive the explanation.

- [Gold jewelry premium research](https://github.com/Jialin-Eddie/gold-jewelry-premium-report/tree/0fb376744cc02dc6c9ff1283d9a7e7adbfa9f1af) separates quoted retail premiums, recycling spreads and market-price changes. The report includes source caveats and analysis scripts; market data must be obtained separately under its license.
- [Video Production](https://github.com/Jialin-Eddie/video-production/tree/04a75e983621e8a3024787dea5b8b3cc238e91b2) renders timed Chinese charts from JSON using Python and FFmpeg. The included quarterly example uses synthetic data, and the repository records engineering regressions and same-family AI visual reviews rather than audience validation.

[Research communication case](PORTFOLIO.md#research-communication)

## Background

**Eurex Clearing (Deutsche Börse Group)** · Model validation, VaR backtesting and liquidity stress testing<br>
**Tecta Invest &amp; Allianz** · Fixed-income research, market risk and liquidity risk<br>
**iFinD** · Financial language model evaluation and structured scoring

Master of Finance, Frankfurt School of Finance &amp; Management<br>
BSc in Computing Mathematics, City University of Hong Kong
