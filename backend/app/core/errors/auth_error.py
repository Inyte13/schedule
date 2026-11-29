from starlette import status

from app.core.constants import BASE_ERRORS
from app.core.errors.base_error import AuthError


class InvalidAccessTokenError(AuthError):
  status_code = status.HTTP_401_UNAUTHORIZED
  base_code = 'INVALID_ACCESS_TOKEN'
  code = 'INVALID_ACCESS_TOKEN'
  message = BASE_ERRORS.get('INVALID_ACCESS_TOKEN')


class InvalidRefreshTokenError(AuthError):
  status_code = status.HTTP_401_UNAUTHORIZED
  base_code = 'INVALID_REFRESH_TOKEN'
  code = 'INVALID_REFRESH_TOKEN'
  message = BASE_ERRORS.get('INVALID_REFRESH_TOKEN')


class InvalidGoogleTokenError(AuthError):
  status_code = status.HTTP_401_UNAUTHORIZED
  base_code = 'INVALID_GOOGLE_TOKEN'
  code = 'INVALID_GOOGLE_TOKEN'
  message = 'Token de Google inválido'


class MalformedAccessTokenError(InvalidAccessTokenError):
  code = 'MALFORMED_ACCESS_TOKEN'
  message = 'Access token malformado'


class MissingAccessTokenError(InvalidAccessTokenError):
  code = 'MISSING_ACCESS_TOKEN'
  message = 'No se envió el access token'


class AccessTokenMissingSubError(InvalidAccessTokenError):
  code = 'ACCESS_TOKEN_MISSING_ID'
  message = 'Access token sin id'


class AccessTokenInvalidSubError(InvalidAccessTokenError):
  code = 'ACCESS_TOKEN_INVALID_ID'
  message = 'Access token con id inválido'


class MalformedRefreshTokenError(InvalidRefreshTokenError):
  code = 'MALFORMED_REFRESH_TOKEN'
  message = 'Refresh token malformado'


class ExpiredRefreshTokenError(InvalidRefreshTokenError):
  code = 'EXPIRED_REFRESH_TOKEN'
  message = 'Refresh token expirado'


class MissingRefreshTokenError(InvalidRefreshTokenError):
  code = 'MISSING_REFRESH_TOKEN'
  message = 'No se envió el refresh token'
