from pydantic import BaseModel, EmailStr, SecretStr

class LoginBase(BaseModel):
    passwordHash: SecretStr


class EmailLoginRequest(LoginBase):
    email: EmailStr


class UsernameLoginRequest(LoginBase):
    username: str
