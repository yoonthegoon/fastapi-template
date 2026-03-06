from datetime import datetime
from uuid import UUID

from pydantic import AnyUrl, BaseModel, EmailStr, HttpUrl, SecretStr, computed_field

from app.config import settings


class IUser(BaseModel):
    id: UUID
    email: EmailStr
    created_at: datetime

    @computed_field
    @property
    def url(self) -> AnyUrl:
        return HttpUrl(f"http://{settings.host}/api/v1/users/{self.id}")


class IUserCreate(BaseModel):
    email: EmailStr
    password: SecretStr


class IUserUpdate(BaseModel):
    email: EmailStr | None = None
    password: SecretStr | None = None
