import asyncio
from collections.abc import Sequence
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors.section_error import (
  DuplicateSectionIdsError,
  LabWithoutCourseError,
  SectionsNotFoundError,
)
from app.domain.scheduling.solver import solve
from app.models.section import Section
from app.repositories.section_repository import section_repository


class SectionService:
  def __init__(self):
    self.repository = section_repository

  async def get_by_ids(
    self, session: AsyncSession, section_ids: list[UUID]
  ) -> Sequence[Section]:
    if len(set(section_ids)) != len(section_ids):
      raise DuplicateSectionIdsError()
    sections = await self.repository.get_by_ids(session, section_ids)
    if len(sections) != len(section_ids):
      raise SectionsNotFoundError()

    theory_course_ids = {
      section.course_id for section in sections if section.course_lab_id is None
    }
    for section in sections:
      if (
        section.course_lab_id is not None
        and section.course_id not in theory_course_ids
      ):
        raise LabWithoutCourseError()
    return sections

  def build_course_sections_schedule(
    self, sections: Sequence[Section]
  ) -> dict[UUID, list[tuple[UUID, str]]]:
    course_sections_schedule: dict[UUID, list[tuple[UUID, str]]] = {}
    for section in sections:
      key = (
        section.course_lab_id
        if section.course_lab_id is not None
        else section.course_id
      )
      course_sections_schedule.setdefault(key, []).append(
        (section.id, section.schedule)
      )
    return course_sections_schedule

  async def generate_combinations(
    self, session: AsyncSession, section_ids: list[UUID]
  ) -> list[tuple[UUID, ...]]:
    sections = await self.get_by_ids(session, section_ids)
    course_sections_schedule = self.build_course_sections_schedule(sections)
    return await asyncio.to_thread(solve, course_sections_schedule)


section_service = SectionService()
