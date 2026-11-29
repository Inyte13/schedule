from starlette import status

from app.core.errors.base_error import DomainError


class AccountError(DomainError):
  base_code = 'ACCOUNT_ERROR'


class AdminPermissionRequiredError(DomainError):
  base_code = 'ADMIN_ERROR'
  status_code = status.HTTP_403_FORBIDDEN
  code = 'ADMIN_PERMISSION_REQUIRED'
  message = 'No tienes permisos de administrador'


class AccountRecoverableError(AccountError):
  status_code = status.HTTP_401_UNAUTHORIZED
  code = 'ACCOUNT_RECOVERABLE'
  message = 'La cuenta puede recuperarse'


class AccountDeleteError(AccountError):
  status_code = 404
  code = 'ACCOUNT_DELETED'
  message = 'Cuenta eliminada, regístrese de nuevo'


class AccountInactiveError(AccountError):
  status_code = status.HTTP_401_UNAUTHORIZED
  code = 'ACCOUNT_INACTIVE'
  message = 'Cuenta desactivada'


class AccountActiveError(AccountError):
  status_code = status.HTTP_409_CONFLICT
  code = 'ACCOUNT_ALREADY_ACTIVE'
  message = 'Cuenta activa'
