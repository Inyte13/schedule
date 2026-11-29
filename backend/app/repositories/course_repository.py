from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.course import Course


class CourseRepository:
  async def get_all(
    self, session: AsyncSession, cycle: str
  ) -> Sequence[Course]:
    statement = (
      select(Course)
      .where(Course.cycle == cycle)
      .order_by(Course.year.asc(), Course.credits.desc(), Course.name.asc())
    )
    result = await session.execute(statement)
    return result.scalars().all()


course_repository = CourseRepository()
