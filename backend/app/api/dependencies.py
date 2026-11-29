import uuid
from typing import Annotated

from fastapi import Cookie, Depends

from app.core.database import SessionDep
from app.core.errors.account_error import (
  AccountDeleteError,
  AccountRecoverableError,
  AdminPermissionRequiredError,
)
from app.core.errors.auth_error import (
  AccessTokenInvalidSubError,
  AccessTokenMissingSubError,
  MissingAccessTokenError,
)
from app.core.settings import get_settings
from app.models.user import User
from app.repositories.user_repository import user_repository
from app.services.access_token_service import access_token_service
from app.services.user_service import user_service


async def get_user(
  session: SessionDep,
  access_token: str | None = Cookie(default=None),
) -> User:
  if access_token is None:
    raise MissingAccessTokenError()
  payload = access_token_service.decode_and_validate(access_token)

  sub = payload.get('sub')
  if sub is None:
    raise AccessTokenMissingSubError()
  if not isinstance(sub, str):  # Si no es str
    raise AccessTokenInvalidSubError()
  try:
    sub_uuid = uuid.UUID(sub)
  except ValueError:
    raise AccessTokenInvalidSubError()
  user_bd = await user_service.get(session, sub_uuid)

  if user_bd.is_active:
    return user_bd

  if await user_service.is_recoverable(user_bd):
    raise AccountRecoverableError()
  await user_repository.delete(session, user_bd)
  # commit porque nuestra session hace rollback despues de un error y se perdería el delete
  await session.commit()
  raise AccountDeleteError()


UserDep = Annotated[User, Depends(get_user)]


async def get_user_id(user: UserDep) -> uuid.UUID:
  return user.id


UserIdDep = Annotated[uuid.UUID, Depends(get_user_id)]


async def get_admin_user(user: UserDep) -> User:
  if user.email not in get_settings().ADMIN_EMAILS:
    raise AdminPermissionRequiredError()
  return user
