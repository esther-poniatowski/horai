"""Pytest configuration and shared fixtures for horai tests."""

from __future__ import annotations

import pytest

from horai.tracking.io.schemas import SchemaSet


@pytest.fixture(scope="session")
def schemas() -> SchemaSet:
    """The schemas shipped with the package."""
    return SchemaSet.load()
