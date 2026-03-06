from uuid import UUID

from fastapi import APIRouter
from sqlalchemy.exc import NoResultFound

from app.exceptions.client import NotFoundError
from app.users.interfaces import IUser, IUserCreate, IUserUpdate
from app.users.service import UserServiceDep

router = APIRouter(prefix="/users", tags=["users"])


@router.get("")
def get_all(service: UserServiceDep) -> list[IUser]:
    users = service.get_all()
    return users


@router.get("/{id}")
def get_one(service: UserServiceDep, id: UUID) -> IUser:
    try:
        user = service.get_by_id(id)
        return user
    except NoResultFound:
        raise NotFoundError


@router.post("", status_code=201)
def create(service: UserServiceDep, user_create: IUserCreate) -> IUser:
    try:
        user = service.create(user_create)
        return user
    except NoResultFound:
        raise NotFoundError


@router.patch("/{id}")
def update(service: UserServiceDep, id: UUID, user_update: IUserUpdate) -> IUser:
    try:
        user = service.update(id, user_update)
        return user
    except NoResultFound:
        raise NotFoundError


@router.delete("/{id}")
def delete(service: UserServiceDep, id: UUID) -> None:
    try:
        service.delete(id)
    except NoResultFound:
        raise NotFoundError
