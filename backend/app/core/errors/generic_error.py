from starlette import status

from app.core.errors.base_error import DomainError


class NotFoundError(DomainError):
  status_code = 404
  base_code = 'NOT_FOUND'
  code = 'NOT_FOUND'
  message = 'No se encontró'


class ConflictError(DomainError):
  status_code = 409
  base_code = 'CONFLICT'
  code = 'CONFLICT'
  message = 'Ocurrió un conflicto'


class InvalidDateRangeError(DomainError):
  status_code = status.HTTP_400_BAD_REQUEST
  base_code = 'INVALID_DATE_RANGE'
  code = 'INVALID_DATE_RANGE'
  message = 'Fecha inválida'
