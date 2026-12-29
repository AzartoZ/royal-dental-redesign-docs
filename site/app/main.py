"""FastAPI application entry point for NovaDent Studio Novi Sad."""

from __future__ import annotations

import logging
import mimetypes
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Header, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.clinic_data import get_clinic_data
from app.config import Settings, load_settings
from app.database import Database, generate_record_id
from app.mailer import EmailService
from app.schemas import AppointmentRequest, ContactRequest
from app.security import (
    BodySizeLimitMiddleware,
    SecurityHeadersMiddleware,
    SlidingWindowRateLimiter,
    get_client_ip,
    verify_admin_token,
)

logger = logging.getLogger("royal_dental.api")


def _register_static_mimetypes() -> None:
    """Register modern web & 3D MIME types explicitly (Windows registry often lacks .webp/.glb)."""
    mimetypes.add_type("image/webp", ".webp", strict=True)
    mimetypes.add_type("model/gltf-binary", ".glb", strict=True)
    mimetypes.add_type("video/webm", ".webm", strict=True)
    mimetypes.add_type("image/svg+xml", ".svg", strict=True)


_register_static_mimetypes()

_LEGACY_REDIRECTS: dict[str, str] = {
    "/usluge": "/#usluge",
    "/usluge/": "/#usluge",
    "/cenovnik": "/#cenovnik",
    "/cenovnik/": "/#cenovnik",
    "/komentari-pacijenata": "/#iskustva",
    "/komentari-pacijenata/": "/#iskustva",
    "/stomatoloska-ordinacija": "/#o-ordinaciji",
    "/stomatoloska-ordinacija/": "/#o-ordinaciji",
    "/kontakt": "/#kontakt",
    "/kontakt/": "/#kontakt",
}


def _format_validation_errors(exc: RequestValidationError) -> dict[str, str]:
    errors: dict[str, str] = {}
    for err in exc.errors():
        loc = [str(part) for part in err.get("loc", ()) if part != "body"]
        field = ".".join(loc) if loc else "request"
        raw_msg = str(err.get("msg", "Neispravna vrednost."))
        if raw_msg.startswith("Value error, "):
            raw_msg = raw_msg[len("Value error, ") :]
        elif err.get("type") == "missing":
            raw_msg = "Ovo polje je obavezno."
        elif err.get("type") == "json_invalid":
            raw_msg = "Neispravan JSON format zahteva."
        errors.setdefault(field, raw_msg)
    return errors


