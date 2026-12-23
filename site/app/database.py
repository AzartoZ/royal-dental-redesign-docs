"""SQLite persistence layer using strictly parameterized queries."""

from __future__ import annotations

import secrets
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format with Z suffix."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def generate_record_id(prefix: str) -> str:
    """Generate a readable unique ID such as RD-20261223-A4F9C2."""
    date_part = datetime.now(timezone.utc).strftime("%Y%m%d")
    random_part = secrets.token_hex(3).upper()
    return f"{prefix}-{date_part}-{random_part}"


class Database:
    """Thin SQLite repository for appointments and contact_messages."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(self.db_path), timeout=5.0)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("PRAGMA foreign_keys=ON;")
            conn.execute("PRAGMA busy_timeout=5000;")
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def init_db(self) -> None:
        """Create required tables and indexes if they do not exist."""
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS appointments (
                    id TEXT PRIMARY KEY,
                    full_name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT,
                    service TEXT NOT NULL,
                    preferred_day TEXT,
                    preferred_time TEXT,
                    message TEXT,
                    consent INTEGER NOT NULL DEFAULT 1,
                    client_ip TEXT,
                    status TEXT NOT NULL DEFAULT 'new',
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_appointments_created_at
                ON appointments (created_at DESC)
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS contact_messages (
                    id TEXT PRIMARY KEY,
                    full_name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    phone TEXT,
                    message TEXT NOT NULL,
                    consent INTEGER NOT NULL DEFAULT 1,
                    client_ip TEXT,
                    status TEXT NOT NULL DEFAULT 'new',
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_contact_messages_created_at
                ON contact_messages (created_at DESC)
                """
            )

    def check_health(self) -> bool:
        """Execute a lightweight connectivity check."""
        try:
            with self._connect() as conn:
                row = conn.execute("SELECT 1 AS ok").fetchone()
                return bool(row and row["ok"] == 1)
        except sqlite3.Error:
            return False

    def create_appointment(
        self,
        *,
        full_name: str,
        phone: str,
        email: str | None,
        service: str,
        preferred_day: str | None,
        preferred_time: str | None,
        message: str | None,
        consent: bool,
        client_ip: str | None,
    ) -> dict[str, Any]:
        record_id = generate_record_id("RD")
        created_at = utc_now_iso()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO appointments (
                    id, full_name, phone, email, service,
                    preferred_day, preferred_time, message,
                    consent, client_ip, status, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    full_name,
                    phone,
                    email,
                    service,
                    preferred_day,
                    preferred_time,
                    message,
                    1 if consent else 0,
                    client_ip,
                    "new",
                    created_at,
                ),
            )
        return {
            "id": record_id,
            "full_name": full_name,
            "phone": phone,
            "email": email,
            "service": service,
            "preferred_day": preferred_day,
            "preferred_time": preferred_time,
            "message": message,
            "consent": consent,
            "status": "new",
            "created_at": created_at,
        }

    def create_contact_message(
        self,
        *,
        full_name: str,
        email: str,
        phone: str | None,
        message: str,
        consent: bool,
        client_ip: str | None,
    ) -> dict[str, Any]:
        record_id = generate_record_id("INQ")
        created_at = utc_now_iso()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO contact_messages (
                    id, full_name, email, phone, message,
                    consent, client_ip, status, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    record_id,
                    full_name,
                    email,
                    phone,
                    message,
                    1 if consent else 0,
                    client_ip,
                    "new",
                    created_at,
                ),
            )
        return {
            "id": record_id,
            "full_name": full_name,
            "email": email,
            "phone": phone,
            "message": message,
            "consent": consent,
            "status": "new",
            "created_at": created_at,
        }

    def list_appointments(self, limit: int = 50) -> list[dict[str, Any]]:
        safe_limit = max(1, min(int(limit), 200))
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT
                    id, full_name, phone, email, service,
                    preferred_day, preferred_time, message,
                    consent, status, created_at
                FROM appointments
                ORDER BY created_at DESC, rowid DESC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return [
            {
                "id": row["id"],
                "full_name": row["full_name"],
                "phone": row["phone"],
                "email": row["email"],
                "service": row["service"],
                "preferred_day": row["preferred_day"],
                "preferred_time": row["preferred_time"],
                "message": row["message"],
                "consent": bool(row["consent"]),
                "status": row["status"],
                "created_at": row["created_at"],
            }
            for row in rows
        ]

    def list_contact_messages(self, limit: int = 50) -> list[dict[str, Any]]:
        safe_limit = max(1, min(int(limit), 200))
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT
                    id, full_name, email, phone, message,
                    consent, status, created_at
                FROM contact_messages
                ORDER BY created_at DESC, rowid DESC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
        return [
            {
                "id": row["id"],
                "full_name": row["full_name"],
                "email": row["email"],
                "phone": row["phone"],
                "message": row["message"],
                "consent": bool(row["consent"]),
                "status": row["status"],
                "created_at": row["created_at"],
            }
            for row in rows
        ]
