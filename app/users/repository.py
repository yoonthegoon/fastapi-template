from typing import Annotated

from fastapi import Depends

from app.abc.repository import Repository
from app.users.model import User


class UserRepository(Repository[User]): ...


UserRepositoryDep = Annotated[UserRepository, Depends(UserRepository.dep)]
