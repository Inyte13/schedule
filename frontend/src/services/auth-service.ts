import { UserResponse } from '@/types/user'
import { apiFetch, apiFetchRefresh } from './api-fetch'

const URL = '/auth'

export async function login(authorizationCode: string): Promise<UserResponse> {
  return apiFetch<UserResponse>(`${URL}/login`, {
    method: 'POST',
    body: JSON.stringify({ authorization_code: authorizationCode }),
  })
}

export async function refresh(): Promise<void> {
  return apiFetchRefresh<void>(`${URL}/refresh`, false, {
    method: 'POST',
  })
}
