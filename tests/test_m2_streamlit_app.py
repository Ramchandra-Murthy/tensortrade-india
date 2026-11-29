"""Smoke tests for the standalone Streamlit application."""

from importlib import import_module
from pathlib import Path

import pytest

pytest.importorskip(
    "tensortrade",
    reason="M2 integration tests run with the pinned upstream checkout",
)
pytest.importorskip(
    "streamlit",
    reason="Install the optional app dependency to test the UI",
)

AppTest = import_module("streamlit.testing.v1").AppTest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


def test_streamlit_app_renders_and_executes_a_buy() -> None:
    app = AppTest.from_file(APP_PATH, default_timeout=30).run()
    assert not app.exception
    assert any("TensorTrade India" in item.value for item in app.title)

    buy_button = next(button for button in app.button if button.label == "Buy")
    buy_button.click().run()

    assert not app.exception
    assert any("Action history" in item.value for item in app.subheader)
