"""Safe email delivery adapter supporting Resend, SMTP, and local outbox fallback.

Security guarantees:
- Never spoofs From: with the submitter's email (uses configured MAIL_FROM + Reply-To).
- Rejects CR/LF/NUL in all header fields.
- HTML-escapes all user-supplied values before rendering email HTML templates.
- Never logs secrets or API keys.
"""

from __future__ import annotations

import json
import logging
import smtplib
from email.message import EmailMessage
from typing import Any

import httpx

from app.config import Settings
from app.database import utc_now_iso
from app.security import escape_html, sanitize_header_value

logger = logging.getLogger("royal_dental.mailer")


class EmailService:
    """Notification mailer with safe local outbox fallback."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def send_appointment_notification(self, record: dict[str, Any]) -> str:
        subject = sanitize_header_value(
            f"[NovaDent Studio] Novi zahtev za termin ({record['id']}) — {record['service']}",
            field_name="subject",
        )
        reply_to = (
            sanitize_header_value(record["email"], field_name="reply_to")
            if record.get("email")
            else None
        )

        text_body = (
            f"Primljen je novi zahtev za zakazivanje termina.\n\n"
            f"ID zahteva: {record['id']}\n"
            f"Vreme (UTC): {record['created_at']}\n"
            f"Ime i prezime: {record['full_name']}\n"
            f"Telefon: {record['phone']}\n"
            f"Email: {record.get('email') or 'Nije unet'}\n"
            f"Usluga: {record['service']}\n"
            f"Željeni dan: {record.get('preferred_day') or 'Nije naveden'}\n"
            f"Željeno vreme: {record.get('preferred_time') or 'Nije navedeno'}\n"
            f"Napomena:\n{record.get('message') or 'Nema napomene'}\n"
        )

        html_body = (
            "<!doctype html><html lang='sr'><body style='font-family:sans-serif;color:#0C2329;'>"
            "<h2>Novi zahtev za zakazivanje termina</h2>"
            "<table cellpadding='6' cellspacing='0' border='0'>"
            f"<tr><td><strong>ID zahteva:</strong></td><td>{escape_html(record['id'])}</td></tr>"
            f"<tr><td><strong>Vreme (UTC):</strong></td><td>{escape_html(record['created_at'])}</td></tr>"
            f"<tr><td><strong>Ime i prezime:</strong></td><td>{escape_html(record['full_name'])}</td></tr>"
            f"<tr><td><strong>Telefon:</strong></td><td>{escape_html(record['phone'])}</td></tr>"
            f"<tr><td><strong>Email:</strong></td><td>{escape_html(record.get('email') or 'Nije unet')}</td></tr>"
            f"<tr><td><strong>Usluga:</strong></td><td>{escape_html(record['service'])}</td></tr>"
            f"<tr><td><strong>Željeni dan:</strong></td><td>{escape_html(record.get('preferred_day') or 'Nije naveden')}</td></tr>"
            f"<tr><td><strong>Željeno vreme:</strong></td><td>{escape_html(record.get('preferred_time') or 'Nije navedeno')}</td></tr>"
            "</table>"
            f"<p><strong>Napomena:</strong><br>{escape_html(record.get('message') or 'Nema napomene').replace(chr(10), '<br>')}</p>"
            "</body></html>"
        )

        return self._deliver(
            record_id=record["id"],
            subject=subject,
            text_body=text_body,
            html_body=html_body,
            reply_to=reply_to,
        )

    def send_contact_notification(self, record: dict[str, Any]) -> str:
        subject = sanitize_header_value(
            f"[NovaDent Studio] Nova kontakt poruka ({record['id']}) — {record['full_name']}",
            field_name="subject",
        )
        reply_to = sanitize_header_value(record["email"], field_name="reply_to")

        text_body = (
            f"Primljena je nova poruka putem kontakt forme.\n\n"
            f"ID poruke: {record['id']}\n"
            f"Vreme (UTC): {record['created_at']}\n"
            f"Ime i prezime: {record['full_name']}\n"
            f"Email: {record['email']}\n"
            f"Telefon: {record.get('phone') or 'Nije unet'}\n"
            f"Poruka:\n{record['message']}\n"
        )

        html_body = (
            "<!doctype html><html lang='sr'><body style='font-family:sans-serif;color:#0C2329;'>"
            "<h2>Nova kontakt poruka sa sajta</h2>"
            "<table cellpadding='6' cellspacing='0' border='0'>"
            f"<tr><td><strong>ID poruke:</strong></td><td>{escape_html(record['id'])}</td></tr>"
            f"<tr><td><strong>Vreme (UTC):</strong></td><td>{escape_html(record['created_at'])}</td></tr>"
            f"<tr><td><strong>Ime i prezime:</strong></td><td>{escape_html(record['full_name'])}</td></tr>"
            f"<tr><td><strong>Email:</strong></td><td>{escape_html(record['email'])}</td></tr>"
            f"<tr><td><strong>Telefon:</strong></td><td>{escape_html(record.get('phone') or 'Nije unet')}</td></tr>"
            "</table>"
            f"<p><strong>Poruka:</strong><br>{escape_html(record['message']).replace(chr(10), '<br>')}</p>"
            "</body></html>"
        )

        return self._deliver(
            record_id=record["id"],
            subject=subject,
            text_body=text_body,
            html_body=html_body,
            reply_to=reply_to,
        )

    def _deliver(
        self,
        *,
        record_id: str,
        subject: str,
        text_body: str,
        html_body: str,
        reply_to: str | None,
    ) -> str:
        mail_from = sanitize_header_value(self.settings.mail_from, field_name="from")
        mail_to = sanitize_header_value(self.settings.contact_to_email, field_name="to")

        provider = self.settings.email_provider
        if provider == "resend" and self.settings.resend_api_key:
            try:
                self._send_via_resend(
                    mail_from=mail_from,
                    mail_to=mail_to,
                    reply_to=reply_to,
                    subject=subject,
                    text_body=text_body,
                    html_body=html_body,
                )
                return "resend"
            except Exception:
                logger.warning(
                    "Resend delivery failed for %s; falling back to local outbox.",
                    record_id,
                )
                self._write_local_outbox(
                    record_id=record_id,
                    mail_from=mail_from,
                    mail_to=mail_to,
                    reply_to=reply_to,
                    subject=subject,
                    text_body=text_body,
                    html_body=html_body,
                    delivery_mode="resend_fallback_outbox",
                )
                return "outbox_fallback"

        if provider == "smtp" and self.settings.smtp_host:
            try:
                self._send_via_smtp(
                    mail_from=mail_from,
                    mail_to=mail_to,
                    reply_to=reply_to,
                    subject=subject,
                    text_body=text_body,
                    html_body=html_body,
                )
                return "smtp"
            except Exception:
                logger.warning(
                    "SMTP delivery failed for %s; falling back to local outbox.",
                    record_id,
                )
                self._write_local_outbox(
                    record_id=record_id,
                    mail_from=mail_from,
                    mail_to=mail_to,
                    reply_to=reply_to,
                    subject=subject,
                    text_body=text_body,
                    html_body=html_body,
                    delivery_mode="smtp_fallback_outbox",
                )
                return "outbox_fallback"

        self._write_local_outbox(
            record_id=record_id,
            mail_from=mail_from,
            mail_to=mail_to,
            reply_to=reply_to,
            subject=subject,
            text_body=text_body,
            html_body=html_body,
            delivery_mode="local_outbox",
        )
        return "local_outbox"

    def _send_via_resend(
        self,
        *,
        mail_from: str,
        mail_to: str,
        reply_to: str | None,
        subject: str,
        text_body: str,
        html_body: str,
    ) -> None:
        payload: dict[str, Any] = {
            "from": mail_from,
            "to": [mail_to],
            "subject": subject,
            "text": text_body,
            "html": html_body,
        }
        if reply_to:
            payload["reply_to"] = reply_to

        headers = {
            "Authorization": f"Bearer {self.settings.resend_api_key}",
            "Content-Type": "application/json",
        }
        with httpx.Client(timeout=10.0) as client:
            response = client.post("https://api.resend.com/emails", json=payload, headers=headers)
            response.raise_for_status()

    def _send_via_smtp(
        self,
        *,
        mail_from: str,
        mail_to: str,
        reply_to: str | None,
        subject: str,
        text_body: str,
        html_body: str,
    ) -> None:
        msg = EmailMessage()
        msg["From"] = mail_from
        msg["To"] = mail_to
        msg["Subject"] = subject
        if reply_to:
            msg["Reply-To"] = reply_to
        msg.set_content(text_body)
        msg.add_alternative(html_body, subtype="html")

        with smtplib.SMTP(self.settings.smtp_host, self.settings.smtp_port, timeout=10.0) as server:
            server.ehlo()
            if server.has_extn("starttls"):
                server.starttls()
                server.ehlo()
            if self.settings.smtp_user and self.settings.smtp_pass:
                server.login(self.settings.smtp_user, self.settings.smtp_pass)
            server.send_message(msg)

    def _write_local_outbox(
        self,
        *,
        record_id: str,
        mail_from: str,
        mail_to: str,
        reply_to: str | None,
        subject: str,
        text_body: str,
        html_body: str,
        delivery_mode: str,
    ) -> None:
        self.settings.outbox_dir.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(ch for ch in record_id if ch.isalnum() or ch in ("-", "_")) or "mail"
        outbox_file = self.settings.outbox_dir / f"{safe_name}.json"
        envelope = {
            "record_id": record_id,
            "logged_at": utc_now_iso(),
            "delivery_mode": delivery_mode,
            "from": mail_from,
            "to": mail_to,
            "reply_to": reply_to,
            "subject": subject,
            "text": text_body,
            "html": html_body,
        }
        outbox_file.write_text(
            json.dumps(envelope, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
