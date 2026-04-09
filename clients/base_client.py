from typing import Any

import requests

from config.settings import settings


class BaseClient:
    """Base HTTP client wrapping requests.Session with common functionality."""

    def __init__(self) -> None:
       self._session = requests.Session()
       self._base_url = settings.base_url

    def _build_headers( self, content_type: str = "application/json",
                        access_token: str | None = None) -> dict[str, str]:
        headers = {"Content-Type": content_type}
        if access_token:
            headers["Authorization"] = f"Bearer {access_token}"
        return headers

    def _url(self, path: str) -> str:
        return f"{self._base_url}{path}"

    def post(self, path: str, payload: dict[str, Any],
             access_token: str | None = None) -> requests.Response:
        headers = self._build_headers(access_token=access_token)
        return self._session.post(self._url(path), headers=headers, json=payload)

    def get(self, path: str, access_token: str | None = None) -> requests.Response:
        headers = self._build_headers(access_token=access_token)
        return self._session.get(self._url(path), headers=headers)

    def put(self, path: str, payload: dict, access_token: str | None = None) -> requests.Response:
        headers = self._build_headers(access_token=access_token)
        return self._session.put(self._url(path), headers=headers, json=payload)

    def patch(self, path: str, payload: dict, access_token: str | None = None) -> requests.Response:
        headers = self._build_headers(access_token=access_token)
        return self._session.patch(self._url(path), headers=headers, json=payload)

    def delete(self, path: str, access_token: str | None = None) -> requests.Response:
        headers = self._build_headers(access_token=access_token)
        return self._session.delete(self._url(path), headers=headers)











