import { Moon, Sun } from 'lucide-react'
import { Button } from './ui/button'
import { toggleTheme } from '@/lib/storage'

export function Header() {
  return (
    <header className='flex items-center justify-around p-3 bg-card'>
      <span className='text-3xl font-semibold'>Runtime</span>
      <Button size='icon-sm' variant='ghost' onClick={toggleTheme}>
        <Sun className='hidden dark:block' />
        <Moon className='block dark:hidden' />
      </Button>
    </header>
  )
}
