import uuid

from sqlalchemy import ForeignKey, ForeignKeyConstraint, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Section(Base):
  __tablename__ = 'sections'
  __table_args__ = (
    ForeignKeyConstraint(
      # Esta tabla
      ['course_lab_id', 'course_id'],
      # course_labs
      ['course_labs.id', 'course_labs.course_id'],
      ondelete='CASCADE',
    ),
  )
  id: Mapped[uuid.UUID] = mapped_column(
    primary_key=True,
    default=uuid.uuid4,
  )
  course_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('courses.id', ondelete='CASCADE')
  )
  course_lab_id: Mapped[uuid.UUID | None]
  label: Mapped[str] = mapped_column(String(1))
  professor_name: Mapped[str] = mapped_column(String(150))
  schedule: Mapped[str] = mapped_column(String(255))
