import asyncio
from collections.abc import Mapping
from typing import Any, NotRequired, TypedDict

import httpx
from app.core.errors.auth_error import InvalidGoogleTokenError
from app.core.settings import get_settings
from google.auth.transport.requests import Request
from google.oauth2 import id_token


class GoogleTokenResponse(TypedDict):
  access_token: str
  expires_in: int
  id_token: str
  scope: str
  token_type: str
  refresh_token: NotRequired[str]


async def exchange_code(
  *,
  authorization_code: str,
  client_id: str,
  client_secret: str,
  redirect_uri: str,
) -> GoogleTokenResponse:
  async with httpx.AsyncClient() as client:
    response = await client.post(
      'https://oauth2.googleapis.com/token',
      data={
        'code': authorization_code,
        'client_id': client_id,
        'client_secret': client_secret,
        'redirect_uri': redirect_uri,
        'grant_type': 'authorization_code',
      },
    )
    response.raise_for_status()
    return response.json()


async def verify_authorization_code(
  authorization_code: str, origin: str
) -> Mapping[str, Any]:
  try:
    res = await exchange_code(
      authorization_code=authorization_code,
      client_id=get_settings().GOOGLE_CLIENT_ID,
      client_secret=get_settings().GOOGLE_CLIENT_SECRET,
      redirect_uri=origin,
    )
  except httpx.HTTPStatusError:
    raise InvalidGoogleTokenError()
  return await verify_credential(res['id_token'])


def _verify_credential_sync(credential: str) -> Mapping[str, Any]:
  try:
    return id_token.verify_oauth2_token(  # pyright: ignore[reportUnknownMemberType]
      credential, Request(), get_settings().GOOGLE_CLIENT_ID
    )
  except ValueError:
    raise InvalidGoogleTokenError()


async def verify_credential(credential: str) -> Mapping[str, Any]:
  return await asyncio.to_thread(_verify_credential_sync, credential)
