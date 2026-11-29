import uuid

from pydantic import BaseModel


class UserResponse(BaseModel):
  model_config = {'from_attributes': True}

  id: uuid.UUID
  email: str
  given_name: str | None = None
  family_name: str | None = None
  picture_url: str | None = None
