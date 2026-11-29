import uuid

from pydantic import BaseModel


class SectionResponse(BaseModel):
  model_config = {'from_attributes': True}
  id: uuid.UUID
  label: str
  professor_name: str
  schedule: dict[str, list[int]]

class CombinationsResponse(BaseModel):
  model_config = {'from_attributes': True}
  combinations: list[list[uuid.UUID]]


