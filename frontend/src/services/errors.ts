export class ApiError extends Error {
  statusCode: number
  baseCode: string
  code: string

  constructor(
    statusCode: number,
    baseCode: string,
    code: string,
    message: string
  ) {
    super()
    this.name = 'ApiError'
    this.statusCode = statusCode
    this.baseCode = baseCode
    this.code = code
    this.message = message
  }
}

export class NetworkError extends Error {
  constructor() {
    super()
    this.name = 'NetworkError'
    this.message = 'No pudimos conectar con el servidor'
  }
}
