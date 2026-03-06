from pydantic import BaseModel, EmailStr, SecretStr


class TokenSchema(BaseModel):
    access_token: str
    token_type: str


class LoginSchema(BaseModel):
    email: EmailStr
    password: SecretStr


class RegisterSchema(BaseModel):
    email: EmailStr
    password: SecretStr
