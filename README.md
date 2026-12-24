# Jialin (Eddie) Zhao

**Agent Engineering · Quantitative Research · Model Validation**

I build tools for quantitative research and agent workflows, with a focus on making decisions easy to trace and test. My background spans clearing-risk model validation, fixed-income portfolio research, and financial LLM evaluation.

## Selected projects

| Project | What to inspect |
| --- | --- |
| **[Gold Forecast Agent](https://github.com/Jialin-Eddie/gold-forecast-agent)** | An observe-mode forecasting prototype with deterministic factor processing, typed researcher cards, a configurable probability router, and a human confirmation step for review lessons. The LLM researcher loop is pending. [Router tests](https://github.com/Jialin-Eddie/gold-forecast-agent/blob/c28ad2efde685d46e3a40426ac47eb72b42ad006/tests/test_router.py) |
| **[Portfolio-Traditional-OIS](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS)** | Monthly equity signal research and benchmark-relative portfolio construction. The optimizer models factor exposure, tracking error, and tail risk, with explicit relaxation and benchmark fallback. [Optimizer](https://github.com/Jialin-Eddie/Portfolio-Traditional-OIS/blob/385d71fac8ecf4a0d1e361d9b5be26e9910c53ff/src/optimizer.py) |
| **[Quant-Brain](https://github.com/Jialin-Eddie/quant-brain-public)** | A local MCP server for retrieving quantitative research notes and staging agent-suggested changes for human review. [Tool definitions](https://github.com/Jialin-Eddie/quant-brain-public/blob/8e6ce04ab17440c5df7cd238b0db7f14c1d0ab82/mcp-server/server.py) |
| **[DocTranslate](https://github.com/Jialin-Eddie/DocTranslate)** | A resumable, multi-agent PDF translation workflow with bounded parallelism, page coverage checks, and targeted rework. Runs in a compatible workflow host. [Orchestration](https://github.com/Jialin-Eddie/DocTranslate/blob/3e9732c7dd3db8b98715cadf3b0ebce219fb3a78/.claude/workflows/pdf-translate.js) |

[Read the project case studies](PORTFOLIO.md) for design decisions, verification, and current limitations.

## Background

- **Eurex Clearing (Deutsche Börse Group)** — Model validation internship covering VaR backtesting and liquidity stress testing.
- **Tecta Invest and Allianz** — Fixed-income portfolio research and market and liquidity risk experience.
- **iFinD (Hithink RoyalFlush)** — Financial LLM evaluation and comparison using structured scoring rubrics.
- **Education** — Master of Finance, Frankfurt School of Finance & Management · BSc in Computing Mathematics, City University of Hong Kong.

[LinkedIn](https://www.linkedin.com/in/link-Jialin-Zhao)
