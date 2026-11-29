"""Deterministic, simulated TensorTrade environment used by the M2 proof of integration."""

from __future__ import annotations

from collections.abc import MutableMapping
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from gymnasium.spaces import Discrete
from tensortrade.env import default
from tensortrade.env.default.actions import TensorTradeActionScheme
from tensortrade.env.default.rewards import SimpleProfit
from tensortrade.feed.core import DataFeed, Stream
from tensortrade.oms.exchanges import Exchange, ExchangeOptions
from tensortrade.oms.instruments import Instrument
from tensortrade.oms.orders import proportion_order
from tensortrade.oms.services.execution.simulated import execute_order
from tensortrade.oms.wallets import Portfolio, Wallet

DEFAULT_PRICES = (
    100.0,
    101.0,
    99.0,
    102.0,
    103.0,
    101.0,
    104.0,
    102.0,
    105.0,
    103.0,
    106.0,
    104.0,
)


class BuySellHold(TensorTradeActionScheme):
    """Three discrete actions: 0=hold, 1=buy 25% of cash, 2=sell 25% of units."""

    def __init__(self) -> None:
        super().__init__()

    @property
    def action_space(self) -> Discrete:
        return Discrete(3)

    def get_orders(self, action: int, portfolio: Portfolio) -> list[Any]:
        if action == 0:
            return []
        if action not in (1, 2):
            raise ValueError(f"Unsupported action: {action}")

        exchange = portfolio.exchanges[0]
        cash = portfolio.get_wallet(exchange.id, portfolio.base_instrument)
        asset_instrument = next(
            wallet.instrument
            for wallet in portfolio.wallets
            if wallet.instrument != portfolio.base_instrument
        )
        asset = portfolio.get_wallet(exchange.id, asset_instrument)

        source, target = (cash, asset) if action == 1 else (asset, cash)
        if source.balance.as_float() <= 0:
            return []

        order = proportion_order(portfolio, source, target, 0.25)
        return [order] if order is not None else []


@dataclass
class Simulation:
    """One isolated environment and portfolio, intended to live in one Streamlit session."""

    env: Any
    portfolio: Portfolio
    cash_wallet: Wallet
    asset_wallet: Wallet
    prices: tuple[float, ...]
    action_history: list[dict[str, Any]] = field(default_factory=list)
    terminated: bool = False

    def act(self, action: int) -> dict[str, Any]:
        """Apply one TensorTrade action and return a serializable portfolio snapshot."""
        if self.terminated:
            raise RuntimeError("The simulation episode has ended. Reset to start a new episode.")
        if action not in (0, 1, 2):
            raise ValueError(f"Unsupported action: {action}")

        _, reward, terminated, truncated, _ = self.env.step(action)
        self.terminated = bool(terminated or truncated)

        snapshot = {
            "step": len(self.action_history) + 1,
            "action": ("HOLD", "BUY", "SELL")[action],
            "cash_inr": self.cash_wallet.balance.as_float(),
            "units": self.asset_wallet.balance.as_float(),
            "net_worth_inr": float(self.portfolio.net_worth),
            "reward": float(reward),
        }
        self.action_history.append(snapshot)
        return snapshot


def build_simulation(
    prices: tuple[float, ...] = DEFAULT_PRICES,
    initial_cash: float = 100_000.0,
) -> Simulation:
    """Build a fresh INR-funded TensorTrade environment with synthetic prices only."""
    if len(prices) < 3:
        raise ValueError("At least three prices are required for a simulation.")
    prices_array = np.asarray(prices, dtype=float)
    if not np.isfinite(prices_array).all() or any(price <= 0 for price in prices):
        raise ValueError("Prices must all be finite positive numbers.")
    if not np.isfinite(initial_cash) or initial_cash <= 0:
        raise ValueError("Initial cash must be a finite positive number.")

    inr = Instrument("INR", 2, "Indian Rupee")
    demo_equity = Instrument("M2EQ", 2, "M2 Demo Equity")

    exchange = Exchange(
        "m2-simulated-exchange",
        service=execute_order,
        options=ExchangeOptions(commission=0.001, is_live=False),
    )(
        Stream.source(list(prices), dtype="float").rename("INR-M2EQ")
    )

    cash_wallet = Wallet(exchange, initial_cash * inr)
    asset_wallet = Wallet(exchange, 0 * demo_equity)
    portfolio = Portfolio(inr, [cash_wallet, asset_wallet])

    observation_feed = DataFeed(
        [Stream.source(list(prices), dtype="float").rename("synthetic_price")]
    )
    env = default.create(
        portfolio=portfolio,
        action_scheme=BuySellHold(),
        reward_scheme=SimpleProfit(),
        feed=observation_feed,
        window_size=1,
        max_allowed_loss=0.95,
        enable_logger=False,
    )
    env.reset()

    return Simulation(
        env=env,
        portfolio=portfolio,
        cash_wallet=cash_wallet,
        asset_wallet=asset_wallet,
        prices=tuple(float(price) for price in prices),
    )


def get_or_create_simulation(state: MutableMapping[str, Any]) -> Simulation:
    """Keep the same simulation object in a Streamlit-like session-state mapping."""
    if "m2_simulation" not in state:
        state["m2_simulation"] = build_simulation()
    return state["m2_simulation"]
