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
    self, session: AsyncSession, section_ids: list[UUID], academic_year: int
  ) -> Sequence[tuple[Section, str]]:
    if len(set(section_ids)) != len(section_ids):
      raise DuplicateSectionIdsError()
    sections_schedule = await self.repository.get_by_ids(
      session, section_ids, academic_year
    )
    if len(sections_schedule) != len(section_ids):
      raise SectionsNotFoundError()

    theory_course_ids = {
      section.course_id
      for section, _ in sections_schedule
      if section.course_lab_id is None
    }
    for section, _ in sections_schedule:
      if (
        section.course_lab_id is not None
        and section.course_id not in theory_course_ids
      ):
        raise LabWithoutCourseError()
    return sections_schedule

  def build_course_sections_schedule(
    self, sections_schedule: Sequence[tuple[Section, str]]
  ) -> dict[UUID, list[tuple[UUID, str]]]:
    course_sections_schedule: dict[UUID, list[tuple[UUID, str]]] = {}
    for section, schedule in sections_schedule:
      key = (
        section.course_lab_id
        if section.course_lab_id is not None
        else section.course_id
      )
      course_sections_schedule.setdefault(key, []).append(
        (section.id, schedule)
      )
    return course_sections_schedule

  async def generate_combinations(
    self, session: AsyncSession, section_ids: list[UUID], academic_year: int
  ) -> list[tuple[UUID, ...]]:
    sections_schedule = await self.get_by_ids(
      session, section_ids, academic_year
    )
    course_sections_schedule = self.build_course_sections_schedule(
      sections_schedule
    )
    return await asyncio.to_thread(solve, course_sections_schedule)


section_service = SectionService()
