import { ROUTES } from '@/lib/constants'
import { userMeOptions } from '@/queries/user-queries'
import { BASE_CODES } from '@/services/exceptions'
import { useQuery } from '@tanstack/react-query'
import { Navigate, Outlet, useLocation } from 'react-router'

export function GuestRoute() {
  const { isError, error, isSuccess } = useQuery(userMeOptions())
  const location = useLocation()
  const state = location.state as string | null
  if (isError) {
    if (error.code === BASE_CODES.accountError.codes.recoverable) {
      return (
        <Navigate to={ROUTES.reactivate} state={location.pathname} replace />
      )
    }
  }
  if (isSuccess) {
    return <Navigate to={state ?? ROUTES.home} replace />
  }

  return <Outlet />
}
