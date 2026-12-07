import { login, refresh } from '@/services/auth-service'
import { useMutation } from '@tanstack/react-query'
import { useNavigate } from 'react-router'

export function useLogin(state: string) {
  const navigate = useNavigate()
  return useMutation({
    mutationFn: (authorizationCode: string) => login(authorizationCode),
    onSuccess: () => {
      navigate(state, { replace: true })
    },
    // onError: error => {
    //   if (
    //     error instanceof ApiError &&
    //     error.code === BASE_CODES.accountError.codes.recoverable
    //   ) {
    //     navigate(ROUTES.reactivate)
    //   }
    // },
  })
}

// Como es httpOnly, no lo pasa el navegador
export function useRefresh() {
  return useMutation({
    mutationFn: refresh,
  })
}
