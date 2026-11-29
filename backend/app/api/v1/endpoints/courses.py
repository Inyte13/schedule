import uuid
from typing import Literal

from app.core.database import SessionDep
from app.schemas.course_schema import CourseCycleResponse, CourseResponseDetail
from app.services.course_service import course_service
from fastapi import APIRouter

router = APIRouter(tags=['Courses'], prefix='/courses')


@router.get('', response_model=CourseCycleResponse)
async def get_all(session: SessionDep, cycle: Literal['A', 'B']):
  return await course_service.get_all(session, cycle)


@router.get('/{id}', response_model=CourseResponseDetail)
async def get_all_sections(session: SessionDep, id: uuid.UUID):
  return await course_service.get_all_sections(session, id)
