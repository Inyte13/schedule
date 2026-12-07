export const BASE_URL = import.meta.env.VITE_API_URL || ''
export const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID
export const GRANULARITY_MINUTES = 30
export const GRANULARITY_HOURS = GRANULARITY_MINUTES / 60
export const YEARS = []
export const YEAR_LABELS: Record<number, string> = {
  1: 'PRIMER AÑO',
  2: 'SEGUNDO AÑO',
  3: 'TERCER AÑO',
  4: 'CUARTO AÑO',
  5: 'QUINTO AÑO',
}
export const CYCLES = ['A', 'B'] as const
export const MIN_ACADEMIC_YEAR = 2026
export const DEFAULT_ACADEMIC_YEAR = 2026
export const MAX_ACADEMIC_YEAR = 2026
export const DEFAULT_CYCLE = 'A'
export const ROUTES = {
  home: '/',
  login: '/login',
  reactivate: '/reactivate',
  notFound: '/404',
} as const