def _serve_static_file(static_dir: Path, filename: str, media_type: str | None = None) -> Any:
    file_path = static_dir / filename
    if not file_path.is_file():
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"ok": False, "error": "not_found", "message": "Traženi resurs nije pronađen."},
        )
    if media_type:
        return FileResponse(str(file_path), media_type=media_type)
    return FileResponse(str(file_path))


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application instance."""
    cfg = settings or load_settings()
    db = Database(cfg.database_path)
    mailer = EmailService(cfg)
    rate_limiter = SlidingWindowRateLimiter(
        max_requests=cfg.rate_limit_max,
        window_seconds=cfg.rate_limit_window_sec,
    )

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        db.init_db()
        yield

    application = FastAPI(
        title="NovaDent Studio Novi Sad API",
        version="1.0.0",
        docs_url=None if cfg.is_production else "/docs",
        redoc_url=None if cfg.is_production else "/redoc",
        openapi_url=None if cfg.is_production else "/openapi.json",
        lifespan=lifespan,
    )

    db.init_db()

    application.state.settings = cfg
    application.state.db = db
    application.state.mailer = mailer
    application.state.rate_limiter = rate_limiter

    application.add_middleware(
        BodySizeLimitMiddleware,
        max_body_bytes=cfg.max_body_bytes,
    )

    if cfg.allowed_origins:
        application.add_middleware(
            CORSMiddleware,
            allow_origins=list(cfg.allowed_origins),
            allow_methods=["GET", "POST"],
            allow_headers=["Content-Type", "X-Admin-Token"],
        )

    application.add_middleware(
        SecurityHeadersMiddleware,
        is_production=cfg.is_production,
        trust_proxy_headers=cfg.trust_proxy_headers,
    )

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        field_errors = _format_validation_errors(exc)
        return JSONResponse(
            status_code=422,
            content={
                "ok": False,
                "error": "validation_error",
                "message": "Proverite označena polja i pokušajte ponovo.",
                "errors": field_errors,
            },
        )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(_request: Request, exc: Exception) -> JSONResponse:
        # Log type/message server-side without returning internal details or stack trace to client.
        logger.exception("Unhandled server exception: %s", type(exc).__name__)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "ok": False,
                "error": "server_error",
                "message": (
                    "Došlo je do greške pri obradi zahteva. "
                    "Pozovite nas direktno na 060/000-0000."
                ),
            },
        )

    # Ensure modern media MIME types are registered before mounting StaticFiles
    _register_static_mimetypes()

    # Mount /static without modifying or creating files inside static/
    application.mount(
        "/static",
        StaticFiles(directory=str(cfg.static_dir), check_dir=False),
        name="static",
    )

    # --- Frontend & SEO routes ---

    @application.get("/", include_in_schema=False)
    async def serve_index():
        return _serve_static_file(cfg.static_dir, "index.html", "text/html; charset=utf-8")

    @application.get("/politika-privatnosti", include_in_schema=False)
    @application.get("/politika-privatnosti.html", include_in_schema=False)
    async def serve_privacy():
        return _serve_static_file(
            cfg.static_dir, "politika-privatnosti.html", "text/html; charset=utf-8"
        )

    @application.get("/robots.txt", include_in_schema=False)
    async def serve_robots():
        return _serve_static_file(cfg.static_dir, "robots.txt", "text/plain; charset=utf-8")

    @application.get("/sitemap.xml", include_in_schema=False)
    async def serve_sitemap():
        return _serve_static_file(cfg.static_dir, "sitemap.xml", "application/xml; charset=utf-8")

    for legacy_path, target_path in _LEGACY_REDIRECTS.items():
        def _make_redirect(destination: str):
            async def _redirect():
                return RedirectResponse(
                    url=destination,
                    status_code=status.HTTP_301_MOVED_PERMANENTLY,
                )
            return _redirect

        application.add_api_route(
            legacy_path,
            _make_redirect(target_path),
            methods=["GET"],
            include_in_schema=False,
        )

    # --- API routes ---

    @application.get("/api/health")
    async def health_check() -> JSONResponse:
        db_ok = db.check_health()
        status_code = status.HTTP_200_OK if db_ok else status.HTTP_503_SERVICE_UNAVAILABLE
        return JSONResponse(
            status_code=status_code,
            content={
                "ok": db_ok,
                "service": "royal-dental-api",
                "status": "healthy" if db_ok else "degraded",
                "db": "ok" if db_ok else "error",
            },
        )

    @application.get("/api/clinic")
    async def get_clinic() -> dict[str, Any]:
        return get_clinic_data()

    @application.post("/api/appointments", status_code=status.HTTP_201_CREATED)
    async def create_appointment(request: Request, payload: AppointmentRequest) -> JSONResponse:
        client_ip = get_client_ip(
            request,
            trust_proxy_headers=cfg.trust_proxy_headers,
            trusted_proxy_ips=cfg.trusted_proxy_ips,
        )
        allowed, retry_after = rate_limiter.check(f"appointments:{client_ip}")
        if not allowed:
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                headers={"Retry-After": str(retry_after)},
                content={
                    "ok": False,
                    "error": "rate_limited",
                    "message": "Poslali ste previše zahteva. Pokušajte ponovo za nekoliko minuta.",
                },
            )

        # Silent honeypot trap: return plausible 201 without DB write or email send.
        if payload.website:
            return JSONResponse(
                status_code=status.HTTP_201_CREATED,
                content={
                    "ok": True,
                    "booking_id": generate_record_id("RD"),
                    "message": (
                        "Zahtev za zakazivanje je uspešno primljen. "
                        "Javićemo vam se uskoro radi potvrde termina."
                    ),
                },
            )

        record = db.create_appointment(
            full_name=payload.full_name,
            phone=payload.phone,
            email=payload.email,
            service=payload.service,
            preferred_day=payload.preferred_day,
            preferred_time=payload.preferred_time,
            message=payload.message,
            consent=payload.consent,
            client_ip=client_ip,
        )
        mailer.send_appointment_notification(record)

        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "ok": True,
                "booking_id": record["id"],
                "message": (
                    "Zahtev za zakazivanje je uspešno primljen. "
                    "Javićemo vam se uskoro radi potvrde termina."
                ),
            },
        )

    @application.post("/api/contact", status_code=status.HTTP_201_CREATED)
    async def create_contact(request: Request, payload: ContactRequest) -> JSONResponse:
        client_ip = get_client_ip(
            request,
            trust_proxy_headers=cfg.trust_proxy_headers,
            trusted_proxy_ips=cfg.trusted_proxy_ips,
        )
        allowed, retry_after = rate_limiter.check(f"contact:{client_ip}")
        if not allowed:
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                headers={"Retry-After": str(retry_after)},
                content={
                    "ok": False,
                    "error": "rate_limited",
                    "message": "Poslali ste previše zahteva. Pokušajte ponovo za nekoliko minuta.",
                },
            )

        # Silent honeypot trap: return plausible 201 without DB write or email send.
        if payload.website:
            return JSONResponse(
                status_code=status.HTTP_201_CREATED,
                content={
                    "ok": True,
                    "inquiry_id": generate_record_id("INQ"),
                    "message": "Poruka je uspešno poslata. Odgovorićemo vam u najkraćem roku.",
                },
            )

        record = db.create_contact_message(
            full_name=payload.full_name,
            email=payload.email,
            phone=payload.phone,
            message=payload.message,
            consent=payload.consent,
            client_ip=client_ip,
        )
        mailer.send_contact_notification(record)

        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "ok": True,
                "inquiry_id": record["id"],
                "message": "Poruka je uspešno poslata. Odgovorićemo vam u najkraćem roku.",
            },
        )

    @application.get("/api/admin/inquiries")
    async def list_admin_inquiries(
        limit: int = Query(default=50, ge=1, le=200),
        x_admin_token: str | None = Header(default=None, alias="X-Admin-Token"),
    ) -> JSONResponse:
        if not verify_admin_token(x_admin_token, cfg.admin_token):
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "ok": False,
                    "error": "unauthorized",
                    "message": "Nevažeći ili nedostajući administratorski token.",
                },
            )

        appointments = db.list_appointments(limit=limit)
        contact_messages = db.list_contact_messages(limit=limit)

        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "ok": True,
                "appointments": appointments,
                "inquiries": contact_messages,
                "contact_messages": contact_messages,
            },
        )

    return application


app = create_app()
