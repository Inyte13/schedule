import { CourseYearResponse, CourseResponseDetail, Cycle } from '@/types/course'
import { apiFetch } from './api-fetch'

const URL = '/courses'

export async function getCourses(cycle: Cycle): Promise<CourseYearResponse[]> {
  const params = new URLSearchParams({ cycle: cycle })
  return apiFetch<CourseYearResponse[]>(`${URL}?${params.toString()}`)
}

export async function getSectionsByCourse(
  id: string,
  academicYear: number = 2026
): Promise<CourseResponseDetail> {
  const params = new URLSearchParams({ academic_year: String(academicYear) })
  return apiFetch<CourseResponseDetail>(`${URL}/${id}?${params.toString()}`)
}
