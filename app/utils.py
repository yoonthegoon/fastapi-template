from datetime import UTC, datetime

from pydantic import BaseModel


def utcnow() -> datetime:
    """Return a new datetime representing UTC day and time."""
    return datetime.now(UTC)


def convert_to[T: BaseModel, U: BaseModel](to: type[T], instance: U) -> T:
    """Convert model instance, ``instance``, to model type, ``to``."""
    return to.model_validate(instance.model_dump())


def convert_many_to[T: BaseModel, U: BaseModel](to: type[T], *instances: U) -> list[T]:
    """Convert many model instances to model type, ``to``."""
    return [to.model_validate(instance.model_dump()) for instance in instances]
