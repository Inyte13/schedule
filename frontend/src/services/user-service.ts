import { UserResponse } from '@/types/user'
import { apiFetch } from './api-fetch'

const URL = '/users'

export async function getUsersMe(): Promise<UserResponse> {
  return apiFetch<UserResponse>(`${URL}/me`)
}
