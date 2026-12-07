import { cn } from '@/lib/utils'
import { Separator as SeparatorPrimitive } from '@base-ui/react/separator'

function Separator({
  className,
  orientation = 'horizontal',
  ...props
}: SeparatorPrimitive.Props) {
  return (
    <SeparatorPrimitive
      data-slot='separator'
      orientation={orientation}
      className={cn(
        'bg-border shrink-0',
        // 'data-horizontal:h-px data-horizontal:w-full data-vertical:w-px data-vertical:self-stretch',
        'data-[orientation=horizontal]:h-px data-[orientation=horizontal]:w-full',
        'data-[orientation=vertical]:w-px data-[orientation=vertical]:self-stretch',
        className
      )}
      {...props}
    />
  )
}

export { Separator }
