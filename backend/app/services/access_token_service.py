import uuid
from datetime import UTC, datetime, timedelta

# Any, para que pueda ser datetime
from typing import Any

from jose import JWTError, jwt

from app.core.constants import JWT_ALGORITHM
from app.core.errors.auth_error import InvalidAccessTokenError
from app.core.settings import get_settings


class AccessTokenService:
  def create(self, user_id: uuid.UUID) -> str:
    payload: dict[str, Any] = {'sub': str(user_id)}
    payload['exp'] = datetime.now(UTC) + timedelta(
      minutes=get_settings().ACCESS_TOKEN_DURATION_MINUTES
    )
    return jwt.encode(
      payload, get_settings().SECRET_KEY, algorithm=JWT_ALGORITHM
    )

  def decode_and_validate(self, token: str) -> dict[str, Any]:
    try:
      return jwt.decode(
        token, get_settings().SECRET_KEY, algorithms=[JWT_ALGORITHM]
      )
    except JWTError:
      raise InvalidAccessTokenError()


access_token_service = AccessTokenService()
