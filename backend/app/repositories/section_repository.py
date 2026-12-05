from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.section import Section
from app.models.section_schedule import SectionSchedule


class SectionRepository:
  async def get_all_by_course(
    self, session: AsyncSession, course_id: UUID, academic_year: int
  ) -> Sequence[tuple[Section, SectionSchedule]]:
    statement = (
      select(Section, SectionSchedule)
      .where(Section.course_id == course_id)
      .join(
        SectionSchedule,
        and_(
          SectionSchedule.section_id == Section.id,
          SectionSchedule.academic_year == academic_year,
        ),
      )
      .order_by(Section.course_lab_id.is_not(None).asc(), Section.label.asc())
    )
    result = await session.execute(statement)
    return result.all()

  async def get_by_ids(
    self, session: AsyncSession, section_ids: list[UUID], academic_year: int
  ) -> Sequence[tuple[Section, str]]:
    statement = (
      select(Section, SectionSchedule.schedule)
      .where(Section.id.in_(section_ids))
      .join(
        SectionSchedule,
        and_(
          SectionSchedule.section_id == Section.id,
          SectionSchedule.academic_year == academic_year,
        ),
      )
    )
    result = await session.execute(statement)
    return result.all()


section_repository = SectionRepository()
