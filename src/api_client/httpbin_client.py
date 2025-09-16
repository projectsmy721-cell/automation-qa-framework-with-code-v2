
import requests
from typing import Any, Dict, Optional
from urllib.parse import urljoin

class HttpBinClient:
    """Simple HTTP client wrapper for httpbin-like endpoints."""
    def __init__(self, base_url: str = "https://httpbin.org", timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _url(self, path: str) -> str:
        if path.startswith("/"):
            path = path[1:]
        return urljoin(self.base_url + "/", path)

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str,str]] = None):
        resp = requests.get(self._url(endpoint), params=params, headers=headers, timeout=self.timeout)
        resp.raise_for_status()
        return resp

    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None, data: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str,str]] = None):
        resp = requests.post(self._url(endpoint), json=json, data=data, headers=headers, timeout=self.timeout)
        resp.raise_for_status()
        return resp

    def get_json(self, endpoint: str, **kwargs):
        r = self.get(endpoint, **kwargs)
        try:
            return r.json()
        except ValueError:
            return {"raw": r.text}
