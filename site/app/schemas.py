"""Strict Pydantic v2 request schemas with Serbian validation messages."""

from __future__ import annotations

import re
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, TypeAdapter, ValidationError, field_validator

_EMAIL_ADAPTER = TypeAdapter(EmailStr)
_PHONE_ALLOWED_RE = re.compile(r"^[0-9+\-\s()/.]+$")
_FORBIDDEN_HEADER_CHARS = ("\r", "\n", "\x00")


def _reject_header_injection(raw: str) -> None:
    if any(ch in raw for ch in _FORBIDDEN_HEADER_CHARS):
        raise ValueError("Polje sadrži nedozvoljene kontrolne znakove.")


def _clean_single_line(
    value: Any,
    *,
    required: bool,
    min_len: int,
    max_len: int,
    label: str,
) -> str | None:
    if value is None:
        if required:
            raise ValueError(f"Polje „{label}“ je obavezno.")
        return None
    if not isinstance(value, str):
        raise ValueError(f"Polje „{label}“ mora biti tekst.")

    # Check raw string BEFORE strip so trailing \r\n header injections are rejected.
    _reject_header_injection(value)
    cleaned = value.strip()

    if not cleaned:
        if required:
            raise ValueError(f"Polje „{label}“ je obavezno.")
        return None
    if len(cleaned) < min_len:
        raise ValueError(f"Polje „{label}“ mora imati najmanje {min_len} znaka.")
    if len(cleaned) > max_len:
        raise ValueError(f"Polje „{label}“ može imati najviše {max_len} znakova.")
    return cleaned


def _clean_phone(value: Any, *, required: bool) -> str | None:
    cleaned = _clean_single_line(
        value,
        required=required,
        min_len=6,
        max_len=30,
        label="Broj telefona",
    )
    if cleaned is None:
        return None
    if not _PHONE_ALLOWED_RE.fullmatch(cleaned):
        raise ValueError("Unesite ispravan broj telefona (npr. 060/000-0000 ili +381 60 000 0000).")
    digit_count = sum(ch.isdigit() for ch in cleaned)
    if digit_count < 6 or digit_count > 15:
        raise ValueError("Broj telefona mora sadržati između 6 i 15 cifara.")
    return cleaned


def _clean_email(value: Any, *, required: bool) -> str | None:
    cleaned = _clean_single_line(
        value,
        required=required,
        min_len=5,
        max_len=160,
        label="Email adresa",
    )
    if cleaned is None:
        return None
    try:
        validated = str(_EMAIL_ADAPTER.validate_python(cleaned))
    except ValidationError as exc:
        raise ValueError("Unesite ispravnu email adresu.") from exc
    return validated


def _clean_message(
    value: Any,
    *,
    required: bool,
    min_len: int,
    max_len: int,
) -> str | None:
    if value is None:
        if required:
            raise ValueError("Polje „Poruka“ je obavezno.")
        return None
    if not isinstance(value, str):
        raise ValueError("Polje „Poruka“ mora biti tekst.")
    if "\x00" in value:
        raise ValueError("Poruka sadrži nedozvoljene kontrolne znakove.")
    cleaned = value.strip()
    if not cleaned:
        if required:
            raise ValueError("Polje „Poruka“ je obavezno.")
        return None
    if len(cleaned) < min_len:
        raise ValueError(f"Poruka mora imati najmanje {min_len} znakova.")
    if len(cleaned) > max_len:
        raise ValueError(f"Poruka može imati najviše {max_len} znakova.")
    return cleaned


def _validate_consent(value: Any) -> bool:
    if value is not True:
        raise ValueError("Potrebna je saglasnost za obradu podataka pre slanja zahteva.")
    return True


def _clean_honeypot(value: Any) -> str:
    if value is None:
        return ""
    if not isinstance(value, str):
        return str(value)[:200]
    return value.strip()[:200]


class AppointmentRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    full_name: str
    phone: str
    email: str | None = None
    service: str
    preferred_day: str | None = None
    preferred_time: str | None = None
    message: str | None = None
    consent: bool
    website: str = ""

    @field_validator("full_name", mode="before")
    @classmethod
    def validate_full_name(cls, v: Any) -> str:
        result = _clean_single_line(v, required=True, min_len=2, max_len=120, label="Ime i prezime")
        assert result is not None
        return result

    @field_validator("phone", mode="before")
    @classmethod
    def validate_phone(cls, v: Any) -> str:
        result = _clean_phone(v, required=True)
        assert result is not None
        return result

    @field_validator("email", mode="before")
    @classmethod
    def validate_email(cls, v: Any) -> str | None:
        return _clean_email(v, required=False)

    @field_validator("service", mode="before")
    @classmethod
    def validate_service(cls, v: Any) -> str:
        result = _clean_single_line(v, required=True, min_len=2, max_len=120, label="Usluga")
        assert result is not None
        return result

    @field_validator("preferred_day", mode="before")
    @classmethod
    def validate_preferred_day(cls, v: Any) -> str | None:
        return _clean_single_line(v, required=False, min_len=2, max_len=60, label="Željeni dan")

    @field_validator("preferred_time", mode="before")
    @classmethod
    def validate_preferred_time(cls, v: Any) -> str | None:
        return _clean_single_line(v, required=False, min_len=2, max_len=60, label="Željeno vreme")

    @field_validator("message", mode="before")
    @classmethod
    def validate_message(cls, v: Any) -> str | None:
        return _clean_message(v, required=False, min_len=1, max_len=1500)

    @field_validator("consent", mode="before")
    @classmethod
    def validate_consent(cls, v: Any) -> bool:
        return _validate_consent(v)

    @field_validator("website", mode="before")
    @classmethod
    def validate_website(cls, v: Any) -> str:
        return _clean_honeypot(v)


class ContactRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")

    full_name: str
    email: str
    phone: str | None = None
    message: str
    consent: bool
    website: str = ""

    @field_validator("full_name", mode="before")
    @classmethod
    def validate_full_name(cls, v: Any) -> str:
        result = _clean_single_line(v, required=True, min_len=2, max_len=120, label="Ime i prezime")
        assert result is not None
        return result

    @field_validator("email", mode="before")
    @classmethod
    def validate_email(cls, v: Any) -> str:
        result = _clean_email(v, required=True)
        assert result is not None
        return result

    @field_validator("phone", mode="before")
    @classmethod
    def validate_phone(cls, v: Any) -> str | None:
        return _clean_phone(v, required=False)

    @field_validator("message", mode="before")
    @classmethod
    def validate_message(cls, v: Any) -> str:
        result = _clean_message(v, required=True, min_len=5, max_len=2000)
        assert result is not None
        return result

    @field_validator("consent", mode="before")
    @classmethod
    def validate_consent(cls, v: Any) -> bool:
        return _validate_consent(v)

    @field_validator("website", mode="before")
    @classmethod
    def validate_website(cls, v: Any) -> str:
        return _clean_honeypot(v)
