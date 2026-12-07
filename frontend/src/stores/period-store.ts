import {
  CYCLES,
  DEFAULT_ACADEMIC_YEAR,
  DEFAULT_CYCLE,
  MAX_ACADEMIC_YEAR,
  MIN_ACADEMIC_YEAR,
} from '@/lib/constants'
import { Cycle } from '@/types/course'
import { create } from 'zustand'

export interface PeriodState {
  academicYear: number
  cycle: Cycle
  nextPeriod: () => void
  prevPeriod: () => void
}

export const usePeriodStore = create<PeriodState>(set => ({
  academicYear: DEFAULT_ACADEMIC_YEAR,
  cycle: DEFAULT_CYCLE,
  nextPeriod: () =>
    set(state => {
      const i = CYCLES.indexOf(state.cycle)

      if (i < CYCLES.length - 1) {
        return { cycle: CYCLES[i + 1] }
      }

      if (MAX_ACADEMIC_YEAR <= state.academicYear) {
        return {}
      }

      return { academicYear: state.academicYear + 1, cycle: CYCLES[0] }
    }),
  prevPeriod: () =>
    set(state => {
      const i = CYCLES.indexOf(state.cycle)

      if (0 < i) {
        return { cycle: CYCLES[i - 1] }
      }

      if (state.academicYear <= MIN_ACADEMIC_YEAR) {
        return {}
      }

      return {
        academicYear: state.academicYear - 1,
        cycle: CYCLES[CYCLES.length - 1],
      }
    }),
}))
