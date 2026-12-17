import pytest
from core.security import generate_session_token

@pytest.fixture(params=range(5))
def generate_tokens():
    return generate_session_token()
