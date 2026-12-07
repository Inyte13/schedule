import { ApiError, NetworkError } from '@/services/errors'
import { useErrorStore } from '@/stores/error-store'
import { MutationCache, QueryCache, QueryClient } from '@tanstack/react-query'

function handleError(error: unknown) {
  if (
    error instanceof NetworkError ||
    (error instanceof ApiError &&
      (error.statusCode === 500 ||
        error.statusCode === 502 ||
        error.statusCode === 503))
  ) {
    useErrorStore.getState().setMessage(error.message)
  }
}

export const queryClient = new QueryClient({
  queryCache: new QueryCache({ onError: handleError }),
  mutationCache: new MutationCache({ onError: handleError }),
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60, // 1 minute, default: 0, tiempo en el que se considera fresco la data
      // gcTime: 1000 * 60 * 5, // 5 minutes, garbage collection, se reinicia el temporizador cada vez que no se usa
      retry: 0, // Intentos por si falla
      // refetchOnWindowFocus: true,
      // refetchOnReconnect: true,
    },
  },
})

export function validateRetry(nroReintentos: number) {
  // La fn que llama tanstack cada vez que incrementa intentos
  return (failureCount: number, error: ApiError) => {
    // failureCount: el contador de tanstack lo maneja y se autoincrementa, empieza en 1
    if (nroReintentos < 1) return false
    if (400 <= error.statusCode && error.statusCode < 500) {
      return false
    }
    return failureCount < nroReintentos
  }
}
