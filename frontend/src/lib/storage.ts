export function getIsDark() {
  return localStorage.getItem('isDark')
}

export function toggleTheme() {
  const isDark = getIsDark()
  if (isDark === 'true') {
    document.documentElement.classList.remove('dark')
    localStorage.removeItem('isDark')
  }
  if (isDark === null) {
    document.documentElement.classList.add('dark')
    localStorage.setItem('isDark', 'true')
  }
}
