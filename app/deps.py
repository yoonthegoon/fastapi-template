from typing import Annotated
from uuid import UUID

import jwt
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session

from app.config import settings
from app.db import get_db

SessionDep = Annotated[Session, Depends(get_db)]

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

TokenDep = Annotated[str, Depends(oauth2_scheme)]


def get_user_id(token: TokenDep) -> UUID:
    payload = jwt.decode(
        token,
        settings.jwt_secret,
        algorithms=[settings.jwt_algorithm],
        options={"require": ["exp", "sub"]},
    )
    user_id = UUID(payload["sub"])
    return user_id


UserIdDep = Annotated[UUID, Depends(get_user_id)]
