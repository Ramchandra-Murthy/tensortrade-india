"""Integration tests for the M2 TensorTrade simulation proof."""

import pytest

pytest.importorskip(
    "tensortrade",
    reason="M2 integration tests run with the pinned upstream checkout",
)

from tensortrade_india.simulation import (
    build_simulation,
    get_or_create_simulation,
)


def test_environment_exposes_buy_sell_hold_actions() -> None:
    simulation = build_simulation()
    assert simulation.env.action_space.n == 3


def test_buy_sell_and_hold_update_portfolio_as_expected() -> None:
    simulation = build_simulation()
    starting_cash = simulation.cash_wallet.balance.as_float()
    starting_units = simulation.asset_wallet.balance.as_float()

    hold = simulation.act(0)
    assert hold["action"] == "HOLD"
    assert simulation.cash_wallet.balance.as_float() == starting_cash
    assert simulation.asset_wallet.balance.as_float() == starting_units

    buy = simulation.act(1)
    assert buy["action"] == "BUY"
    assert simulation.cash_wallet.balance.as_float() < starting_cash
    assert simulation.asset_wallet.balance.as_float() > starting_units

    units_after_buy = simulation.asset_wallet.balance.as_float()
    cash_after_buy = simulation.cash_wallet.balance.as_float()
    sell = simulation.act(2)
    assert sell["action"] == "SELL"
    assert simulation.asset_wallet.balance.as_float() < units_after_buy
    assert simulation.cash_wallet.balance.as_float() > cash_after_buy


def test_simulation_object_is_retained_in_session_state() -> None:
    session_state: dict[str, object] = {}

    first = get_or_create_simulation(session_state)
    first.act(1)
    second = get_or_create_simulation(session_state)

    assert second is first
    assert len(second.action_history) == 1
    assert second.asset_wallet.balance.as_float() > 0


def test_invalid_action_is_rejected() -> None:
    simulation = build_simulation()
    with pytest.raises(ValueError, match="Unsupported action"):
        simulation.act(3)


def test_invalid_price_series_is_rejected() -> None:
    with pytest.raises(ValueError, match="At least three prices"):
        build_simulation(prices=(100.0, 101.0))
