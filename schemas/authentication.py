from pydantic import BaseModel, EmailStr, SecretStr, model_validator, Field

# TODO: consider using a hybrid approach with both Annotated and Field to comply with DRY principles'
# Or just ditch the subclasses and have one class for request and db that has validators attached to guarantee that email or username was provided


### LOG IN ###
class LoginRequestBase(BaseModel):
    """data that will be received by server regardless of if user logs in with email or username"""

    password: str = Field(
        max_length=511, description="plaintext user password (sent to server)"
    )


class EmailLoginRequest(LoginRequestBase):
    """in case user logs in using email"""

    email: EmailStr = Field(min_length=3, max_length=320)


class UsernameLoginRequest(LoginRequestBase):
    """in case user logs in using username"""

    username: str = Field(min_length=1, max_length=63)


class LoginDBBase(BaseModel):
    """data that will be sent to the db regardless of if user logs in with email or username"""

    password_hash: SecretStr = Field(
        description="argon2 hashed user password (sent to database)"
    )


class EmailLoginDB(LoginDBBase):
    """in case user logs in using email"""

    email: EmailStr = Field()


class UsernameLoginDB(LoginDBBase):
    """in case user logs in using username"""

    username: str


### SIGN UP ###
class SignUpBase(BaseModel):
    """data that will go both to the server and the database"""

    email: EmailStr = Field(description="unique email")
    username: str = Field(description="unique username")


class SignUpRequest(SignUpBase):
    """incoming data to the server"""

    password: str = Field(description="plaintext user password (sent to server)")


class SignUpDB(SignUpBase):
    """data that will be input into the database"""

    password_hash: str = Field(
        description="argon2 hashed user password (sent to database)"
    )
