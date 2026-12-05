import uuid

from sqlalchemy import ForeignKey, PrimaryKeyConstraint, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SectionSchedule(Base):
  __tablename__ = 'section_schedules'
  __table_args__ = (PrimaryKeyConstraint('section_id', 'academic_year'),)
  section_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('sections.id', ondelete='CASCADE')
  )
  academic_year: Mapped[int]
  professor_name: Mapped[str | None] = mapped_column(String(150))
  schedule: Mapped[str] = mapped_column(String(255))