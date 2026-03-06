from abc import ABC
from collections.abc import Iterable, Sequence
from types import get_original_bases
from typing import Any, Self, get_args, get_origin

from sqlmodel import Session, select

from app.abc.model import Model
from app.deps import SessionDep


class Repository[T: Model](ABC):
    model: type[T]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        for base in get_original_bases(cls):
            origin = get_origin(base)
            if origin is Repository:
                (model,) = get_args(base)
                cls.model = model
                break

    def __init__(self, db: Session) -> None:
        self.db: Session = db

    @classmethod
    def dep(cls, db: SessionDep) -> Self:
        return cls(db)

    def get_many(
        self,
        where_clauses: Iterable[bool] | None = None,
        order_by_clauses: Iterable[Any] | None = None,
        offset: int = 0,
        limit: int | None = None,
    ) -> Sequence[T]:
        if where_clauses is None:
            where_clauses = ()
        if order_by_clauses is None:
            order_by_clauses = ()

        statement = (
            select(self.model)
            .where(*where_clauses)
            .order_by(*order_by_clauses)
            .offset(offset)
            .limit(limit)
        )
        results = self.db.exec(statement)
        instances = results.all()
        return instances

    def get_one(self, *where_clauses: bool) -> T:
        statement = select(self.model).where(*where_clauses)
        results = self.db.exec(statement)
        instance = results.one()
        return instance

    def add(self, *instances: T) -> None:
        for instance in instances:
            self.db.add(instance)

        self.db.commit()

        for instance in instances:
            self.db.refresh(instance)

    def delete(self, *instances: T) -> None:
        for instance in instances:
            self.db.delete(instance)

        self.db.commit()

    def delete_where(self, *where_clauses) -> None:
        instances = self.get_many(where_clauses)
        self.delete(*instances)
