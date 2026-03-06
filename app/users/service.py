from typing import Annotated, Self
from uuid import UUID

from fastapi import Depends
from pydantic import EmailStr

from app.users.model import User
from app.users.repository import UserRepository, UserRepositoryDep
from app.users.schema import UserCreateSchema, UserSchema, UserUpdateSchema
from app.utils import convert_many_to, convert_to


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository: UserRepository = repository

    @classmethod
    def dep(cls, repository: UserRepositoryDep) -> Self:
        return cls(repository)

    def instance(self, *where_clauses: bool) -> User:
        instance = self.repository.get_one(*where_clauses)
        return instance

    def get_all(self) -> list[UserSchema]:
        instances = self.repository.get_many()
        users = convert_many_to(UserSchema, *instances)
        return users

    def get_one(self, *where_clauses: bool) -> UserSchema:
        instance = self.repository.get_one(*where_clauses)
        user = convert_to(UserSchema, instance)
        return user

    def get_by_id(self, id: UUID) -> UserSchema:
        user = self.get_one(User.id == id)
        return user

    def get_by_email(self, email: EmailStr) -> UserSchema:
        user = self.get_one(User.email == email)
        return user

    def create(self, user_create: UserCreateSchema) -> UserSchema:
        instance = convert_to(User, user_create)
        self.repository.add(instance)
        user = convert_to(UserSchema, instance)
        return user

    def update(self, id: UUID, user_update: UserUpdateSchema) -> UserSchema:
        instance = self.repository.get_one(User.id == id)
        email = user_update.email
        password = user_update.password

        if email is not None:
            instance.email = email
        if password is not None:
            instance.password = password

        self.repository.add(instance)
        user = convert_to(UserSchema, instance)
        return user

    def delete(self, id: UUID) -> None:
        instance = self.repository.get_one(User.id == id)
        self.repository.delete(instance)


UserServiceDep = Annotated[UserService, Depends(UserService.dep)]
