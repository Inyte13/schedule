import uuid
from collections.abc import Sequence
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
  async def create(  # type: ignore
    self, session: AsyncSession, user: User
  ) -> User:
    session.add(user)
    await session.flush()
    await session.refresh(user)
    return user

  async def get(  # type: ignore
    self, session: AsyncSession, id: uuid.UUID
  ) -> User | None:
    return await session.get(User, id)

  async def get_all(self, session: AsyncSession) -> Sequence[User]:
    result = await session.execute(select(User))
    return result.scalars().all()

  async def get_by_google(
    self, session: AsyncSession, google_id: str
  ) -> User | None:
    statement = select(User).where(User.google_id == google_id)
    result = await session.execute(statement)
    return result.scalar_one_or_none()

  async def deactivate(self, session: AsyncSession, user: User) -> User:
    user.is_active = False
    user.deactivated_at = datetime.now(UTC)
    await session.flush()
    return user

  async def delete(self, session: AsyncSession, user: User) -> None:
    await session.delete(user)


user_repository = UserRepository()
