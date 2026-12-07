export const BASE_CODES = {
  invalidAccessToken: 'INVALID_ACCESS_TOKEN',
  invalidRefreshToken: 'INVALID_REFRESH_TOKEN',
  notFound: 'NOT_FOUND',
  accountError: {
    baseCode: 'ACCOUNT_ERROR',
    codes: {
      recoverable: 'ACCOUNT_RECOVERABLE',
      deleted: 'ACCOUNT_DELETED',
      inactive: 'ACCOUNT_INACTIVE',
    },
  },
} as const
