import pytest

from models.user import UserPayload


@pytest.fixture(scope="module")
def create_user_payload() -> dict:
    """Generate a fresh user creation payload."""
    return UserPayload.create()

@pytest.fixture(scope="module")
def created_user(user_client, create_user_payload) -> dict:
    """Create a user via API and return the merged payload + response."""
    response = user_client.create_user(create_user_payload)
    return {**create_user_payload, **response.json()}

@pytest.fixture(scope="module")
def user_access_token(user_client, create_user_payload, created_user) -> str:
    login_payload = UserPayload.login(
        username=created_user["username"],
        password=created_user["password"],
        role=created_user["role"],
    )
    response =  user_client.login_user(login_payload)
    return response.json()["accessToken"]


