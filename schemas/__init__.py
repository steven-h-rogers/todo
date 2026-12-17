"""Where pydantic model definition for database interaction per table/operation occurs"""
from schemas.authentication import EmailLoginRequest, UsernameLoginRequest

__all__ = ["EmailLoginRequest", "UsernameLoginRequest"]