import { create } from 'zustand'

interface ErrorState {
  message: string | null
  setMessage: (message: string) => void
}

export const useErrorStore = create<ErrorState>(set => ({
  message: null,
  setMessage: message => set({ message }),
}))
