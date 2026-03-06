from datetime import timedelta
from typing import Annotated, Any, Self

import jwt
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import SecretStr
from sqlalchemy.exc import NoResultFound

from app.auth.schema import LoginSchema, RegisterSchema, TokenSchema
from app.config import settings
from app.exceptions.server import LoginError
from app.users.model import User
from app.users.schema import UserCreateSchema
from app.users.service import UserService, UserServiceDep
from app.utils import convert_to, utcnow

password_hash = PasswordHash.recommended()


class AuthService:
    def __init__(self, user_service: UserService) -> None:
        self.user_service: UserService = user_service

    @classmethod
    def dep(cls, user_service: UserServiceDep) -> Self:
        return cls(user_service)

    def verify_password(self, password: SecretStr, hashed_password: SecretStr) -> bool:
        return password_hash.verify(
            password.get_secret_value(),
            hashed_password.get_secret_value(),
        )

    def get_hashed_password(self, password: SecretStr) -> SecretStr:
        return SecretStr(password_hash.hash(password.get_secret_value()))

    def create_access_token(self, data: dict[str, Any]) -> str:
        payload = data.copy()
        expiration_time = utcnow() + timedelta(minutes=settings.jwt_exp_minutes)
        payload["exp"] = expiration_time
        access_token = jwt.encode(payload, settings.jwt_secret, settings.jwt_algorithm)
        return access_token

    def get_token(self, form: OAuth2PasswordRequestForm) -> TokenSchema:
        email = form.username
        password = SecretStr(form.password)
        login_dto = LoginSchema(email=email, password=password)
        token = self.login(login_dto)
        return token

    def login(self, login_dto: LoginSchema) -> TokenSchema:
        email = login_dto.email
        password = login_dto.password

        try:
            instance = self.user_service.instance(User.email == email)
        except NoResultFound:
            raise LoginError

        if not self.verify_password(password, instance.password):
            raise LoginError

        access_token = self.create_access_token({"sub": str(instance.id)})
        token = TokenSchema(access_token=access_token, token_type="bearer")
        return token

    def register(self, register_dto: RegisterSchema) -> None:
        email = register_dto.email
        password = register_dto.password
        hashed_password = self.get_hashed_password(password)
        user_create = UserCreateSchema(email=email, password=hashed_password)
        self.user_service.create(user_create)

    def login_and_register(self, register_dto: RegisterSchema) -> TokenSchema:
        self.register(register_dto)

        login_dto = convert_to(LoginSchema, register_dto)
        token = self.login(login_dto)
        return token


AuthServiceDep = Annotated[AuthService, Depends(AuthService.dep)]
