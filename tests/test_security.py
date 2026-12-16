import pytest
from core.security import hash_password, verify_hash, generate_session_token, encrypt_session_token

@pytest.mark.security
@pytest.mark.parametrize(
        "password",
        [
            "password",
            "sb#8fj(0dl)",
            "🤘😔🍑❤️",
            "          "
        ]
)
def test_hash_password(password: str):
    hashed_password = hash_password(password)
    assert hashed_password is not None

@pytest.mark.security
@pytest.mark.parametrize(
    "plaintext_password, example_user_input, expected",
    [
        ("password1!", "password1!", True),
        ("password1", "Password1", False),
        ("ABC", "abc", False),
        ("🤘😔🍑❤️", "🤘😔❤️🍑", False),
        ("🤘😔🍑❤️", "🤘😔🍑❤️", True),
    ]
)
def test_password_verification(plaintext_password:str, example_user_input:str, expected:bool):
    password_hash = hash_password(plaintext_password)
    assert verify_hash(password_hash, example_user_input) == expected


# TODO: add session token tests
