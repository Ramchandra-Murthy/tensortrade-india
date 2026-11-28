# Architecture

## Design boundary

TensorTrade India is an independent application repository. It must not be
implemented as a branch, subdirectory, or dependency of the existing ML4T or
AI_STOCK_ANALYZER repositories.

The official TensorTrade project remains the reinforcement-learning trading
framework. This repository owns the India-specific data, discovery, simulation,
application, evaluation, and persistence integrations.

## Intended logical layers

1. **Streamlit presentation** — pages, controls, charts, and research reports.
2. **Application services** — orchestration of scans, experiments, and jobs.
3. **Market-data layer** — instrument master, historical/intraday data, calendars,
   validation, provenance, and freshness.
4. **Discovery/scanner layer** — universe filtering, feature computation, and
   explainable candidate ranking.
5. **TensorTrade adapter** — constructs environments using upstream TensorTrade
   APIs; avoids copying or reimplementing its core.
6. **Simulation and risk layer** — simulated execution, Indian transaction costs,
   position constraints, and portfolio accounting.
7. **Research/evaluation layer** — baselines, walk-forward tests, metrics, and
   experiment comparison.
8. **Persistence** — experiment metadata, outputs, checkpoints, and audit trail.

## Runtime principles

- Do not share mutable environments, portfolios, or agents across Streamlit
  sessions.
- Long-running training must run outside Streamlit's synchronous rerun path.
- Persist job state and experiment outputs independently of browser session state.
- Cache immutable or safely shareable resources only.
- Keep data ingestion separate from strategy decisions.
- Include transaction costs, slippage assumptions, and data timestamps in results.
- Treat scanner output as research candidates, not guaranteed trade instructions.

## Initial implementation sequence

First verify upstream TensorTrade in isolation. Next prove a minimal Streamlit
integration. Only then add India-market adapters and the scanner.
