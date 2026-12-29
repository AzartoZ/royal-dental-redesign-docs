# Architecture & Deploy Plan: Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)

- **Slug:** `royal-dental-novi-sad`
- **Datum:** `2026-12-23`
- **Izvor:** `brief.md`
- **Repo / App folder (`APP_PATH`):** `C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad`
- **3D Blender projektni folder:** `D:\BlenderWebProjects\royal-dental-novi-sad`
- **Status (`ARCH_STATUS`):** `implemented` *(backend, testovi i deploy šabloni implementirani i verifikovani kroz `pytest` i QA reviziju)*

---

## 1. Tech Stack i obrazloženje

- **Frontend:** Modularni **HTML5 + CSS3** (design tokens, glass/3D UI depth, responsive mobile-first, `latin-ext` tipografija) + **Vanilla ES Modules** (`main.js`, `motion-3d.js`, `booking.js`), serviran direktno kroz FastAPI.
- **3D & Motion:** Realan 3D dentalni centerpiece modelovan i renderovan u **Blender 5.3.1** (`D:\SteamLibrary\steamapps\common\Blender\blender.exe`), projektni `.blend` i sirovi render fajlovi na `D:\BlenderWebProjects\royal-dental-novi-sad\`, optimizovani preko **ffmpeg 9.1** (`D:\Apps\ffmpeg\ffmpeg-9.1-full_build\bin\ffmpeg.exe`) u web-ready format (`WebM VP9` transparentni video + `H.264 MP4` fallback + `WebP` poster + `.glb` eksport) u `static/media/`, uz CSS 3D perspective tilt / parallax kartice i obaveznu podršku za `prefers-reduced-motion`.
- **Backend / API:** **Python 3.12** (upravljan preko `uv` — `D:\Apps\uv\uv.exe`) + **FastAPI** + **Uvicorn** + **Pydantic v2** (validacija, honeypot spam zaštita, in-memory rate limiter po IP adresi, HTTP bezbednosni headeri, servisiranje statike i API ruta).
- **Baza / Storage:** **SQLite** (ugrađen Python `sqlite3`, fajl baze `data/royal_dental.db` van `static/` direktorijuma, automatska inicijalizacija šeme pri pokretanju) za perzistenciju zakazivanja (`appointments`) i opštih poruka (`contact_messages`).
- **Email / Forme servis:** Modularni adapter `app/mailer.py` sa podrškom za **Resend API** (preko `httpx`) ili **SMTP** (preko env promenljivih) i bezbednim lokalnim fallbackom (upis u SQLite + bezbedna JSON/tekst kopija u `data/outbox/` bez rušenja zahteva i bez curenja tajni kada API ključ nije podešen). Obavezno korišćenje sopstvene verifikovane `MAIL_FROM` adrese i `Reply-To` headera za adresu pacijenta (nikad ne lažirati `From:`), uz odbijanje `\r`/`\n` i HTML escape korisničkog sadržaja.
- **Hosting / Deploy:** Linux VPS / Docker (FastAPI + Uvicorn iza Nginx reverse proxy-ja sa HTTPS/Let's Encrypt) ili Python PaaS (Hetzner VPS / Render / Fly.io + Cloudflare DNS/SSL proxy). Pripremljeni šabloni u `deploy/`.
- **Zašto baš ovaj stack:** Na lokalnoj razvojnoj mašini `node`/`npm` nije instaliran, dok su dostupni `uv`, `Blender 5.3.1` i `ffmpeg 9.1`. FastAPI + SQLite + modularni HTML5/CSS3/Vanilla ES moduli eliminišu nepotreban Node build alat, obezbeđuju vrhunsku brzinu učitavanja, čist SEO/Schema.org `Dentist` JSON-LD, punu server-side bezbednost formi i jednostavan self-hosted ili Docker deploy.

---

## 2. Struktura koda i modularno razgraničenje slojeva

Radi čiste arhitekture i nezavisnog održavanja, serverski i klijentski slojevi u `APP_PATH` su jasno razdvojeni:

```text
C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad/
├── pyproject.toml                   # [backend-sloj] Python 3.12 + uv zavisnosti (fastapi, uvicorn, pydantic[email], httpx, pytest)
├── .env.example                     # [backend-sloj] Samo imena promenljivih (nikad tajne!)
├── .gitignore                       # [backend-sloj] Ignoriše .venv, .env, data/*.db, data/outbox/, __pycache__
├── README.md                        # [dokumentacija] Kratko uputstvo za lokalno pokretanje preko uv
├── data/                            # [runtime] SQLite baza (royal_dental.db) i lokalni outbox (nisu u gitu)
├── app/                             # [backend-sloj] Kompletan FastAPI backend
│   ├── __init__.py
│   ├── main.py                      # FastAPI app, rute (/api/*, /, /politika-privatnosti, /robots.txt, /sitemap.xml, /static)
│   ├── config.py                    # Učitavanje env podešavanja sa bezbednim lokalnim defaultima
│   ├── database.py                  # SQLite konekcija (parametrizovani upiti), tabele appointments i contact_messages
│   ├── schemas.py                   # Pydantic v2 request šeme, CRLF zaštita i poruke grešaka na srpskom
│   ├── security.py                  # Bezbednosni HTTP headeri middleware, IP sliding-window rate limiter, admin token, HTML escape
│   ├── mailer.py                    # Email adapter (Resend / SMTP / lokalni data/outbox/ fallback)
│   └── clinic_data.py               # Verifikovani podaci ordinacije (9 usluga, 5 grupa / 19 stavki cenovnika, radno vreme, 3 recenzije)
├── tests/                           # [test-sloj] Automatski API i bezbednosni testovi
│   └── test_api.py                  # Pytest + FastAPI TestClient testovi za sve endpointe, validaciju, CRLF, honeypot, rate limit, 401
├── deploy/                          # [infra-sloj] Produkcijski šabloni (bez pokretanja live deploya!)
│   ├── Dockerfile                   # Python 3.12 slim + uv + non-root appuser + HEALTHCHECK
│   ├── nginx.conf.example           # Reverse proxy + HTTPS/www redirect + security headers + gzip/cache
│   └── _headers.example             # Referentna pravila za Cloudflare/reverse proxy bezbednosne headere
└── static/                          # [frontend-sloj] Kompletan klijentski interfejs i optimizovani mediji
    ├── index.html                   # Glavna stranica (SEO, OG, Schema.org Dentist JSON-LD)
    ├── politika-privatnosti.html    # Stranica politike privatnosti
    ├── robots.txt                   # Pravila za pretraživače
    ├── sitemap.xml                  # Mapa sajta
    ├── css/
    │   ├── tokens.css               # Design tokeni (boje, tipografija, spacing, senke, z-index, radius)
    │   └── styles.css               # Komponente, layout, responsive pravila, 3D/glass stilovi, reduced-motion
    ├── js/
    │   ├── main.js                  # Navigacija, filter cenovnika, smooth scroll, dinamička godina, interakcije
    │   ├── motion-3d.js             # Kontrola 3D dentalnog videa/postera, 3D tilt/parallax kartica, reduced-motion guard
    │   └── booking.js               # Validacija i fetch submit za POST /api/appointments i POST /api/contact
    └── media/                       # Optimizovani finalni mediji (kopirani iz D:\BlenderWebProjects\royal-dental-novi-sad\)
        ├── dental-hero.webm         # Transparentni VP9 3D video
        ├── dental-hero.mp4          # H.264 fallback video
        ├── dental-hero-poster.webp  # LCP poster slika
        ├── dental-hero.glb          # Opcioni 3D GLB model (arhiva / progresivno unapređenje)
        ├── favicon.svg              # Ikonica sajta
        └── og-image.webp            # Open Graph kartica (1200x630)
