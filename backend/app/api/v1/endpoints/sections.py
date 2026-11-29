from uuid import UUID

from app.core.database import SessionDep
from app.schemas.section_schema import CombinationsResponse
from app.services.section_service import section_service
from fastapi import APIRouter

router = APIRouter(tags=['Sections'], prefix='/sections')


@router.post(
  '/combinations', status_code=201, response_model=CombinationsResponse
)
async def post(session: SessionDep, section_ids: list[UUID]):
  return await section_service.generate_combinations(session, section_ids)
