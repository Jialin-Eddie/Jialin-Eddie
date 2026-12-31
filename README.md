# Jialin (Eddie) Zhao

**Agent engineering · Quantitative research · Model validation**

I build financial research agents and test the models behind their decisions. My work spans clearing risk at Eurex, fixed income at Tecta Invest and financial language model evaluation at iFinD.

[Case studies](PORTFOLIO.md) · [Run agent checks](evidence/README.md) · [LinkedIn](https://www.linkedin.com/in/link-Jialin-Zhao)

[![Synthetic equity audit. Using an unavailable return reduced a 12% portfolio loss to 8% in the backtest.](assets/timing.svg)](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/README.md)

In a ten-stock simulation, the optimizer cut exposure before a fall and reported an **8% loss instead of 12%**. I traced the error to next month’s return entering both covariance and tail-risk estimates. [Replay the ten-stock case](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/tests/test_risk_timing.py) · [Inspect the cutoff](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/src/optimizer.py)

## Selected research

| Project | Finding and evidence |
| --- | --- |
| [Gold Forecast Agent](https://github.com/Jialin-Eddie/gold-forecast-agent) | A 70% bearish vote became 70% bullish. Routing errors fell from **24/52 to 0/52** across two horizons. [Replay votes](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c33b59b34b40bd0e71d088e88db515b2674bbc82/scripts/replay_router.py) |
| [Equity optimization](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS) | The corrected weight stays at **20%** until the loss is observable. Only then can it fall to 13.33%. [Risk audit](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/faa862cd971025acb961a2965fd89270853ae9fd/README.md) |
| [Multi-asset research](https://github.com/Jialin-Eddie/Multi-Asset-Strategy) | Across 20 first-quote shocks, removing backward fills cut the count of altered earlier prices from **90 to 0**. [ETF tests](https://github.com/Jialin-Eddie/Multi-Asset-Strategy/blob/9351ae8ca5acf42cca00ba872b5a28e06c2efd30/tests/test_data/test_loader.py) |
| [Quantitative credit](https://github.com/Jialin-Eddie/Portfolio_Managment) | With spreads up 100 bp, the 30% holding cost **111.9 bp** of book value. The 45% holding cost **85.3 bp**. [Issuer chart](https://github.com/Jialin-Eddie/Portfolio_Managment/blob/14ed230a25e969e0c47c88f368dcadf2b7ffcf0a/README.md) |

All four cases use synthetic inputs. They test implementation and risk assumptions. Historical returns and live forecasting accuracy remain unverified.

## Agent evaluation

I keep the [evaluation code](tools/benchmark.py) outside the systems it checks. A [scheduled run](.github/workflows/evidence.yml) proposes changes for review. It has read-only repository permissions.

<!-- evidence:start -->
**Gold** · 2/9 checks passed on the [baseline](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/c28ad2efde685d46e3a40426ac47eb72b42ad006) and 9/9 on the [candidate](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/c33b59b34b40bd0e71d088e88db515b2674bbc82). **DocTranslate** · [Two scripts](https://github.com/Jialin-Eddie/DocTranslate/tree/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78) blocked 1/3 injected faults. [Inspect every case](evidence/run.json).
<!-- evidence:end -->

The document checks caught a missing chunk but let a blank page and a reversed instruction through. [Failure cases and next tests](PORTFOLIO.md#document-workflows) · [Research memory](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py)

## Background

**Eurex Clearing (Deutsche Börse Group)** · VaR backtesting and liquidity stress testing in model validation.

**Tecta Invest & Allianz** · Fixed-income portfolio research, market risk and liquidity risk.

**iFinD** · Financial language model evaluation and structured scoring.

Master of Finance, Frankfurt School of Finance &amp; Management · BSc in Computing Mathematics, City University of Hong Kong
