from uuid import UUID

from fastapi import APIRouter
from sqlalchemy.exc import NoResultFound

from app.deps import UserIdDep
from app.exceptions.client import ForbiddenError, NotFoundError
from app.users.schema import UserCreateSchema, UserSchema, UserUpdateSchema
from app.users.service import UserServiceDep

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
def get_me(
    id: UserIdDep,
    service: UserServiceDep,
) -> UserSchema:
    try:
        user = service.get_by_id(id)
        return user
    except NoResultFound:
        raise NotFoundError


@router.get("/{id}", responses={403: {}, 404: {}})
def get_one(
    id: UUID, current_user_id: UserIdDep, service: UserServiceDep
) -> UserSchema:
    if id != current_user_id:
        raise ForbiddenError
    try:
        user = service.get_by_id(id)
        return user
    except NoResultFound:
        raise NotFoundError


@router.post("", status_code=201, responses={403: {}, 404: {}})
def create(
    user_create: UserCreateSchema,
    current_user_id: UserIdDep,
    service: UserServiceDep,
) -> UserSchema:
    if id != current_user_id:
        raise ForbiddenError
    try:
        user = service.create(user_create)
        return user
    except NoResultFound:
        raise NotFoundError


@router.patch("/{id}", responses={403: {}, 404: {}})
def update(
    id: UUID,
    user_update: UserUpdateSchema,
    current_user_id: UserIdDep,
    service: UserServiceDep,
) -> UserSchema:
    if id != current_user_id:
        raise ForbiddenError
    try:
        user = service.update(id, user_update)
        return user
    except NoResultFound:
        raise NotFoundError


@router.delete("/{id}", responses={403: {}, 404: {}})
def delete(id: UUID, current_user_id: UserIdDep, service: UserServiceDep) -> None:
    if id != current_user_id:
        raise ForbiddenError
    try:
        service.delete(id)
    except NoResultFound:
        raise NotFoundError