```

### Pravilo putanja statičkih fajlova (Frontend ↔ Backend ugovor)
- FastAPI montira `static/` pod prefiksom **`/static`**, dok HTML i SEO korenske putanje servira eksplicitno:
  - `GET /` → `static/index.html`
  - `GET /politika-privatnosti` i `GET /politika-privatnosti.html` → `static/politika-privatnosti.html`
  - `GET /robots.txt` → `static/robots.txt`
  - `GET /sitemap.xml` → `static/sitemap.xml`
  - `GET /static/*` → svi CSS, JS i media fajlovi (`/static/css/tokens.css`, `/static/js/main.js`, `/static/media/dental-hero.webm` itd.)
- *SEO migracija starih URL-ova (opciono 301 u FastAPI/Nginx):* stare WordPress rute `/usluge/`, `/cenovnik/`, `/komentari-pacijenata/`, `/stomatoloska-ordinacija/`, `/kontakt/` mogu se 301 preusmeriti na odgovarajuće sekcije na `/` (`/#usluge`, `/#cenovnik`, `/#iskustva`, `/#o-ordinaciji`, `/#kontakt`) kako se ne bi izgubio postojeći SEO saobraćaj.

---

## 3. API / Backend ugovori

Svi API endpointi primaju i vraćaju `application/json; charset=utf-8`.

### 3.1 `GET /api/health`
- **Namena:** Provera dostupnosti aplikacije i SQLite konekcije (monitoring / smoke test).
- **Odgovor `200 OK`:**
  ```json
  {
    "ok": true,
    "service": "royal-dental-api",
    "status": "healthy",
    "db": "ok"
  }
  ```

### 3.2 `GET /api/clinic`
- **Namena:** Vraća verifikovane podatke ordinacije iz `app/clinic_data.py` (kontakt, adresa, radno vreme, 9 usluga, kategorisani cenovnik sa napomenom o plaćanju u dinarskoj protivvrednosti, načela rada i 3 verifikovane recenzije).
- **Odgovor `200 OK`:**
  ```json
  {
    "name": "Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)",
    "address": "Bulevar Primera 12 (demo), 21000 Novi Sad",
    "phone_display": "060/000-0000",
    "phone_e164": "+381 60 000 0000",
    "email": "kontakt@novadent-demo.example",
    "free_first_exam": "Prvi pregled je besplatan (konsultacije, analiza RTG snimaka i izrada plana terapije).",
    "working_hours": [...],
    "principles": [...],
    "services": [...],
    "pricing_note": "Cene su izražene u evrima (€), plaćanje isključivo u dinarskoj protivvrednosti.",
    "pricing": [...],
    "testimonials": [...]
  }
  ```

### 3.3 `POST /api/appointments`
- **Namena:** Podnošenje zahteva za zakazivanje termina (uključujući besplatan prvi pregled).
- **Payload (JSON):**
  ```json
  {
    "full_name": "Marko Petrović",
    "phone": "+381 63 123 456",
    "email": "marko@example.com",
    "service": "Besplatan prvi pregled",
    "preferred_day": "Ponedeljak",
    "preferred_time": "14:00–19:00",
    "message": "Želim konsultacije i pregled.",
    "consent": true,
    "website": ""
  }
  ```
- **Server-side validacija (Pydantic v2):**
  - `full_name`: obavezno, očišćeno (strip), `2–120` znakova.
  - `phone`: obavezno, `6–30` znakova, dozvoljeni cifre, razmaci i `+-()/`.
  - `email`: opciono (`""` ili `null` dozvoljeno), ako je uneto mora biti validan email format (`max 160` znakova).
  - `service`: obavezno, `2–120` znakova.
  - `preferred_day`: opciono, `max 60` znakova.
  - `preferred_time`: opciono, `max 60` znakova.
  - `message`: opciono, `max 1500` znakova.
  - `consent`: obavezno, mora biti tačno `true`.
  - `website`: honeypot polje (skriveno za ljude); ako je neprazno → tiho vraća `201 Created` bez upisa u SQLite bazu i bez slanja mejla (ne otkriva botu da je blokiran).
  - Zaštita od email header injection-a: `\r`, `\n` i `\x00` se odbijaju pre `.strip()` sa `422 Unprocessable Entity`.
- **Spam & bezbednosna zaštita:** Honeypot polje `website` + IP sliding-window rate limit (podrazumevano max `5` zahteva u `600` sekundi po IP adresi, vraća `429 Too Many Requests` sa `Retry-After`).
- **Odgovori:**
  - `201 Created`: `{ "ok": true, "booking_id": "RD-20261223-XXXXXX", "message": "Zahtev za zakazivanje je uspešno primljen. Javićemo vam se uskoro radi potvrde termina." }`
  - `413 Payload Too Large`: `{ "ok": false, "error": "payload_too_large", "message": "..." }`
  - `422 Unprocessable Entity`: `{ "ok": false, "error": "validation_error", "message": "Proverite označena polja i pokušajte ponovo.", "errors": { "polje": "poruka na srpskom" } }`
  - `429 Too Many Requests`: `{ "ok": false, "error": "rate_limited", "message": "Poslali ste previše zahteva. Pokušajte ponovo za nekoliko minuta." }` *(sa `Retry-After` headerom)*
  - `500 Internal Server Error`: `{ "ok": false, "error": "server_error", "message": "Došlo je do greške pri obradi zahteva. Pozovite nas direktno na 060/000-0000." }` *(bez stack trace-a!)*

### 3.4 `POST /api/contact`
- **Namena:** Slanje opšteg pitanja ordinaciji.
- **Payload (JSON):**
  ```json
  {
    "full_name": "Jelena Jovanović",
    "phone": "+381 64 987 654",
    "email": "jelena@example.com",
    "message": "Da li je potrebno da ponesem postojeći RTG snimak na prvi pregled?",
    "consent": true,
    "website": ""
  }
  ```
- **Server-side validacija (Pydantic v2):**
  - `full_name`: obavezno, `2–120` znakova.
  - `phone`: opciono (`""` ili `null`), ako je uneto `6–30` znakova i validni telefonski znakovi.
  - `email`: obavezno, validan email format (`max 160` znakova).
  - `message`: obavezno, `5–2000` znakova.
  - `consent`: obavezno, mora biti `true`.
  - `website`: honeypot polje (mora biti prazno).
- **Odgovori:**
  - `201 Created`: `{ "ok": true, "inquiry_id": "INQ-20261223-XXXX", "message": "Poruka je uspešno poslata. Odgovorićemo vam u najkraćem roku." }`
  - `400` / `422` / `429` / `500` — isti standardizovan JSON format kao kod `POST /api/appointments`.

### 3.5 `GET /api/admin/inquiries`
- **Namena:** Bezbedan pregled primljenih zakazivanja i kontakt poruka za administratora/ordinaciju.
- **Autentifikacija:** Obavezan HTTP header `X-Admin-Token`, proveren poređenjem u konstantnom vremenu (`secrets.compare_digest`) sa `ADMIN_TOKEN` (ili aliasom `ADMIN_API_TOKEN`) iz okruženja.
- **Query parametri:** `limit` (opciono, default `50`, min `1`, max `200`).
- **Odgovori:**
  - `200 OK` *(sa `Cache-Control: no-store`)*: `{ "ok": true, "appointments": [...], "inquiries": [...], "contact_messages": [...] }`
  - `401 Unauthorized`: `{ "ok": false, "error": "unauthorized", "message": "Nevažeći ili nedostajući administratorski token." }` *(vraća se i ako `ADMIN_TOKEN` nije konfigurisan!)*

---

## 4. Environment Variables (`.env.example`)

> Tajne **nikad** ne smeju u git ni u `static/` klijentski kod.

| Promenljiva | Gde se koristi | Opis | Obavezna |
| :--- | :--- | :--- | :--- |
| `APP_ENV` | Backend | Okruženje (`development` / `staging` / `production`) | Da |
| `APP_HOST` | Backend | Bind adresa servera (default `127.0.0.1`) | Ne |
| `APP_PORT` | Backend | Port servera (default `8000`) | Ne |
| `PUBLIC_SITE_URL` | Backend / SEO | Kanonski URL sajta (npr. `https://novadent-demo.example`) | Da |
| `DATABASE_PATH` | Backend | Putanja do SQLite fajla (default `data/royal_dental.db`) | Ne |
| `CONTACT_TO_EMAIL` | Backend (Mailer) | Ciljni email ordinacije (`kontakt@novadent-demo.example`) | Za email slanje |
| `EMAIL_PROVIDER` | Backend (Mailer) | `local` (bezbedan lokalni `data/outbox/` log), `resend` ili `smtp` *(alias `MAIL_PROVIDER`)* | Ne (`local` default) |
| `MAIL_FROM` | Backend (Mailer) | Verifikovana adresa pošiljaoca (npr. `noreply@novadent-demo.example`) | Za `resend`/`smtp` |
| `RESEND_API_KEY` | Backend (Mailer) | API ključ za Resend (samo ako je `EMAIL_PROVIDER=resend`) | Uslovno |
| `SMTP_HOST` / `SMTP_PORT` / `SMTP_USER` / `SMTP_PASS` | Backend (Mailer) | SMTP kredencijali (samo ako je `EMAIL_PROVIDER=smtp`) | Uslovno |
| `ADMIN_TOKEN` | Backend | Jak nasumični token za `GET /api/admin/inquiries` (`X-Admin-Token`, alias `ADMIN_API_TOKEN`) | Da (u prod) |
| `ALLOWED_ORIGINS` | Backend (CORS) | Dozvoljeni domeni (comma-separated, default samo sopstveni origin) | Ne |
| `RATE_LIMIT_MAX` | Backend | Maksimalan broj POST zahteva po prozoru po IP adresi (default `5`, alias `RATE_LIMIT_MAX_REQUESTS`) | Ne |
| `RATE_LIMIT_WINDOW_SEC` | Backend | Trajanje rate-limit prozora u sekundama (default `600`, alias `RATE_LIMIT_WINDOW_SECONDS`) | Ne |
| `TRUST_PROXY_HEADERS` | Backend | Da li se veruje proxy headerima (`CF-Connecting-IP` / `X-Real-IP` / desni `X-Forwarded-For`); default `false` | Ne (`false` default) |
| `TRUSTED_PROXY_IPS` | Backend | Opciona comma-separated lista pouzdanih proxy IP adresa kada je `TRUST_PROXY_HEADERS=true` (npr. `127.0.0.1,::1`) | Ne |

---

## 5. Osnovna bezbednost & HTTP headers (Baseline)

- [x] **HTTP bezbednosni headeri** podešeni kroz FastAPI middleware (`app/security.py`) i Nginx/Cloudflare šablone (`deploy/nginx.conf.example`, `deploy/_headers.example`):
  - `X-Content-Type-Options: nosniff`
  - `Referrer-Policy: strict-origin-when-cross-origin`
  - `X-Frame-Options: SAMEORIGIN`
  - `Permissions-Policy: camera=(), microphone=(), geolocation=()`
  - `Strict-Transport-Security: max-age=31536000; includeSubDomains` *(aktivno kad je `APP_ENV=production` ili HTTPS)*
  - `Content-Security-Policy`: `default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; media-src 'self' blob:; frame-src https://www.google.com https://maps.google.com; connect-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'`
- [x] **Nema hardkodovanih tajni ni debug ruta u produkciji** (`/docs`, `/redoc`, `/openapi.json` isključeni kada je `APP_ENV=production`).
- [x] **Server-side validacija i parametrizovani SQL upiti** (`?` placeholderi u `sqlite3`, nikada string interpolacija), odbijanje `\r`/`\n` header injection-a, maksimalna veličina tela (`32 KB`), bez stack trace-a u `500` odgovorima.
- [x] **Spam i brute-force zaštita:** honeypot polje `website` (tiho `201` bez upisa/slanja), IP sliding-window rate limiting na `POST /api/appointments` i `POST /api/contact`, i `secrets.compare_digest` provera za `X-Admin-Token` (fail-closed `401` ako token nije podešen).
- [x] **Siguran email header i HTML body:** `From` je uvek verifikovan domen aplikacije (`MAIL_FROM`), email pacijenta ide isključivo u `Reply-To` nakon sanitizacije CRLF znakova, a svi korisnički unosi se HTML-escape-uju pre ubacivanja u HTML email šablon.
- [ ] **Forsiran HTTPS u produkciji** (Nginx / Cloudflare redirect `http://` → `https://` + kanonski `novadent-demo.example` — primenjuje se pri produkcijskom deployu nakon odobrenja korisnika).
- [ ] *Napomena: dublji bezbednosni pregled i testiranje sprovode se isključivo na staging/odobrenoj instanci pre produkcije.*

---

## 6. Lokalno pokretanje, Deploy, DNS, Backup i Rollback

- **Instalacija i lokalno pokretanje (`uv`):**
  ```powershell
  cd C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad
  D:\Apps\uv\uv.exe sync --python 3.12
  D:\Apps\uv\uv.exe run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
  ```
- **Pokretanje automatskih testova:**
  ```powershell
  cd C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad
  D:\Apps\uv\uv.exe run pytest -v
  ```
- **Preview / Staging URL:** `http://127.0.0.1:8000` (lokalno okruženje za QA verifikaciju) → nakon odobrenja VPS staging poddomen (npr. `staging.novadent-demo.example`).
- **Produkcija URL:** `https://novadent-demo.example/` *(deploy isključivo posle ručnog odobrenja klijenta i vlasnika agencije)*.
- **DNS zapisi (A / CNAME / MX / SPF / DKIM):**
  - Pre promene `A` / `CNAME` zapisa obavezno sačuvati snapshot postojećih DNS zapisa.
  - **STROGO ZABRANJENO dirati postojeće `MX` zapise** kako email `kontakt@novadent-demo.example` ne bi prestao da radi.
  - Za pouzdanu isporuku mejlova sa formi dodati odgovarajući `SPF` i `DKIM` zapis odabranog provajdera (Resend ili postojeći SMTP).
- **Backup strategija:**
  - Pre prelaska na novi sajt: pun backup starog WordPress sajta i baze.
  - U produkciji: dnevni automatski backup SQLite baze (`sqlite3 .backup` komanda — bez kopiranja otvorenog fajla) sa čuvanjem 14 dana van servera.
- **Rollback koraci:**
  1. Kod Docker/VPS deploya: vratiti prethodni Docker image tag / git commit i restartovati servis (`docker compose up -d`).
  2. Kod DNS migracije sa starog sajta: vratiti prethodni `A` zapis starog hostinga (TTL spustiti na 300s 24h pre migracije za brz povratak).
