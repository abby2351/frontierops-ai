from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from fastapi.testclient import TestClient

from src.api.main import app
from src.security import entra_auth


TENANT_ID = "11111111-2222-3333-4444-555555555555"
AUDIENCE = "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
REQUIRED_SCOPE = "access_as_user"
ISSUER = f"https://login.microsoftonline.com/{TENANT_ID}/v2.0"
PRIVATE_KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
PUBLIC_KEY = PRIVATE_KEY.public_key()


class _FakeJwksClient:
    def get_signing_key_from_jwt(self, _token):
        del _token
        return SimpleNamespace(key=PUBLIC_KEY)


def _fake_jwks_client(tenant_id):
    assert tenant_id == TENANT_ID
    return _FakeJwksClient()


def _token(monkeypatch, **overrides):
    claims = {
        "aud": AUDIENCE,
        "iss": ISSUER,
        "tid": TENANT_ID,
        "scp": REQUIRED_SCOPE,
        "sub": "test-user",
        "iat": datetime.now(timezone.utc),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
    }
    claims.update(overrides)
    monkeypatch.setattr(entra_auth, "_jwks_client", _fake_jwks_client)
    return jwt.encode(claims, PRIVATE_KEY, algorithm="RS256", headers={"kid": "test-key"})


def _validate(monkeypatch, **overrides):
    return entra_auth.validate_access_token(
        _token(monkeypatch, **overrides),
        TENANT_ID,
        AUDIENCE,
        REQUIRED_SCOPE,
    )


def test_valid_delegated_token_is_accepted(monkeypatch):
    claims = _validate(monkeypatch)

    assert claims["sub"] == "test-user"


@pytest.mark.parametrize(
    ("claim", "value"),
    [
        ("aud", "wrong-audience"),
        ("iss", "https://login.microsoftonline.com/other/v2.0"),
        ("tid", "99999999-2222-3333-4444-555555555555"),
    ],
)
def test_invalid_token_audience_issuer_or_tenant_is_rejected(monkeypatch, claim, value):
    with pytest.raises(HTTPException) as exc_info:
        _validate(monkeypatch, **{claim: value})

    assert exc_info.value.status_code == 401


def test_token_without_required_scope_is_forbidden(monkeypatch):
    with pytest.raises(HTTPException) as exc_info:
        _validate(monkeypatch, scp="profile")

    assert exc_info.value.status_code == 403


def test_token_missing_required_claim_is_rejected(monkeypatch):
    token = _token(monkeypatch)
    unsigned_claims = jwt.decode(
        token,
        options={"verify_signature": False, "verify_exp": False},
    )
    unsigned_claims.pop("scp")
    invalid_token = jwt.encode(unsigned_claims, PRIVATE_KEY, algorithm="RS256")
    monkeypatch.setattr(entra_auth, "_jwks_client", _fake_jwks_client)

    with pytest.raises(HTTPException) as exc_info:
        entra_auth.validate_access_token(invalid_token, TENANT_ID, AUDIENCE, REQUIRED_SCOPE)

    assert exc_info.value.status_code == 401


def test_unconfigured_authentication_fails_closed(monkeypatch):
    monkeypatch.delenv("ENTRA_TENANT_ID", raising=False)
    monkeypatch.delenv("ENTRA_API_AUDIENCE", raising=False)

    with pytest.raises(HTTPException) as exc_info:
        entra_auth.require_access_token(
            HTTPAuthorizationCredentials(scheme="Bearer", credentials="token")
        )

    assert exc_info.value.status_code == 503


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("GET", "/health"),
        ("GET", "/incidents/INC-2027-001"),
        ("POST", "/investigations/INC-2027-001"),
    ],
)
def test_api_routes_require_a_bearer_token(method, path):
    response = TestClient(app).request(method, path)

    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"


def test_valid_token_authenticates_health_route(monkeypatch):
    monkeypatch.setenv("ENTRA_TENANT_ID", TENANT_ID)
    monkeypatch.setenv("ENTRA_API_AUDIENCE", AUDIENCE)
    token = _token(monkeypatch)

    response = TestClient(app).get(
        "/health",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_malformed_bearer_token_returns_401_not_server_error(monkeypatch):
    monkeypatch.setenv("ENTRA_TENANT_ID", TENANT_ID)
    monkeypatch.setenv("ENTRA_API_AUDIENCE", AUDIENCE)

    response = TestClient(app).get(
        "/health",
        headers={"Authorization": "Bearer invalid-test-token"},
    )

    assert response.status_code == 401
    assert response.headers["www-authenticate"] == 'Bearer error="invalid_token"'
