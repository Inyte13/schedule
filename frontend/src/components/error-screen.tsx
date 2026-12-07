import { Bird } from 'lucide-react'

export function ErrorScreen({ message }: { message: string }) {
  return (
    <main className='flex flex-1 flex-col items-center justify-center gap-y-2 p-8 text-lg font-medium'>
      <Bird size={60} strokeWidth={1} />
      {message}
    </main>
  )
}
