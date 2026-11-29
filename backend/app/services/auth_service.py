from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors.account_error import (
  AccountActiveError,
  AccountDeleteError,
  AccountInactiveError,
  AccountRecoverableError,
)
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.repositories.user_repository import user_repository
from app.services.access_token_service import access_token_service
from app.services.refresh_token_service import refresh_token_service
from app.services.user_service import user_service
from app.utils.google import verify_authorization_code, verify_credential


class AuthService:
  def __init__(self):
    self.user_service = user_service
    self.refresh_token_service = refresh_token_service

  async def login(
    self, session: AsyncSession, authorization_code: str, origin: str
  ) -> User:
    google_user_data = await verify_authorization_code(
      authorization_code, origin
    )
    user_bd = await user_repository.get_by_google(
      session, google_user_data['sub']
    )
    if user_bd is None:
      user_bd = await self.user_service.create(session, google_user_data)
    if user_bd.is_active:
      return user_bd

    if await self.user_service.is_recoverable(user_bd):
      raise AccountRecoverableError()
    await user_repository.delete(session, user_bd)
    # commit porque nuestra session hace rollback despues de un error y se perdería el delete
    await session.commit()
    raise AccountDeleteError()

  async def refresh(
    self, session: AsyncSession, refresh_token_id: str
  ) -> tuple[str, RefreshToken]:
    refresh_token = await self.refresh_token_service.get(
      session, refresh_token_id
    )
    user_bd = await self.user_service.get(session, refresh_token.user_id)
    if user_bd.is_active is False:
      raise AccountInactiveError()

    await self.refresh_token_service.delete(session, refresh_token_id)
    new_access_token = access_token_service.create(user_bd.id)
    new_refresh_token = await self.refresh_token_service.create(
      session, user_bd.id
    )
    return new_access_token, new_refresh_token

  async def reactivate(self, session: AsyncSession, credential: str) -> User:
    google_user_data = await verify_credential(credential)
    user_bd = await self.user_service.get_by_google(
      session, google_user_data['sub']
    )
    if user_bd.is_active:
      raise AccountActiveError()
    if await self.user_service.is_recoverable(user_bd):
      user_bd.is_active = True
      user_bd.deactivated_at = None
      return user_bd
    await user_repository.delete(session, user_bd)
    # commit porque nuestra session hace rollback despues de un error y se perdería el delete
    await session.commit()
    raise AccountDeleteError()

  async def logout(
    self, session: AsyncSession, refresh_token_id: str | None
  ) -> None:
    if refresh_token_id:
      await self.refresh_token_service.revoke(session, refresh_token_id)


auth_service = AuthService()
