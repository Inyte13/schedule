import { Route, Routes } from 'react-router'
import { QueryClientProvider } from '@tanstack/react-query'
import { ReactQueryDevtools } from '@tanstack/react-query-devtools'
import { Home } from './pages/home'
import { queryClient } from './lib/query-client'
import { ROUTES } from './lib/constants'
import { useErrorStore } from './stores/error-store'
import { ErrorScreen } from './components/error-screen'

export function App() {
  const message = useErrorStore(state => state.message)
  return (
    <QueryClientProvider client={queryClient}>
      <div className='flex h-screen flex-col'>
        {message ? (
          <ErrorScreen message={message} />
        ) : (
          <Routes>
            <Route path={ROUTES.home} element={<Home />} />
          </Routes>
        )}
      </div>
      <ReactQueryDevtools initialIsOpen={false} />
    </QueryClientProvider>
  )
}
