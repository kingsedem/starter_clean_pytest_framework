from typing import Any
import requests
from clients.base_client import BaseClient


class UserClient(BaseClient):
    """Client for User Management API endpoints."""
    USER_PATH = "/api/v1/user"
    LOGIN_USER_PATH = "/api/v1/auth/login"

    def create_user(self, payload: dict[str, Any]) -> requests.Response:
        return self.post(f"{self.USER_PATH}", payload)

    def login_user(self, payload: dict[str, Any]) -> requests.Response:
        return self.post(f"{self.LOGIN_USER_PATH}", payload)

    def get_user(self, user_id: int, access_token: str) -> requests.Response:
        return self.get(f"{self.USER_PATH}/{user_id}", access_token=access_token)

    def update_user(self, user_id: int, payload: dict[str, Any], access_token) -> requests.Response:
        return self.put(f"{self.USER_PATH}/{user_id}", payload, access_token = access_token)

    def patch_user(self, user_id: int, payload: dict[str, Any], access_token) -> requests.Response:
        return self.patch(f"{self.USER_PATH}/{user_id}", payload, access_token = access_token)

    def delete_user(self, user_id: int, access_token) -> requests.Response:
        return self.delete(f"{self.USER_PATH}/{user_id}", access_token = access_token)



