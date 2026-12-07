export interface SectionResponse {
  id: string
  label: string
  professor_name: string | null
  schedule: Record<string, number[]>
}
