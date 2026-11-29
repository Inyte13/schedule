import uuid

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CourseLab(Base):
  __tablename__ = 'course_labs'
  __table_args__ = (
    UniqueConstraint('id', 'course_id', name='uq_course_lab_id_course_id'),
  )
  # Porque para "solve()" necesita un id
  id: Mapped[uuid.UUID] = mapped_column(
    primary_key=True,
    default=uuid.uuid4,
  )
  course_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('courses.id', ondelete='CASCADE'), unique=True
  )
