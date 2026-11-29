from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.course import Course
from app.models.course_lab import CourseLab


class CourseLabRepository:
  async def get_all(self, session: AsyncSession, cycle: str) -> Sequence[UUID]:
    statement = (
      select(CourseLab.course_id)
      .join(Course, Course.id == CourseLab.course_id)
      .where(Course.cycle == cycle)
    )
    result = await session.execute(statement)
    return result.scalars().all()


course_lab_repository = CourseLabRepository()
