from app.api.dependencies import UserDep
from app.core.database import SessionDep
from app.repositories.user_repository import user_repository
from app.schemas.user_schema import UserResponse
from fastapi import APIRouter, Response

router = APIRouter(tags=['Users'], prefix='/users')


@router.get('/me', response_model=UserResponse)
async def get(user: UserDep):
  return user


@router.delete('/me', status_code=204)
async def deactivate(session: SessionDep, user: UserDep, response: Response):
  await user_repository.deactivate(session, user)
  response.delete_cookie('access_token', path='/')
  response.delete_cookie('refresh_token_id', path='/')
