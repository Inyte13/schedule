from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.section import Section
from app.models.section_professor import SectionProfessor


class SectionRepository:
  async def get_all_by_course(
    self, session: AsyncSession, course_id: UUID, academic_year: int
  ) -> Sequence[tuple[Section, str | None]]:
    statement = (
      select(Section, SectionProfessor.professor_name)
      .where(Section.course_id == course_id)
      .outerjoin(
        SectionProfessor,
        and_(
          SectionProfessor.section_id == Section.id,
          SectionProfessor.academic_year == academic_year,
        ),
      )
      .order_by(Section.course_lab_id.is_not(None).asc(), Section.label.asc())
    )
    result = await session.execute(statement)
    return result.all()

  async def get_by_ids(
    self, session: AsyncSession, section_ids: list[UUID]
  ) -> Sequence[Section]:
    statement = select(Section).where(Section.id.in_(section_ids))
    result = await session.execute(statement)
    return result.scalars().all()


section_repository = SectionRepository()
