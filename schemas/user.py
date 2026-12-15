from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, EmailStr, SecretStr, Field

class createUserBase(BaseModel):
    username: str
    email: EmailStr


# for data entered into the api
class createUserIn(createUserBase):
    password: SecretStr


# for data entered into the database
class createUserDB(createUserBase):
    password_hash: SecretStr






"""
Actions related to user:

create user
* input to api
    -username
    -password (plaintext) (secretStr)
    -email

* input to database using readwrite user
    -username
    -password hash (argon2) (secretStr)
    -email


update password
* input to api
    -current password (plaintext)
    -new password
    -new password repeat






"""