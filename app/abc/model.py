from abc import ABC
from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel

from app.utils import utcnow


class Model(SQLModel, ABC):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    created_at: datetime = Field(default=utcnow())
    updated_at: datetime = Field(default_factory=utcnow)
