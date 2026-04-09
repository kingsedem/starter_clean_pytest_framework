import pytest

from clients import UserClient

@pytest.fixture(scope="session")
def user_client() -> UserClient:
    """Shared UserClient instance for the entire test session."""
    return UserClient()
