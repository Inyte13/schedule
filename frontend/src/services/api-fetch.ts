import { BASE_URL } from '@/lib/constants'
import { ApiError, NetworkError } from './errors'
import { BASE_CODES } from './exceptions'
import { refresh } from './auth-service'

let refreshPromise: Promise<void> | null = null

function singleRefresh(): Promise<void> {
  if (refreshPromise === null) {
    refreshPromise = refresh().finally(() => {
      refreshPromise = null
    })
  }
  return refreshPromise
}

export async function apiFetch<T>(
  path: string,
  options?: RequestInit
): Promise<T> {
  return apiFetchRefresh(path, true, options)
}

export async function apiFetchRefresh<T>(
  path: string,
  retry: boolean,
  options?: RequestInit
): Promise<T> {
  let res
  try {
    res = await fetch(`${BASE_URL}${path}`, {
      ...options,
      credentials: 'include',
      headers: {
        ...(options?.body && { 'Content-Type': 'application/json' }),
        ...options?.headers,
      },
    })
  } catch {
    throw new NetworkError()
  }

  if (!res.ok) {
    let payload
    try {
      payload = await res.json()
    } catch {
      payload = { code: 'UNKNOWN_ERROR', message: 'Error desconocido' }
    }

    const error = new ApiError(
      res.status,
      payload.base_code,
      payload.code,
      payload.message
    )
    if (retry && error.baseCode === BASE_CODES.invalidAccessToken) {
      await singleRefresh()
      return apiFetchRefresh<T>(path, false, options)
    }
    throw error
  }

  if (res.status === 204) return undefined as T
  return res.json()
}
