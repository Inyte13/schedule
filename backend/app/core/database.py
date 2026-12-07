from typing import Annotated

from fastapi import Depends, Query
from sqlalchemy.ext.asyncio import (
  AsyncSession,
  async_sessionmaker,
  create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from app.core.constants import MAX_ACADEMIC_YEAR, MIN_ACADEMIC_YEAR
from app.core.settings import get_settings


class Base(DeclarativeBase):
  pass


engine = create_async_engine(
  get_settings().DATABASE_URL,
  echo=False,
  pool_pre_ping=True,  # Verifica la conexión antes de usarla, si está caída la descarta y abre una nueva en su lugar
)

SessionFactory = async_sessionmaker(
  engine, class_=AsyncSession, expire_on_commit=False
)


async def get_session():
  async with SessionFactory() as session:
    try:
      yield session
      await session.commit()
    except Exception:
      await session.rollback()
      raise


SessionDep = Annotated[AsyncSession, Depends(get_session)]

QueryAcademicYear = Annotated[
  int,
  Query(ge=MIN_ACADEMIC_YEAR, le=MAX_ACADEMIC_YEAR),
]
