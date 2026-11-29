from starlette import status

from app.core.errors.base_error import DomainError


class SectionError(DomainError):
  base_code = 'SECTION_ERROR'


class DuplicateSectionIdsError(SectionError):
  status_code = status.HTTP_422_UNPROCESSABLE_CONTENT
  code = 'DUPLICATE_SECTION_IDS'
  message = 'La lista de secciones contiene IDs repetidos'


class SectionsNotFoundError(SectionError):
  status_code = 404
  code = 'SECTIONS_NOT_FOUND'
  message = 'Una o más secciones no existen'


class LabWithoutCourseError(SectionError):
  status_code = status.HTTP_422_UNPROCESSABLE_CONTENT
  code = 'LAB_WITHOUT_COURSE'
  message = 'Hay secciones de laboratorio sin una sección de su curso'
