"""Test the config script"""

import logging

import pytest


@pytest.fixture(autouse=True)
def inject_fixtures(caplog):
    """Set caplog level"""
    caplog.set_level(logging.INFO)
