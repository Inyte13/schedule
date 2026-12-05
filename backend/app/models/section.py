import uuid

from sqlalchemy import ForeignKey, ForeignKeyConstraint, String, UniqueConstraint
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
    # Para que exista unicidad por laboratorio
    UniqueConstraint(
      'course_id',
      'course_lab_id',
      'label',
      name='uq_section_course_component_label',
      postgresql_nulls_not_distinct=True,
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
