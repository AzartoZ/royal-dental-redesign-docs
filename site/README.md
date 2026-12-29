# Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo) (Novi Sad)

Produkcijski FastAPI + SQLite backend i serviranje statičkog frontenda za sajt ordinacije **NovaDent Studio** (`Bulevar Primera 12 (demo), 21000 Novi Sad`).

## Zahtevi

- Python `3.12` (upravljan preko [`uv`](https://docs.astral.sh/uv/))

## Lokalno pokretanje (`uv`)

1. Kopiraj primer konfiguracije (opciono za lokalni razvoj — podrazumevane vrednosti rade bez `.env` fajla):
   ```powershell
   Copy-Item .env.example .env
   ```
   *(Za testiranje admin endpointa `GET /api/admin/inquiries`, upiši jak nasumičan `ADMIN_TOKEN` u `.env`.)*

2. Instaliraj zavisnosti:
   ```powershell
   D:\Apps\uv\uv.exe sync --python 3.12
   ```

3. Pokreni lokalni razvojni server:
   ```powershell
   D:\Apps\uv\uv.exe run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```
   Aplikacija je dostupna na `http://127.0.0.1:8000`.

## Pokretanje automatskih testova

```powershell
D:\Apps\uv\uv.exe run pytest -v
```

## API rute

- `GET /api/health` — status servisa i SQLite baze
- `GET /api/clinic` — verifikovani podaci ordinacije (usluge, cenovnik, radno vreme, recenzije)
- `POST /api/appointments` — zakazivanje termina (validacija, honeypot, rate limit, SQLite, email/outbox)
- `POST /api/contact` — opšta kontakt poruka (validacija, honeypot, rate limit, SQLite, email/outbox)
- `GET /api/admin/inquiries` — pregled upita za administratora (obavezan `X-Admin-Token` header)

## Deploy šabloni

Produkcijski šabloni nalaze se u `deploy/`:
- `deploy/Dockerfile`
- `deploy/nginx.conf.example`
- `deploy/_headers.example`

> **Bezbednosna napomena:** Nikada ne komituj `.env`, SQLite bazu ni `data/outbox/` u git. Pri povezivanju produkcijskog domena `novadent-demo.example`, **ne menjaj postojeće `MX` zapise**.
