"""Standalone Streamlit UI for the M2 TensorTrade simulation proof."""

import streamlit as st

from tensortrade_india.simulation import get_or_create_simulation

st.set_page_config(page_title="TensorTrade India — M2", layout="wide")
st.title("TensorTrade India — Simulation Lab")
st.caption("M2 integration proof · Synthetic prices · Simulated execution only")

st.warning(
    "This is a sandbox demonstration. It does not use NSE/BSE data, connect to a broker, "
    "place live orders, or use real money."
)

simulation = get_or_create_simulation(st.session_state)

cash = simulation.cash_wallet.balance.as_float()
units = simulation.asset_wallet.balance.as_float()
net_worth = float(simulation.portfolio.net_worth)

metric_columns = st.columns(3)
metric_columns[0].metric("Available cash", f"₹{cash:,.2f}")
metric_columns[1].metric("Demo units", f"{units:,.4f}")
metric_columns[2].metric("Portfolio net worth", f"₹{net_worth:,.2f}")

st.subheader("Execute a simulated action")
st.caption(
    "Buy uses 25% of available cash; Sell disposes of 25% of available units; "
    "Hold submits no order."
)

buy_col, hold_col, sell_col = st.columns(3)
if buy_col.button("Buy", use_container_width=True, disabled=simulation.terminated):
    simulation.act(1)
    st.rerun()
if hold_col.button("Hold", use_container_width=True, disabled=simulation.terminated):
    simulation.act(0)
    st.rerun()
if sell_col.button("Sell", use_container_width=True, disabled=simulation.terminated):
    simulation.act(2)
    st.rerun()

if simulation.terminated:
    st.info("The synthetic price series has ended. Reset the simulation to run another episode.")

if st.button("Reset simulation"):
    del st.session_state["m2_simulation"]
    st.rerun()

st.subheader("Action history")
if simulation.action_history:
    st.dataframe(simulation.action_history, use_container_width=True, hide_index=True)
else:
    st.info("No actions have been submitted yet.")

st.caption(
    f"Episode actions: {len(simulation.action_history)} · "
    f"Synthetic price observations: {len(simulation.prices)}"
)
