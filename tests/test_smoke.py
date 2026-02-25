"""Smoke test — verify the package is importable."""

import toto_research


def test_version() -> None:
    assert toto_research.__version__ == "0.1.0"
