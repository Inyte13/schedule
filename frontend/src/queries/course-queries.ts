import { validateRetry } from '@/lib/query-client'
import { getCourses, getSectionsByCourse } from '@/services/course-service'
import { Cycle } from '@/types/course'
import { queryOptions } from '@tanstack/react-query'

export const courseKeys = {
  all: (cycle: Cycle) => ['courses', cycle] as const,
  detail: (id: string, academicYear: number) =>
    ['courses', 'detail', id, academicYear] as const,
}

export function courseAllOptions(cycle: Cycle) {
  return queryOptions({
    queryKey: courseKeys.all(cycle),
    queryFn: () => getCourses(cycle),
    staleTime: 1000 * 60 * 5,
    retry: validateRetry(2),
  })
}

export function courseDetailOptions(id: string, academicYear: number) {
  return queryOptions({
    queryKey: courseKeys.detail(id, academicYear),
    queryFn: () => getSectionsByCourse(id, academicYear),
    staleTime: 1000 * 60 * 5,
    retry: validateRetry(2),
  })
}
