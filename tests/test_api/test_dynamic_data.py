
from src.utils.data_generator import generate_user_data
def test_generate_user_data_has_keys():
    u = generate_user_data()
    assert 'id' in u and 'email' in u and 'name' in u
