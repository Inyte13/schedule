import { CYCLES } from '@/lib/constants'
import { CourseLabResponseDetail } from './course-lab'
import { SectionResponse } from './section'

export interface CourseResponse {
  id: string
  name: string
  credits: number
  has_lab: boolean
}
export interface CourseYearResponse {
  year: number
  courses: CourseResponse[]
}

export type Cycle = (typeof CYCLES)[number]

export interface CourseResponseDetail {
  sections: SectionResponse[]
  lab: CourseLabResponseDetail | null
}
