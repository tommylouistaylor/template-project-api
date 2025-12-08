"""App Config"""

import os

from dotenv import load_dotenv

load_dotenv()


# app
DOCKER_TAG: str | None = os.getenv("DOCKER_TAG")
LOGGING_LEVEL: str | None = os.getenv("LOGGING_LEVEL")
ROOT_PATH: str | None = os.getenv("PROXY_PATH")
AUTH_TYPE: str = os.getenv("AUTH_TYPE", "").lower()  # oauth2 or basic


# SSL requests. Set to False for local dev with self-signed certs.
# Always set to True for PROD.
def verify_certificates() -> bool:
    """Verify certificates config. Useful for unit tests."""
    verify_certs_str: str = os.getenv("VERIFY_CERTS", "True")
    verify: bool = verify_certs_str.lower() != "false"

    return verify


VERIFY_CERTS = verify_certificates()
