# Development roadmap

## M0 — Repository foundation
- [x] Create standalone GitHub repository.
- [x] Establish project metadata and development conventions.
- [ ] Add CI and baseline tests.
- [ ] Review and merge the foundation pull request.

## M1 — Upstream TensorTrade verification
- [x] Select and pin an exact upstream TensorTrade commit.
- [ ] Resolve documented Python and dependency-version inconsistencies.
- [ ] Verify installation in a clean Python 3.12 environment.
- [ ] Run the upstream unit tests and one official example.
- [ ] Record logs, versions, and known limitations.

M1 evidence and verification workflow: [UPSTREAM_VERIFICATION.md](UPSTREAM_VERIFICATION.md).

## M2 — Minimal Streamlit proof of integration
- [ ] Launch Streamlit independently.
- [ ] Initialize a TensorTrade environment from the application layer.
- [ ] Execute simulated Buy/Sell/Hold actions.
- [ ] Verify portfolio state and persistence across Streamlit reruns.

## M3 — India-market research foundation
- [ ] Define instrument and exchange metadata for NSE/BSE.
- [ ] Define market calendar, sessions, and data-quality contracts.
- [ ] Add historical data adapters with provenance and freshness checks.
- [ ] Add simulated Indian transaction-cost models.

## M4 — Scanner and candidate ranking
- [ ] Build a market-wide discovery and filtering pipeline.
- [ ] Add technical features and explainable ranking.
- [ ] Add intraday scheduling and candle-completion safeguards.
- [ ] Evaluate candidate lists out of sample.

## M5 — Reinforcement-learning research
- [ ] Add TensorTrade-backed environments for Indian equities.
- [ ] Compare RL policies against rule-based and buy-and-hold baselines.
- [ ] Add walk-forward evaluation and leakage checks.
- [ ] Track costs, turnover, drawdown, and risk-adjusted metrics.

## M6 — Research application
- [ ] Add experiment management, result storage, and model registry.
- [ ] Add dashboards and reproducible reports.
- [ ] Add multi-experiment isolation and restart recovery tests.

## Safety boundary
Initial development is research and simulation only. No broker connectivity,
live orders, or capital deployment is in scope until separately reviewed and
explicitly approved.
