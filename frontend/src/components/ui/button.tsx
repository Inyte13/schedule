import { cva, type VariantProps } from 'class-variance-authority'
import { Button as ButtonPrimitive } from '@base-ui/react/button'
import { cn } from '@/lib/utils'

// Los valores por default
const buttonVariants = cva(
  [
    // 'group/button',
    'inline-flex shrink-0 items-center justify-center rounded-lg',
    // 'border border-transparent bg-clip-padding text-sm font-medium',
    'whitespace-nowrap',
    // 'transition-all',
    'outline-none select-none focus-visible:border-ring focus-visible:ring-3 focus-visible:ring-ring/50',
    // 'active:not-aria-[haspopup]:translate-y-px',
    'disabled:pointer-events-none disabled:opacity-50',
    // 'aria-invalid:border-destructive aria-invalid:ring-3 aria-invalid:ring-destructive/20 dark:aria-invalid:border-destructive/50 dark:aria-invalid:ring-destructive/40',
    '[&_svg]:pointer-events-none [&_svg]:shrink-0',
    // '[&_svg:not([class*="size-"])]:size-4',
    'gap-2 cursor-pointer transition-colors [&_svg]:size-4',
  ],
  {
    variants: {
      variant: {
        primary: 'bg-primary text-primary-foreground hover:bg-primary/90 ',
        secondary:
          'bg-transparent text-secondary-foreground hover:text-foreground border border-border hover:border-primary/80',
        ghost:
          'bg-transparent text-muted-foreground hover:bg-accent hover:text-foreground',
        destructive:
          'bg-transparent text-destructive/70 hover:text-destructive hover:bg-destructive/10 focus-visible:ring-destructive/20',
      },
      size: {
        xs: 'text-xs py-1 h-6 px-2 gap-1 has-[>svg]:px-1.5',
        sm: 'text-sm py-1.5 h-8 px-3 gap-1.5 has-[>svg]:px-2.5',
        md: 'text-sm py-2 h-9 px-4 font-medium has-[>svg]:px-3',
        lg: 'text-base py-2.5 h-10 px-6 has-[>svg]:px-4',
        icon: 'size-9 [&_svg:not([class*="size-"])]:size-6',
        'icon-xxs': 'size-5 [&_svg:not([class*="size-"])]:size-3',
        'icon-xs': 'size-6 [&_svg:not([class*="size-"])]:size-4',
        'icon-sm': 'size-8 [&_svg:not([class*="size-"])]:size-5',
        'icon-md': 'size-9 [&_svg:not([class*="size-"])]:size-6',
        'icon-lg': 'size-10 [&_svg:not([class*="size-"])]:size-7',
      },
    },
    defaultVariants: {
      variant: 'primary',
      size: 'md',
    },
  }
)

function Button({
  className,
  variant = 'primary',
  size = 'md',
  ...props
}: ButtonPrimitive.Props & VariantProps<typeof buttonVariants>) {
  return (
    <ButtonPrimitive
      data-slot='button'
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}
export { Button, buttonVariants }
