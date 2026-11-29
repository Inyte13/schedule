import uuid
from collections.abc import Mapping
from datetime import UTC, datetime, timedelta
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import (
  GRACE_PERIOD_DAYS,
)
from app.core.errors.generic_error import NotFoundError
from app.models.user import User
from app.repositories.user_repository import user_repository


class UserService:
  def __init__(self):
    self.repository = user_repository

  async def get(self, session: AsyncSession, id: uuid.UUID) -> User:
    user = await self.repository.get(session, id)
    if user is None:
      raise NotFoundError()
    return user

  async def get_by_google(self, session: AsyncSession, google_id: str) -> User:
    user = await user_repository.get_by_google(session, google_id)
    if user is None:
      raise NotFoundError()
    return user

  async def create(
    self, session: AsyncSession, google_user_data: Mapping[str, Any]
  ) -> User:
    new_user = User(
      google_id=google_user_data['sub'],
      email=google_user_data['email'],
      email_verified=google_user_data['email_verified'],
      given_name=google_user_data.get('given_name'),
      family_name=google_user_data.get('family_name'),
      picture_url=google_user_data.get('picture'),
      default_activity_id=None,
    )
    user_bd = await self.repository.create(session, new_user)
    return user_bd

  async def is_recoverable(self, user: User) -> bool:
    assert user.deactivated_at is not None
    return datetime.now(UTC) < (
      user.deactivated_at + timedelta(days=GRACE_PERIOD_DAYS)
    )

  async def delete(self, session: AsyncSession, id: uuid.UUID) -> None:
    user_update = await self.get(session, id)
    await self.repository.delete(session, user_update)


user_service = UserService()
