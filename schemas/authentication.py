from pydantic import BaseModel, EmailStr, SecretStr, model_validator, Field
from typing import Annotated

Email = Annotated[EmailStr, Field(min_length=3, max_length=320)]
Username = Annotated[str, Field(min_length=1, max_length=63)]
Password = Annotated[
    str, Field(min_length=8, max_length=64, description="plaintext user password")
]
PasswordHash = Annotated[
    SecretStr, Field(max_length=511, description="argon2 hashed password")
]


### LOG IN SERVER REQUEST###
class LoginRequestBase(BaseModel):
    """data that will be received by server regardless of if user logs in with email or username"""

    password: Password


class EmailLoginRequest(LoginRequestBase):
    """in case user logs in using email"""

    email: Email


class UsernameLoginRequest(LoginRequestBase):
    """in case user logs in using username"""

    username: Username


###LOG IN DATABASE REQUEST###
class LoginDBBase(BaseModel):
    """data that will be sent to the db regardless of if user logs in with email or username"""

    password_hash: PasswordHash


class EmailLoginDB(LoginDBBase):
    """in case user logs in using email"""

    email: Email


class UsernameLoginDB(LoginDBBase):
    """in case user logs in using username"""

    username: Username


### SIGN UP SERVER REQUEST###
class SignUpBase(BaseModel):
    """data that will go both to the server and the database"""

    email: Email
    username: Username


class SignUpRequest(SignUpBase):
    """incoming data to the server"""

    password: Password


###SIGN UP DATABASE REQUEST###
class SignUpDB(SignUpBase):
    """data that will be input into the database"""

    password_hash: PasswordHash
