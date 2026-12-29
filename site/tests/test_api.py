"""Comprehensive API and security tests for NovaDent Studio Novi Sad backend."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import BASE_DIR, Settings
from app.main import create_app


def _make_settings(
    tmp_path: Path,
    *,
    app_env: str = "development",
    admin_token: str = "test-admin-secret-token-12345",
    rate_limit_max: int = 5,
    rate_limit_window_sec: int = 600,
    trust_proxy_headers: bool = False,
    trusted_proxy_ips: tuple[str, ...] = (),
    static_dir: Path | None = None,
    max_body_bytes: int = 32_768,
) -> Settings:
    return Settings(
        app_env=app_env,
        app_host="127.0.0.1",
        app_port=8000,
        public_site_url="https://novadent-demo.example",
        database_path=tmp_path / "data" / "test_royal_dental.db",
        outbox_dir=tmp_path / "data" / "outbox",
        static_dir=static_dir or (tmp_path / "static"),
        contact_to_email="kontakt@novadent-demo.example",
        email_provider="local",
        mail_from="noreply@novadent-demo.example",
        resend_api_key="",
        smtp_host="",
        smtp_port=587,
        smtp_user="",
        smtp_pass="",
        admin_token=admin_token,
        allowed_origins=(),
        rate_limit_max=rate_limit_max,
        rate_limit_window_sec=rate_limit_window_sec,
        trust_proxy_headers=trust_proxy_headers,
        trusted_proxy_ips=trusted_proxy_ips,
        max_body_bytes=max_body_bytes,
    )


@pytest.fixture()
def settings(tmp_path: Path) -> Settings:
    return _make_settings(tmp_path)


@pytest.fixture()
def client(settings: Settings):
    app = create_app(settings=settings)
    with TestClient(app) as test_client:
        yield test_client


def _valid_appointment_payload(**overrides):
    base = {
        "full_name": "Marko Petrović",
        "phone": "+381 63 123 456",
        "email": "marko@example.com",
        "service": "Besplatan prvi pregled",
        "preferred_day": "Ponedeljak",
        "preferred_time": "Posle podne (14:00–19:00)",
        "message": "Želim konsultacije i analizu RTG snimka.",
        "consent": True,
        "website": "",
    }
    base.update(overrides)
    return base


def _valid_contact_payload(**overrides):
    base = {
        "full_name": "Jelena Jovanović",
        "email": "jelena@example.com",
        "phone": "064/987-654",
        "message": "Da li je potrebno da ponesem postojeći RTG snimak na prvi pregled?",
        "consent": True,
        "website": "",
    }
    base.update(overrides)
    return base


def test_health_and_security_headers(client: TestClient) -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["service"] == "royal-dental-api"
    assert body["status"] == "healthy"
    assert body["db"] == "ok"

    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    assert response.headers["x-frame-options"] == "SAMEORIGIN"
    assert response.headers["permissions-policy"] == "camera=(), microphone=(), geolocation=()"

    csp = response.headers["content-security-policy"]
    assert "default-src 'self'" in csp
    assert "https://fonts.googleapis.com" in csp
    assert "https://fonts.gstatic.com" in csp
    assert "https://www.google.com" in csp
    assert "https://maps.google.com" in csp
    assert "frame-ancestors 'self'" in csp


def test_production_hsts_and_disabled_docs(tmp_path: Path) -> None:
    prod_settings = _make_settings(tmp_path, app_env="production")
    app = create_app(settings=prod_settings)
    with TestClient(app) as prod_client:
        health = prod_client.get("/api/health")
        assert health.status_code == 200
        assert (
            health.headers["strict-transport-security"]
            == "max-age=31536000; includeSubDomains"
        )
        assert prod_client.get("/docs").status_code == 404
        assert prod_client.get("/openapi.json").status_code == 404


def test_clinic_endpoint_verified_data(client: TestClient) -> None:
    response = client.get("/api/clinic")
    assert response.status_code == 200
    data = response.json()

    assert data["address"] == "Bulevar Primera 12 (demo), 21000 Novi Sad"
    assert data["email"] == "kontakt@novadent-demo.example"
    assert data["phone_e164"] == "+381 60 000 0000"
    assert len(data["services"]) == 9
    assert len(data["pricing"]) == 5
    total_pricing_items = sum(len(cat["items"]) for cat in data["pricing"])
    assert total_pricing_items == 19
    assert len(data["testimonials"]) == 3


def test_create_appointment_valid_persists_sqlite_and_outbox(
    client: TestClient, settings: Settings
) -> None:
    payload = _valid_appointment_payload(
        message="Test <script>alert('xss')</script> poruka"
    )
    response = client.post("/api/appointments", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["ok"] is True
    assert data["booking_id"].startswith("RD-")
    assert "uspešno" in data["message"].lower()

    # Verify SQLite persistence directly
    conn = sqlite3.connect(str(settings.database_path))
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT * FROM appointments WHERE id = ?", (data["booking_id"],)
    ).fetchone()
    conn.close()
    assert row is not None
    assert row["full_name"] == "Marko Petrović"
    assert row["phone"] == "+381 63 123 456"
    assert row["email"] == "marko@example.com"
    assert row["service"] == "Besplatan prvi pregled"
    assert row["consent"] == 1
    assert row["created_at"].endswith("Z")

    # Verify safe outbox email (no spoofed From, proper Reply-To, HTML-escaped body)
    outbox_file = settings.outbox_dir / f"{data['booking_id']}.json"
    assert outbox_file.is_file()
    envelope = json.loads(outbox_file.read_text(encoding="utf-8"))
    assert envelope["from"] == "noreply@novadent-demo.example"
    assert envelope["reply_to"] == "marko@example.com"
    assert "<script>" not in envelope["html"]
    assert "&lt;script&gt;" in envelope["html"]


def test_create_appointment_validation_errors(client: TestClient) -> None:
    # Invalid email
    r_email = client.post(
        "/api/appointments",
        json=_valid_appointment_payload(email="not-an-email"),
    )
    assert r_email.status_code == 422
    assert r_email.json()["ok"] is False
    assert "email" in r_email.json()["errors"]

    # Empty required fields
    r_empty = client.post(
        "/api/appointments",
        json=_valid_appointment_payload(full_name="  ", phone=""),
    )
    assert r_empty.status_code == 422
    assert "full_name" in r_empty.json()["errors"]
    assert "phone" in r_empty.json()["errors"]

    # Consent must be True
    r_consent = client.post(
        "/api/appointments",
        json=_valid_appointment_payload(consent=False),
    )
    assert r_consent.status_code == 422
    assert "consent" in r_consent.json()["errors"]


def test_create_appointment_rejects_crlf_header_injection(client: TestClient) -> None:
    # CRLF inside and at end of header-sensitive fields
    for field, bad_value in [
        ("full_name", "Marko\r\nBcc: attacker@evil.example"),
        ("email", "marko@example.com\r\nBcc: evil@example.com"),
        ("phone", "+38163123456\n"),
        ("service", "Beljenje\r\nSubject: Fake"),
    ]:
        response = client.post(
            "/api/appointments",
            json=_valid_appointment_payload(**{field: bad_value}),
        )
        assert response.status_code == 422, f"Expected 422 for {field}"
        assert field in response.json()["errors"]


def test_create_appointment_honeypot_silent_201_without_db_or_mail(
    client: TestClient, settings: Settings
) -> None:
    response = client.post(
        "/api/appointments",
        json=_valid_appointment_payload(website="https://spam-bot.example"),
    )
    assert response.status_code == 201
    assert response.json()["ok"] is True
    assert response.json()["booking_id"].startswith("RD-")

    conn = sqlite3.connect(str(settings.database_path))
    count = conn.execute("SELECT COUNT(*) FROM appointments").fetchone()[0]
    conn.close()
    assert count == 0
    assert not settings.outbox_dir.exists() or not list(settings.outbox_dir.glob("*.json"))


def test_create_appointment_rate_limiting_cannot_be_bypassed_by_xff(tmp_path: Path) -> None:
    """With TRUST_PROXY_HEADERS=false (default), spoofed X-Forwarded-For headers MUST NOT bypass rate limit."""
    rl_settings = _make_settings(
        tmp_path,
        rate_limit_max=3,
        rate_limit_window_sec=600,
        trust_proxy_headers=False,
    )
    app = create_app(settings=rl_settings)
    with TestClient(app) as rl_client:
        for idx in range(3):
            ok_resp = rl_client.post(
                "/api/appointments",
                json=_valid_appointment_payload(),
                headers={"X-Forwarded-For": f"203.0.113.{10 + idx}"},
            )
            assert ok_resp.status_code == 201

        blocked = rl_client.post(
            "/api/appointments",
            json=_valid_appointment_payload(),
            headers={"X-Forwarded-For": "198.51.100.99"},
        )
        assert blocked.status_code == 429
        assert blocked.json()["ok"] is False
        assert blocked.json()["error"] == "rate_limited"
        assert int(blocked.headers["retry-after"]) >= 1


def test_trusted_proxy_headers_use_real_ip_and_rightmost_xff(tmp_path: Path) -> None:
    """When TRUST_PROXY_HEADERS=true, X-Real-IP / rightmost XFF is used (not spoofable leftmost XFF)."""
    rl_settings = _make_settings(
        tmp_path,
        rate_limit_max=2,
        rate_limit_window_sec=600,
        trust_proxy_headers=True,
    )
    app = create_app(settings=rl_settings)
    with TestClient(app) as rl_client:
        # Attacker rotates leftmost X-Forwarded-For while proxy appends real client IP on the right
        for idx in range(2):
            resp = rl_client.post(
                "/api/appointments",
                json=_valid_appointment_payload(),
                headers={"X-Forwarded-For": f"198.51.100.{idx + 1}, 203.0.113.55"},
            )
            assert resp.status_code == 201

        blocked = rl_client.post(
            "/api/appointments",
            json=_valid_appointment_payload(),
            headers={"X-Forwarded-For": "198.51.100.99, 203.0.113.55"},
        )
        assert blocked.status_code == 429

        # A distinct client IP via X-Real-IP gets its own bucket
        other_client = rl_client.post(
            "/api/appointments",
            json=_valid_appointment_payload(),
            headers={"X-Real-IP": "203.0.113.88"},
        )
        assert other_client.status_code == 201


def test_static_media_mime_types(tmp_path: Path) -> None:
    """Verify explicit MIME types for .webp, .glb, .webm, .svg (QA-01 fix on Windows)."""
    media_dir = tmp_path / "static" / "media"
    media_dir.mkdir(parents=True, exist_ok=True)
    (media_dir / "hero-tooth-poster.webp").write_bytes(b"RIFF\x00\x00\x00\x00WEBP")
    (media_dir / "hero-tooth.glb").write_bytes(b"glTF\x02\x00\x00\x00")
    (media_dir / "hero-tooth.webm").write_bytes(b"\x1a\x45\xdf\xa3")
    (media_dir / "favicon.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>", encoding="utf-8")

    mime_settings = _make_settings(tmp_path, static_dir=tmp_path / "static")
    app = create_app(settings=mime_settings)
    with TestClient(app) as mime_client:
        expected = {
            "/static/media/hero-tooth-poster.webp": "image/webp",
            "/static/media/hero-tooth.glb": "model/gltf-binary",
            "/static/media/hero-tooth.webm": "video/webm",
            "/static/media/favicon.svg": "image/svg+xml",
        }
        for path, expected_mime in expected.items():
            resp = mime_client.get(path)
            assert resp.status_code == 200
            assert resp.headers["content-type"].split(";")[0].strip() == expected_mime

    # Also verify real project assets if present on disk
    real_static = BASE_DIR / "static"
    real_webp = real_static / "media" / "hero-tooth-poster.webp"
    real_glb = real_static / "media" / "hero-tooth.glb"
    if real_webp.is_file() or real_glb.is_file():
        real_settings = _make_settings(tmp_path, static_dir=real_static)
        real_app = create_app(settings=real_settings)
        with TestClient(real_app) as real_client:
            if real_webp.is_file():
                r_webp = real_client.get("/static/media/hero-tooth-poster.webp")
                assert r_webp.status_code == 200
                assert r_webp.headers["content-type"].split(";")[0].strip() == "image/webp"
            if real_glb.is_file():
                r_glb = real_client.get("/static/media/hero-tooth.glb")
                assert r_glb.status_code == 200
                assert r_glb.headers["content-type"].split(";")[0].strip() == "model/gltf-binary"


def test_body_size_limit_rejects_oversized_and_chunked_requests(tmp_path: Path) -> None:
    """Both Content-Length and chunked POST requests exceeding max_body_bytes return 413."""
    small_limit_settings = _make_settings(tmp_path, max_body_bytes=512)
    app = create_app(settings=small_limit_settings)
    with TestClient(app) as limited_client:
        oversized_json = json.dumps(_valid_contact_payload(message="A" * 1024)).encode("utf-8")

        # Request with Content-Length header
        r_len = limited_client.post(
            "/api/contact",
            content=oversized_json,
            headers={"Content-Type": "application/json"},
        )
        assert r_len.status_code == 413
        assert r_len.json()["error"] == "payload_too_large"
        assert r_len.headers["x-content-type-options"] == "nosniff"

        # Chunked/streamed request without Content-Length header
        def _chunk_stream():
            for offset in range(0, len(oversized_json), 128):
                yield oversized_json[offset : offset + 128]

        r_chunked = limited_client.post(
            "/api/contact",
            content=_chunk_stream(),
            headers={"Content-Type": "application/json"},
        )
        assert r_chunked.status_code == 413
        assert r_chunked.json()["error"] == "payload_too_large"
        assert r_chunked.headers["x-content-type-options"] == "nosniff"


def test_contact_valid_invalid_and_honeypot(
    client: TestClient, settings: Settings
) -> None:
    # Valid contact submission
    ok_resp = client.post("/api/contact", json=_valid_contact_payload())
    assert ok_resp.status_code == 201
    data = ok_resp.json()
    assert data["ok"] is True
    assert data["inquiry_id"].startswith("INQ-")

    # Invalid contact submission (bad email, too short message, consent=False)
    bad_resp = client.post(
        "/api/contact",
        json=_valid_contact_payload(email="bad", message="Hej", consent=False),
    )
    assert bad_resp.status_code == 422
    errors = bad_resp.json()["errors"]
    assert "email" in errors
    assert "message" in errors
    assert "consent" in errors

    # Honeypot on contact should return 201 without creating a second DB row
    bot_resp = client.post(
        "/api/contact",
        json=_valid_contact_payload(website="buy-cheap-links"),
    )
    assert bot_resp.status_code == 201

    conn = sqlite3.connect(str(settings.database_path))
    count = conn.execute("SELECT COUNT(*) FROM contact_messages").fetchone()[0]
    conn.close()
    assert count == 1

    # Method not allowed check
    assert client.get("/api/contact").status_code == 405


def test_admin_inquiries_auth_and_data(client: TestClient, settings: Settings) -> None:
    # Create 1 appointment and 1 contact message first
    appt = client.post("/api/appointments", json=_valid_appointment_payload()).json()
    contact = client.post("/api/contact", json=_valid_contact_payload()).json()

    # Missing token -> 401
    r_missing = client.get("/api/admin/inquiries")
    assert r_missing.status_code == 401
    assert r_missing.json()["ok"] is False

    # Wrong token -> 401
    r_wrong = client.get(
        "/api/admin/inquiries", headers={"X-Admin-Token": "wrong-token"}
    )
    assert r_wrong.status_code == 401

    # Correct token -> 200 with persisted records and no-store cache header
    r_ok = client.get(
        "/api/admin/inquiries",
        headers={"X-Admin-Token": settings.admin_token},
    )
    assert r_ok.status_code == 200
    assert r_ok.headers.get("cache-control") == "no-store"
    body = r_ok.json()
    assert body["ok"] is True
    assert any(item["id"] == appt["booking_id"] for item in body["appointments"])
    assert any(item["id"] == contact["inquiry_id"] for item in body["contact_messages"])
    assert any(item["id"] == contact["inquiry_id"] for item in body["inquiries"])


def test_admin_inquiries_fails_closed_when_token_unconfigured(tmp_path: Path) -> None:
    no_token_settings = _make_settings(tmp_path, admin_token="")
    app = create_app(settings=no_token_settings)
    with TestClient(app) as no_token_client:
        r_empty = no_token_client.get(
            "/api/admin/inquiries", headers={"X-Admin-Token": ""}
        )
        assert r_empty.status_code == 401
        r_none = no_token_client.get("/api/admin/inquiries")
        assert r_none.status_code == 401
