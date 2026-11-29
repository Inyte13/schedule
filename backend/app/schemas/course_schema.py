import uuid

from pydantic import BaseModel

from app.schemas.course_lab_schema import (
  CourseLabResponseDetail,
)
from app.schemas.section_schema import SectionResponse


class CourseResponse(BaseModel):
  model_config = {'from_attributes': True}
  id: uuid.UUID
  name: str
  credits: int
  has_lab: bool


class CourseResponseDetail(BaseModel):
  model_config = {'from_attributes': True}
  sections: list[SectionResponse]
  lab: CourseLabResponseDetail | None = None


class CourseYearResponse(BaseModel):
  model_config = {'from_attributes': True}
  year: int
  courses: list[CourseResponse]


class CourseCycleResponse(BaseModel):
  model_config = {'from_attributes': True}
  cycle: str
  years: list[CourseYearResponse]
