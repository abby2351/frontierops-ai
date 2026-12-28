import json

from scripts import smoke_test_api


def test_smoke_request_sends_bearer_token(monkeypatch):
    class _Response:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            del _args

        def read(self):
            return b"{}"

    requests = []

    def fake_urlopen(request, timeout):
        requests.append((request, timeout))
        return _Response()

    monkeypatch.setattr(smoke_test_api, "urlopen", fake_urlopen)

    assert smoke_test_api._request(
        "https://api.example.test/health",
        "GET",
        "test-access-token",
    ) == (200, b"{}")
    assert requests[0][0].get_header("Authorization") == "Bearer test-access-token"
    assert requests[0][1] == 30


def test_smoke_test_requires_token_before_network_access(monkeypatch):
    monkeypatch.delenv("FRONTIEROPS_API_TOKEN", raising=False)
    monkeypatch.setattr(
        smoke_test_api,
        "_request",
        lambda *_args, **_kwargs: (_ for _ in ()).throw(AssertionError("unexpected request")),
    )

    assert smoke_test_api.main([]) == 2


def test_smoke_test_checks_anonymous_and_authenticated_access(monkeypatch):
    monkeypatch.setenv("FRONTIEROPS_API_TOKEN", "test-token")
    responses = []

    def fake_request(url, method, token=None):
        responses.append((url, method, token))
        if token is None:
            return 401, b'{"detail":"A bearer token is required"}'
        if url.endswith("/health"):
            return 200, b'{"status":"ok","version":"0.4.0"}'
        return 200, json.dumps({"incident_id": "INC-2027-001"}).encode("utf-8")

    monkeypatch.setattr(smoke_test_api, "_request", fake_request)

    assert smoke_test_api.main([]) == 0
    assert [response[1] for response in responses[:3]] == ["GET", "GET", "POST"]
    assert all(response[2] is None for response in responses[:3])
    assert [response[2] for response in responses[3:]] == ["test-token", "test-token"]


def test_smoke_test_fails_if_anonymous_access_is_allowed(monkeypatch):
    monkeypatch.setenv("FRONTIEROPS_API_TOKEN", "test-token")
    monkeypatch.setattr(smoke_test_api, "_request", lambda *_args: (200, b"{}"))

    assert smoke_test_api.main([]) == 1
