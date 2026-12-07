import { Header } from '@/components/header'
import { Button } from '@/components/ui/button'
import { ROUTES } from '@/lib/constants'
import { useLogin } from '@/mutations/auth-mutations'
import { useGoogleLogin } from '@react-oauth/google'
import { useLocation } from 'react-router'
import googleIcon from '@/assets/google.svg'
import { Loader2 } from 'lucide-react'

export function Login() {
  const location = useLocation()
  const state = location.state as string | null
  const { mutate, isPending, isError, error } = useLogin(state ?? ROUTES.home)
  const googleLogin = useGoogleLogin({
    flow: 'auth-code',
    scope: 'openid email profile',
    onSuccess: ({ code }) => mutate(code),
  })
  return (
    <>
      <Header />
      <main className='flex flex-1 justify-center p-4 pt-[20vh]'>
        <section className='flex w-full max-w-90 flex-col gap-y-6'>
          <h1 className='self-center text-2xl font-semibold'>Iniciar Sesión</h1>
          <Button variant='secondary' onClick={googleLogin}>
            {isPending ? (
              <Loader2 className='animate-spin' />
            ) : (
              <>
                <img src={googleIcon} />
                Continuar con Google
              </>
            )}
          </Button>
          {/* {isError &&
            !(
              error instanceof ApiError &&
              error.code === BASE_CODES.accountError.codes.recoverable
            ) && <p>{error.message}</p>} */}
        </section>
      </main>
    </>
  )
}
