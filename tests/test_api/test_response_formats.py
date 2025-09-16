
from src.utils.data_generator import generate_api_payload
def test_generate_api_payload_basic():
    p = generate_api_payload(['name','email','foo'])
    assert 'name' in p and 'email' in p and 'foo' in p
