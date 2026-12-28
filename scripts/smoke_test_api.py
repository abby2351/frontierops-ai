"""Verify deployed API authorization and authenticated basic endpoints."""

import argparse
import json
import os
from collections.abc import Sequence
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def _request(url: str, method: str, token: str | None = None) -> tuple[int, bytes]:
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(url, headers=headers, method=method)
    try:
        with urlopen(request, timeout=30) as response:
            return response.status, response.read()
    except HTTPError as exc:
        return exc.code, exc.read()


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pre-deploy",
        action="store_true",
        help="Verify current deployment authentication before replacing the app package",
    )
    args = parser.parse_args(argv)
    base_url = os.environ.get(
        "FRONTIEROPS_API_URL",
        "https://app-fo-dev-abiyedev.azurewebsites.net",
    ).rstrip("/")
    token = os.environ.get("FRONTIEROPS_API_TOKEN")
    if not token or token.startswith("$("):
        print("FRONTIEROPS_API_TOKEN must be configured as a secret pipeline variable.")
        return 2

    anonymous_routes = (
        ("GET", "/health"),
        ("GET", "/incidents/INC-2027-001"),
        ("POST", "/investigations/INC-2027-001"),
    )
    for method, path in anonymous_routes:
        status_code, _ = _request(f"{base_url}{path}", method)
        if status_code != 401:
            print(f"Expected anonymous {method} {path} to return 401; got {status_code}.")
            return 1

    for path in ("/health", "/incidents/INC-2027-001"):
        status_code, body = _request(f"{base_url}{path}", "GET", token)
        if status_code != 200:
            print(f"Authenticated GET {path} returned HTTP {status_code}.")
            return 1
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            print(f"Authenticated GET {path} returned invalid JSON.")
            return 1
        if path == "/health" and payload.get("status") != "ok":
            print("Authenticated health endpoint did not return status=ok.")
            return 1
        if path.startswith("/incidents/") and payload.get("incident_id") != "INC-2027-001":
            print("Authenticated incident endpoint returned the wrong incident.")
            return 1

    phase = "pre-deploy" if args.pre_deploy else "post-deploy"
    print(f"{phase}: anonymous routes denied; authenticated health/incident requests passed.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (TimeoutError, URLError) as exc:
        print(f"API smoke test could not reach the service: {type(exc).__name__}")
        raise SystemExit(2) from exc
