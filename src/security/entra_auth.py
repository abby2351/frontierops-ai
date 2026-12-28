"""Microsoft Entra access-token validation for the API."""

from functools import lru_cache
import os
from typing import Any

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWKClient, PyJWKClientConnectionError, PyJWKClientError
from jwt.exceptions import InvalidTokenError


_bearer_scheme = HTTPBearer(auto_error=False)


@lru_cache(maxsize=8)
def _jwks_client(tenant_id: str) -> PyJWKClient:
    return PyJWKClient(
        f"https://login.microsoftonline.com/{tenant_id}/discovery/v2.0/keys",
        cache_keys=True,
        timeout=5,
    )


def _auth_configuration() -> tuple[str, str, str]:
    tenant_id = os.getenv("ENTRA_TENANT_ID")
    audience = os.getenv("ENTRA_API_AUDIENCE")
    required_scope = os.getenv("ENTRA_REQUIRED_SCOPE", "access_as_user")
    if not tenant_id or not audience or not required_scope:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Microsoft Entra authentication is not configured",
        )
    return tenant_id, audience, required_scope


def validate_access_token(
    token: str,
    tenant_id: str,
    audience: str,
    required_scope: str,
) -> dict[str, Any]:
    issuer = f"https://login.microsoftonline.com/{tenant_id}/v2.0"
    try:
        signing_key = _jwks_client(tenant_id).get_signing_key_from_jwt(token)
    except InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid bearer token",
            headers={"WWW-Authenticate": 'Bearer error="invalid_token"'},
        ) from exc
    except PyJWKClientConnectionError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Microsoft Entra signing keys are unavailable",
        ) from exc
    except PyJWKClientError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid bearer token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc

    try:
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=audience,
            issuer=issuer,
            options={"require": ["exp", "iat", "tid", "iss", "aud", "scp"]},
        )
    except InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid bearer token",
            headers={"WWW-Authenticate": 'Bearer error="invalid_token"'},
        ) from exc

    if claims.get("tid") != tenant_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid bearer token tenant",
            headers={"WWW-Authenticate": 'Bearer error="invalid_token"'},
        )

    scopes = claims.get("scp")
    if not isinstance(scopes, str) or required_scope not in scopes.split():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Required Microsoft Entra scope is missing",
        )
    return claims


def require_access_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer_scheme),
) -> dict[str, Any]:
    if credentials is None or credentials.scheme.casefold() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A bearer token is required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    tenant_id, audience, required_scope = _auth_configuration()
    return validate_access_token(
        credentials.credentials,
        tenant_id,
        audience,
        required_scope,
    )
