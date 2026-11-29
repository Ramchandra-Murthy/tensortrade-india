# M2 — TensorTrade integration proof

## Purpose

Prove that the application can launch independently in Streamlit, initialize the
pinned upstream TensorTrade environment, execute simulated Buy/Sell/Hold actions,
and retain one environment and portfolio across Streamlit reruns.

## Run locally

Use Python 3.12 and the repository's pinned upstream TensorTrade checkout.

Install the application UI dependency:

```powershell
python -m pip install -e ".[app]"
```

Ensure the pinned upstream checkout is available on `PYTHONPATH`, then launch:

```powershell
$env:PYTHONPATH = "upstream/tensortrade"
streamlit run app.py
```

## Simulation design

- INR is the portfolio base instrument.
- M2EQ is a synthetic demonstration asset.
- Price observations are deterministic synthetic values embedded in the simulation service.
- TensorTrade's simulated execution service processes orders.
- The action scheme exposes three discrete actions: Hold (0), Buy (1), Sell (2).
- Buy allocates 25% of available cash; Sell disposes of 25% of available units.
- A 0.1% simulated exchange commission is applied.
- The environment, portfolio, wallets, and action history are retained as one object in
  Streamlit session state. This survives ordinary Streamlit reruns, not process/server restarts.

## Explicit exclusions

No NSE/BSE instruments or data, market-data downloads, scanners, strategy signals,
reinforcement-learning training, broker connectivity, live orders, or capital deployment.

## M2 verification

The M2 integration is not complete until the pinned-upstream CI job executes the
application tests and the Streamlit launch is independently smoke-tested. The tests
must verify all three actions, wallet changes, and session-state object retention.
