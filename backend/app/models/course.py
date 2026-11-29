import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Course(Base):
  __tablename__ = 'courses'
  id: Mapped[uuid.UUID] = mapped_column(
    primary_key=True,
    default=uuid.uuid4,
  )
  study_plan_id: Mapped[uuid.UUID] = mapped_column(
    ForeignKey('study_plans.id', ondelete='CASCADE')
  )
  code: Mapped[str] = mapped_column(String(7))
  name: Mapped[str] = mapped_column(String(150))
  year: Mapped[int]
  cycle: Mapped[str] = mapped_column(String(1))
  credits: Mapped[int]
