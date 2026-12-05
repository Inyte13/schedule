import uuid

from pydantic_extra_types import Color
from sqlalchemy import ForeignKey, PrimaryKeyConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.types import ColorType


class UserScheduleSection(Base):
  __tablename__ = 'user_schedule_sections'
  __table_args__ = (PrimaryKeyConstraint('user_schedule_id', 'section_id'),)
  user_schedule_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('user_schedules.id', ondelete='CASCADE')
  )
  section_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('sections.id', ondelete='CASCADE')
  )
  color: Mapped[Color] = mapped_column(ColorType())
