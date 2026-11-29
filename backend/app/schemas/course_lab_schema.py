from pydantic import BaseModel

from app.schemas.section_schema import SectionResponse


class CourseLabResponseDetail(BaseModel):
  model_config = {'from_attributes': True}
  sections: list[SectionResponse]
