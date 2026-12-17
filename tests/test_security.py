import pytest
from core.security import hash_password, verify_hash, generate_session_token, hash_session_token
import re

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
    """make sure that the password is actually something different than the plaintext password"""
    hashed_password = hash_password(password)
    assert hashed_password is not None
    assert hashed_password != password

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
    """test that correct passwords and hashes match, and that incorrect ones don't"""
    password_hash = hash_password(plaintext_password)
    assert verify_hash(password_hash, example_user_input) == expected


@pytest.mark.security
def test_token_is_urlsafe(generate_tokens):
    """test that tokens are only made with urlsafe characters"""
    found_unsafe_chars = not re.search(r"[A-Za-z0-9\-_.~]+", generate_tokens)
    assert found_unsafe_chars == False


@pytest.mark.security
def test_token_hashing(generate_tokens):
    """test that tokens that are hashed are deterministic and case sensitive"""
    hashed_token = hash_session_token(generate_tokens)
    if re.search(r"[a-z]", generate_tokens) is not None:
        uppercase_token = generate_tokens.capitalize()
        uppercase_hashed_token = hash_session_token(uppercase_token)
        assert uppercase_token != uppercase_hashed_token

    assert hash_session_token(generate_tokens) == hashed_token
    assert generate_tokens != hashed_token




