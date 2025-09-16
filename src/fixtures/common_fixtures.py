
import pytest
from src.api_client.httpbin_client import HttpBinClient
from src.utils.config_manager import load_config

@pytest.fixture(scope="session")
def config():
    return load_config("config/config.yaml")

@pytest.fixture(scope="session")
def http_client():
    return HttpBinClient(base_url="https://httpbin.org", timeout=10)
