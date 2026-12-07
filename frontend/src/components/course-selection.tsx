import { courseAllOptions } from '@/queries/course-queries'
import { usePeriodStore } from '@/stores/period-store'
import { useQuery } from '@tanstack/react-query'
import { FlaskConical, Loader2 } from 'lucide-react'
import { YEAR_LABELS } from '@/lib/constants'
import { Field, FieldContent, FieldLabel, FieldTitle } from './ui/field'
import { Checkbox } from './ui/checkbox'
import { Fragment, useState } from 'react'

export function CourseSelection() {
  const cycle = usePeriodStore(state => state.cycle)
  const { data, isPending, isError, error } = useQuery(courseAllOptions(cycle))

  const [selectedCourses, setSelectedCourses] = useState<Set<string>>(new Set())
  const toggleCourse = (id: string) => {
    setSelectedCourses(selectedCourses => {
      const copy = new Set(selectedCourses)
      if (copy.has(id)) {
        copy.delete(id)
      } else copy.add(id)
      return copy
    })
  }

  const toggleYear = (ids: string[]) => {
    setSelectedCourses(selectedCourses => {
      const copy = new Set(selectedCourses)
      if (ids.every(id => selectedCourses.has(id))) {
        ids.forEach(id => copy.delete(id))
      } else {
        ids.forEach(id => copy.add(id))
      }
      return copy
    })
  }

  return (
    <div className='flex h-1/2 w-1/6 flex-col gap-y-4'>
      {isPending || isError || data.length === 0 ? (
        <div className='bg-card border-border flex flex-1 flex-col items-center justify-center rounded-lg border'>
          {isPending ? (
            <Loader2 className='animate-spin' />
          ) : isError ? (
            <p>{error.message}</p>
          ) : (
            <p className='text-md'>No se encontraron cursos</p>
          )}
        </div>
      ) : (
        <section className='bg-card border-border flex min-h-0 flex-1 flex-col gap-y-2 overflow-y-auto rounded-lg border p-2'>
          {data.map(({ year, courses }) => {
            const selectedCount = courses.filter(course =>
              selectedCourses.has(course.id)
            ).length
            const allSelected = selectedCount === courses.length
            return (
              <Fragment key={year}>
                <FieldLabel className='border-primary/70'>
                  <Field orientation='horizontal'>
                    <Checkbox
                      checked={allSelected}
                      indeterminate={selectedCount > 0 && !allSelected}
                      onCheckedChange={() =>
                        toggleYear(courses.map(course => course.id))
                      }
                    />
                    <FieldTitle>{YEAR_LABELS[year]}</FieldTitle>
                  </Field>
                </FieldLabel>

                <ul className='border-border flex flex-col rounded-lg border'>
                  {courses.map(course => (
                    <li
                      key={course.id}
                      className='border-border not-last:border-b first:*:data-[slot=field-label]:rounded-t-lg! last:*:data-[slot=field-label]:rounded-b-lg!'
                    >
                      <FieldLabel className='has-data-checked:border-border rounded-none! border-0!'>
                        <Field orientation='horizontal'>
                          <Checkbox
                            checked={selectedCourses.has(course.id)}
                            onCheckedChange={() => toggleCourse(course.id)}
                          />
                          <FieldContent className='min-w-0'>
                            <FieldTitle className='min-w-0 uppercase'>
                              <span className='truncate'>{course.name}</span>
                              {course.has_lab && (
                                <FlaskConical
                                  className='text-primary'
                                  size={20}
                                />
                              )}
                              <p className='text-muted-foreground ml-auto text-xs'>
                                {course.credits}
                              </p>
                            </FieldTitle>
                          </FieldContent>
                        </Field>
                      </FieldLabel>
                    </li>
                  ))}
                </ul>
              </Fragment>
            )
          })}
        </section>
      )}
    </div>
  )
}
