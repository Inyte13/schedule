import uuid
from datetime import UTC, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors.auth_error import (
  ExpiredRefreshTokenError,
  MalformedRefreshTokenError,
)
from app.core.errors.generic_error import NotFoundError
from app.models.refresh_token import RefreshToken
from app.repositories.refresh_token_repository import refresh_token_repository


class RefreshTokenService:
  def __init__(self):
    self.repository = refresh_token_repository

  async def create(
    self, session: AsyncSession, user_id: uuid.UUID
  ) -> RefreshToken:
    return await self.repository.create(session, user_id)

  async def get(
    self, session: AsyncSession, refresh_token_id: str
  ) -> RefreshToken:
    try:
      id_uuid = uuid.UUID(refresh_token_id)
    # Porque el de arriba tira ValueError
    except ValueError:
      raise MalformedRefreshTokenError()
    refresh_token = await self.repository.get(session, id_uuid)
    if refresh_token is None:
      raise NotFoundError()
    expires_at = refresh_token.expires_at
    if expires_at < datetime.now(UTC):
      raise ExpiredRefreshTokenError()
    return refresh_token

  async def delete(self, session: AsyncSession, refresh_token_id: str) -> None:
    refresh_token = await self.get(session, refresh_token_id)
    await self.repository.delete(session, refresh_token)

  async def revoke(self, session: AsyncSession, refresh_token_id: str) -> None:
    try:
      id_uuid = uuid.UUID(refresh_token_id)
    except ValueError:
      return
    refresh_token = await self.repository.get(session, id_uuid)
    if refresh_token is not None:
      await self.repository.delete(session, refresh_token)


refresh_token_service = RefreshTokenService()
