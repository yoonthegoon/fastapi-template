from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.auth.schema import LoginSchema, RegisterSchema, TokenSchema
from app.auth.service import AuthServiceDep
from app.exceptions.client import UnauthorizedError
from app.exceptions.server import LoginError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token", responses={401: {}})
def token(
    service: AuthServiceDep,
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> TokenSchema:
    try:
        token = service.get_token(form)
        return token
    except LoginError:
        raise UnauthorizedError


@router.post("/login", responses={401: {}})
def login(service: AuthServiceDep, login_dto: LoginSchema) -> TokenSchema:
    try:
        token = service.login(login_dto)
        return token
    except LoginError:
        raise UnauthorizedError


@router.post("/register", status_code=201, responses={401: {}})
def register(service: AuthServiceDep, register_dto: RegisterSchema) -> TokenSchema:
    try:
        token = service.login_and_register(register_dto)
        return token
    except LoginError:
        raise UnauthorizedError
