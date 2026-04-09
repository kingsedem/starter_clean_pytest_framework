import pytest

from models import UserPayload


@pytest.mark.regression_test
def test_create_user_returns_201_with_integer_id(user_client):
    payload = UserPayload.create()
    response = user_client.create_user(payload)

    assert response.status_code == 201
    assert response.json()["userId"] is not None
    assert response.json()["message"] == "User created successfully"


@pytest.mark.sanity_test
def test_login_user_returns_201_with_access_token(user_client,created_user):
    login_payload = UserPayload.login(
        username = created_user["username"],
        password = created_user["password"],
        role = created_user["role"]
    )

    response =  user_client.login_user(login_payload)
    assert response.status_code == 201
    assert "accessToken" in response.json()
    print(created_user)


@pytest.mark.sanity_test
def test_get_user_by_id_returns_200_with_firstname(user_client, created_user, user_access_token):
    response = user_client.get_user(created_user["userId"], user_access_token)
    assert response.status_code == 200
    assert response.json().get("firstName") is not None


@pytest.mark.smoke_test
def test_full_update_user_returns_200_with_correct_message(user_client, created_user, user_access_token):
    payload = UserPayload().full_update()
    response = user_client.update_user(created_user["userId"], payload, user_access_token)
    assert response.status_code == 200

@pytest.mark.sanity_test
def test_full_update_user_changes_firstname(user_client, created_user, user_access_token):
    response = user_client.get_user(created_user["userId"], user_access_token)
    updated_firstname = response.json()["firstName"]
    assert updated_firstname is not None
    assert updated_firstname != created_user["firstName"]


@pytest.mark.smoke_test
def test_patch_user_returns_200(user_client, created_user, user_access_token):
    payload = UserPayload.partial_update()
    response = user_client.patch_user(created_user["userId"], payload, user_access_token)
    assert response.status_code == 200
    assert response.json()["message"] == "User updated successfully"

@pytest.mark.sanity_test
def test_partial_update_changes_lastname(user_client, created_user, user_access_token):
    response = user_client.get_user(created_user["userId"], user_access_token)
    updated_lastname = response.json()["lastName"]
    assert updated_lastname is not None
    assert updated_lastname != created_user["lastName"]

@pytest.mark.regression_test
def test_delete_user(user_client, created_user, user_access_token):
    response = user_client.delete_user(created_user["userId"], user_access_token)
    assert response.status_code == 200
    assert response.json().get("message") == "User deleted successfully"

