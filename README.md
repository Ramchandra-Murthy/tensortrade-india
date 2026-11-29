# TensorTrade India

A standalone research application built around the official TensorTrade reinforcement-learning framework, with an India-focused market-data, scanning, simulation, and evaluation layer.

> M2 integration proof is under development. The current app uses a synthetic price series and simulated execution only. No NSE/BSE integration, live data feed, trading signal, or broker execution is implemented.

## Project principles

- Keep this repository independent of `machine-learning-for-trading` and `AI_STOCK_ANALYZER`.
- Integrate the upstream TensorTrade project; do not recreate its framework.
- Verify upstream installation and examples before adding India-specific functionality.
- Use simulation and historical research only in the initial phases. No live orders or capital deployment.
- Require tests and review for feature changes.

## Status

See [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).


## M2 simulation preview

A standalone Streamlit proof of integration is available in `app.py`. It uses the pinned upstream TensorTrade environment with synthetic INR-denominated prices and simulated Buy/Sell/Hold actions. See [docs/M2_IMPLEMENTATION.md](docs/M2_IMPLEMENTATION.md) for setup and scope.
