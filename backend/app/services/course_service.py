from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.course_lab_repository import course_lab_repository
from app.repositories.course_repository import course_repository
from app.repositories.section_repository import section_repository
from app.schemas.course_lab_schema import CourseLabResponseDetail
from app.schemas.course_schema import (
  CourseCycleResponse,
  CourseResponse,
  CourseResponseDetail,
  CourseYearResponse,
)
from app.schemas.section_schema import SectionResponse


class CourseService:
  def __init__(self):
    self.repository = course_repository

  async def get_all(
    self, session: AsyncSession, cycle: str
  ) -> CourseCycleResponse:
    courses = await self.repository.get_all(session, cycle)
    labs_ids = await course_lab_repository.get_all(session, cycle)
    years: dict[int, list[CourseResponse]] = {}
    for course in courses:
      years.setdefault(course.year, []).append(
        CourseResponse(
          id=course.id,
          name=course.name,
          credits=course.credits,
          has_lab=course.id in labs_ids,
        )
      )
    return CourseCycleResponse(
      cycle=cycle,
      years=[
        CourseYearResponse(year=year, courses=courses)
        for year, courses in years.items()
      ],
    )

  # schedule: L:1,2;X:1,2,3;V:3,4
  def parse_schedule(self, schedule: str) -> dict[str, list[int]]:
    parsed_schedule: dict[str, list[int]] = {}

    for day_str in schedule.split(";"):
      day, blocks = day_str.split(":")
      parsed_schedule[day] = [int(block) for block in blocks.split(",")]

    return parsed_schedule

  async def get_all_sections(
    self, session: AsyncSession, course_id: UUID, academic_year: int
  ) -> CourseResponseDetail:
    section_schedules = await section_repository.get_all_by_course(
      session, course_id, academic_year
    )
    course_sections: list[SectionResponse] = []
    lab_sections: list[SectionResponse] = []

    for section, section_schedule in section_schedules:
      section_response = SectionResponse(
        id=section.id,
        label=section.label,
        professor_name=section_schedule.professor_name,
        schedule=self.parse_schedule(section_schedule.schedule),
      )
      if section.course_lab_id is None:
        course_sections.append(section_response)
      else:
        lab_sections.append(section_response)

    return CourseResponseDetail(
      sections=course_sections,
      lab=(
        CourseLabResponseDetail(sections=lab_sections) if lab_sections else None
      ),
    )


course_service = CourseService()
