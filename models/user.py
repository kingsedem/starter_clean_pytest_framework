import time
from typing import Any

from faker import Faker


fake = Faker()
class UserPayload:
    """Builders for user-related API payloads."""

    @staticmethod
    def create() -> dict [str, Any]:
        username = f"user_{int(time.time())}"
        return {
            "username": username,
            "password": "test123",
            "role": "user",
            "firstName": fake.first_name(),
            "lastName": fake.last_name(),
            "state": "Lagos"
        }

    @staticmethod
    def login(username: str, password: str, role: str) -> dict[str, Any]:
        return {
            "username": username,
            "password": password,
            "role": role
        }

    @staticmethod
    def full_update() -> dict[str, Any]:
        return {
            "firstName": fake.first_name(),
            "lastName": fake.last_name(),
            "state": "Abuja"
        }


    @staticmethod
    def partial_update() -> dict[str, Any]:
        return {
            "lastName": fake.last_name()
        }