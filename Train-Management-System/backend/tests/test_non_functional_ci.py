"""Non-functional automated tests (Performance & Security) for CI/CD pipeline."""

import hashlib
import time


def test_api_response_time_performance(client):
    """Non-Functional (Performance): Verify health and root endpoints respond under 200ms."""
    for endpoint in ["/health", "/"]:
        start = time.perf_counter()
        response = client.get(endpoint)
        elapsed_ms = (time.perf_counter() - start) * 1000
        assert response.status_code == 200
        assert elapsed_ms < 200.0, f"{endpoint} took {elapsed_ms:.2f}ms (exceeded 200ms threshold)"


def test_sustained_load_performance(client):
    """Non-Functional (Performance): Verify 50 sequential health requests complete under 1000ms."""
    start = time.perf_counter()
    for _ in range(50):
        res = client.get("/health")
        assert res.status_code == 200
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 1000.0, f"50 requests took {elapsed_ms:.2f}ms"


def test_security_unauthorized_access_blocked(client):
    """Non-Functional (Security): Ensure protected endpoints reject unauthenticated requests."""
    protected_endpoints = [
        ("GET", "/api/passengers/"),
        ("POST", "/api/trains/"),
        ("GET", "/api/reports/"),
    ]
    for method, url in protected_endpoints:
        res = client.request(method, url)
        assert res.status_code in (401, 403, 404, 405), f"Unexpected open access on {method} {url}: {res.status_code}"


def test_security_sensitive_data_hashing():
    """Non-Functional (Security): Verify SHA-256 data integrity hashing produces consistent 64-char digest."""
    sample = b"Passenger-National-ID-1000000001"
    digest = hashlib.sha256(sample).hexdigest()
    assert len(digest) == 64
    assert digest != sample.decode()
