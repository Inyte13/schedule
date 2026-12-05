from uuid import UUID

from app.core.constants import DEFAULT_ACADEMIC_YEAR
from app.core.database import QueryAcademicYear, SessionDep
from app.schemas.section_schema import CombinationsResponse
from app.services.section_service import section_service
from fastapi import APIRouter

router = APIRouter(tags=['Sections'], prefix='/sections')


@router.post(
  '/combinations', status_code=201, response_model=CombinationsResponse
)
async def post(
  session: SessionDep,
  section_ids: list[UUID],
  academic_year: QueryAcademicYear = DEFAULT_ACADEMIC_YEAR,
):
  return await section_service.generate_combinations(
    session, section_ids, academic_year
  )
