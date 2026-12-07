import { validateRetry } from '@/lib/query-client'
import { getUsersMe } from '@/services/user-service'
import { queryOptions } from '@tanstack/react-query'

export const userKeys = {
  me: () => ['users'] as const,
}

export function userMeOptions() {
  return queryOptions({
    queryKey: userKeys.me(),
    queryFn: () => getUsersMe(),
    staleTime: 1000 * 60 * 5,
    retry: validateRetry(1),
  })
}
