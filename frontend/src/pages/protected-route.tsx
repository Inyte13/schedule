import { ROUTES } from '@/lib/constants'
import { userMeOptions } from '@/queries/user-queries'
import { BASE_CODES } from '@/services/exceptions'
import { useQuery } from '@tanstack/react-query'
import { Loader2 } from 'lucide-react'
import { Navigate, Outlet, useLocation } from 'react-router'

export function ProtectedRoute() {
  const { isPending, isError, error } = useQuery(userMeOptions())
  const location = useLocation()
  if (isPending) {
    return (
      <main className='flex flex-1 items-center justify-center p-4'>
        <Loader2 className='animate-spin' />
      </main>
    )
  }
  if (isError) {
    if (
      error.baseCode === BASE_CODES.invalidAccessToken ||
      error.baseCode === BASE_CODES.invalidRefreshToken ||
      error.code === BASE_CODES.accountError.codes.deleted ||
      error.baseCode === BASE_CODES.notFound
    ) {
      return <Navigate to={ROUTES.login} state={location.pathname} replace />
    }
    if (
      error.code === BASE_CODES.accountError.codes.recoverable ||
      error.code === BASE_CODES.accountError.codes.inactive
    ) {
      return (
        <Navigate to={ROUTES.reactivate} state={location.pathname} replace />
      )
    }
  }

  return <Outlet />
}
