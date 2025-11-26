"""Test the config script"""

import logging

import pytest

from app.core.config_app import verify_certificates


@pytest.fixture(autouse=True)
def inject_fixtures(caplog):
    """Set caplog level"""
    caplog.set_level(logging.INFO)


class TestVerifyCerts:
    """Test if certificates are verified"""

    def test_verify_true(self, monkeypatch):
        """Assert certificates are verified"""
        monkeypatch.setenv("VERIFY_CERTS", "TRUE")
        verify_certs = verify_certificates()

        assert verify_certs

    def test_verify_false(self, monkeypatch):
        """Assert certificates are not verified"""
        monkeypatch.setenv("VERIFY_CERTS", "FALSE")
        verify_certs = verify_certificates()

        assert not verify_certs
