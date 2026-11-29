# Development roadmap

## M0 — Repository foundation
- [x] Create standalone GitHub repository.
- [x] Establish project metadata and development conventions.
- [x] Add CI and baseline tests.
- [x] Review and merge the foundation pull request.

## M1 — Upstream TensorTrade verification
- [x] Select and pin an exact upstream TensorTrade commit.
- [x] Resolve and document upstream Python and dependency metadata inconsistencies.
- [x] Verify installation in a clean Python 3.12 environment using the committed hash-verified lock.
- [x] Import pinned TensorTrade and verify its version.
- [x] Run the upstream unit tests (232 passed, 2 skipped; 32 warnings).
- [x] Run one official upstream example (10-bar GBM stochastic-data example).
- [x] Record workflow evidence, warnings, scope boundaries, and known limitations.

M1 evidence: [UPSTREAM_VERIFICATION.md](UPSTREAM_VERIFICATION.md).  
Final M1 report: [M1.18_FINAL_VERIFICATION_REPORT.md](M1.18_FINAL_VERIFICATION_REPORT.md).

M1 is a framework-verification milestone. It does not mean the Indian-market research application or a trading system is complete.

## M2 — Minimal Streamlit proof of integration
- [x] Launch Streamlit independently.
- [x] Initialize a TensorTrade environment from the application layer.
- [x] Execute simulated Buy/Sell/Hold actions.
- [x] Verify portfolio state and persistence across Streamlit reruns.

M2 evidence: PR #22 merged and verified, including upstream Python 3.12 tests, M2 integration tests, Streamlit server smoke test, and official GBM example.

## M3 — India-market research foundation
- [x] M3.1: Complete NSE/BSE source and architecture audit (PR #23); user approval of data requirements and licensing boundary remains a gate before provider implementation.
- [ ] M3.2: Specify canonical instrument, exchange mapping, OHLCV, calendar/session, provenance, revision, and data-quality contracts (PR in review).
- [ ] Implement approved contract models and deterministic synthetic-fixture validation tests (requires separate authorization).
- [ ] Add historical data adapters with provenance and freshness checks (blocked on provider, entitlement, and data-requirement approval).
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
Initial development is research and simulation only. No broker connectivity, live orders, or capital deployment is in scope until separately reviewed and explicitly approved.
