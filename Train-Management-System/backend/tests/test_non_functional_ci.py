"""Non-functional automated tests (Performance & Security) for CI/CD pipeline."""

import time
from routes.passenger_route import encrypt_passenger_data, decrypt_passenger_data


def test_api_response_time_performance(client):
    """Non-Functional (Performance): Verify health and root endpoints respond under 200ms."""
    endpoints = ["/health", "/"]
    for ep in endpoints:
        start = time.perf_counter()
        response = client.get(ep)
        elapsed_ms = (time.perf_counter() - start) * 1000
        assert response.status_code == 200
        assert elapsed_ms < 200.0, f"{ep} took {elapsed_ms:.2f}ms (exceeded 200ms threshold)"


def test_encryption_throughput_performance():
    """Non-Functional (Performance): Verify 100 encryption/decryption cycles complete under 500ms."""
    sample = "Abdullah Al-Mubarak | ID: 1000000001 | Riyadh-Jeddah"
    start = time.perf_counter()
    for _ in range(100):
        cipher = encrypt_passenger_data(sample)
        plain = decrypt_passenger_data(cipher)
        assert plain == sample
    elapsed_ms = (time.perf_counter() - start) * 1000
    assert elapsed_ms < 500.0, f"100 crypto cycles took {elapsed_ms:.2f}ms"


def test_security_unauthorized_access_blocked(client):
    """Non-Functional (Security): Ensure protected admin endpoints reject unauthenticated requests."""
    protected_endpoints = [
        ("GET", "/api/passengers/"),
        ("POST", "/api/trains/"),
        ("GET", "/api/reports/"),
    ]
    for method, url in protected_endpoints:
        res = client.request(method, url)
        assert res.status_code in (401, 403, 404, 405), f"Unexpected open access on {method} {url}: {res.status_code}"