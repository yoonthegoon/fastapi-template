from pydantic import EmailStr, SecretStr
from sqlmodel import Field

from app.abc.model import Model
from app.types import SecretStrType


class User(Model, table=True):
    email: EmailStr = Field(unique=True)
    password: SecretStr = Field(sa_type=SecretStrType)
