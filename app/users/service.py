from typing import Annotated, Self
from uuid import UUID

from fastapi import Depends
from pydantic import EmailStr

from app.users.interfaces import IUser, IUserCreate, IUserUpdate
from app.users.model import User
from app.users.repository import UserRepository, UserRepositoryDep
from app.utils import convert_many_to, convert_to


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository: UserRepository = repository

    @classmethod
    def dep(cls, repository: UserRepositoryDep) -> Self:
        return cls(repository)

    def get_all(self) -> list[IUser]:
        instances = self.repository.get_many()
        users = convert_many_to(IUser, *instances)
        return users

    def get_one(self, *where_clauses: bool) -> IUser:
        instance = self.repository.get_one(*where_clauses)
        user = convert_to(IUser, instance)
        return user

    def get_by_id(self, id: UUID) -> IUser:
        user = self.get_one(User.id == id)
        return user

    def get_by_email(self, email: EmailStr) -> IUser:
        user = self.get_one(User.email == email)
        return user

    def create(self, user_create: IUserCreate) -> IUser:
        instance = convert_to(User, user_create)
        self.repository.add(instance)
        user = convert_to(IUser, instance)
        return user

    def update(self, id: UUID, user_update: IUserUpdate) -> IUser:
        instance = self.repository.get_one(User.id == id)
        email = user_update.email
        password = user_update.password

        if email is not None:
            instance.email = email
        if password is not None:
            instance.password = password

        self.repository.add(instance)
        user = convert_to(IUser, instance)
        return user

    def delete(self, id: UUID) -> None:
        instance = self.repository.get_one(User.id == id)
        self.repository.delete(instance)


UserServiceDep = Annotated[UserService, Depends(UserService.dep)]
