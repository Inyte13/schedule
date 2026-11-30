import uuid

from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StudyPlan(Base):
  __tablename__ = 'study_plans'
  id: Mapped[uuid.UUID] = mapped_column(
    primary_key=True,
    default=uuid.uuid4,
  )
  year: Mapped[int] = mapped_column(unique=True)
