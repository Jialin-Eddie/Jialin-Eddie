# Jialin (Eddie) Zhao

**Agent Engineering · Quantitative Research · Model Validation**

I build research tools that make it possible to trace a decision back to the data, code and assumptions behind it. My work spans clearing risk, fixed income and financial language model evaluation.

[Project case studies](PORTFOLIO.md) · [Reproduce the checks](evidence/README.md) · [LinkedIn](https://www.linkedin.com/in/link-Jialin-Zhao)

## Agent Evolution Lab

![Agent Evolution Lab architecture with optimization, independent tests, reviewed memory and applications](assets/lab.svg)

**Research question** · Can agents improve across tasks without learning the answers to their evaluations? I separate development feedback from held-out tests and keep a person in the loop for promoting lessons. The diagram maps the proposed system. ReAPO, GEPA and cross-framework comparisons are research directions.

### What the tests found

<!-- evidence:start -->
**Gold** · 2/9 checks passed on the [baseline](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/c28ad2efde685d46e3a40426ac47eb72b42ad006) and 9/9 on the [candidate](https://github.com/Jialin-Eddie/gold-forecast-agent/tree/5149c94bab2b28ef9d81d726cf3d12117fdd03d5). **DocTranslate** · [Two scripts](https://github.com/Jialin-Eddie/DocTranslate/tree/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78) blocked 1/3 injected faults. [Inspect every case](evidence/run.json).
<!-- evidence:end -->

A bearish forecast exposed a direction error. A missing translation page exposed a gap between detecting a warning and stopping a workflow. These are software checks on synthetic inputs. Forecast accuracy and full translation quality remain open.

## Selected projects

| Project | Engineering question | Inspect |
| --- | --- | --- |
| [Gold Forecast Agent](https://github.com/Jialin-Eddie/gold-forecast-agent) | Can a bearish vote turn bullish in aggregation? Can a retry erase a settled outcome? | [Regression suite](tools/gold_probe.py) |
| [DocTranslate](https://github.com/Jialin-Eddie/DocTranslate) | What happens when a page marker survives but its text disappears? | [Fault injection](tools/document_probe.py) |
| [Portfolio-Traditional-OIS](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS) | Which returns were actually observable at rebalance time? | [Timing audit](PORTFOLIO.md#portfolio-traditional-ois--benchmark-relative-equity-research) |
| [Quant-Brain](https://github.com/Jialin-Eddie/quant-brain-public) | How can an agent propose a lesson without rewriting shared knowledge? | [MCP interface](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) |
| [ENRE-Backtester](https://github.com/Jialin-Eddie/ENRE-Backtester) | Can an independent calculation catch scoring errors before comparing forecasts? | [Synthetic reference](tools/price_fixture.py) |

## Background

- **Eurex Clearing (Deutsche Börse Group)** — Model validation internship covering VaR backtesting and liquidity stress testing.
- **Tecta Invest and Allianz** — Fixed-income portfolio research and market and liquidity risk experience.
- **iFinD (Hithink RoyalFlush)** — Financial LLM evaluation and comparison using structured scoring rubrics.
- **Education** — Master of Finance, Frankfurt School of Finance & Management · BSc in Computing Mathematics, City University of Hong Kong.

[LinkedIn](https://www.linkedin.com/in/link-Jialin-Zhao)
