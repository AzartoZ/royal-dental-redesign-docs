# 03 — Tehnička Arhitektura: Frontend, FastAPI Backend i Bezbednost

Kompletna tehnička specifikacija izgrađene aplikacije prema [`03-tehnicka-arhitektura.md`](./specs/03-tehnicka-arhitektura.md).

---

## 1. Pregled sistema i struktura fajlova

```mermaid
flowchart LR
    Browser["Pregledač pacijenta<br/>(Desktop / Tablet / Mobile)"]
    subgraph App["FastAPI Aplikacija (Python 3.12 + Uvicorn)"]
        MW1["BodySizeLimitMiddleware<br/>(max 32 KB, uključujući chunked)"]
        MW2["SecurityHeadersMiddleware<br/>(CSP, nosniff, SAMEORIGIN, HSTS)"]
        Static["StaticFiles (/static/*)<br/>Eksplicitni MIME: webp, webm, glb, svg"]
        Pages["HTML & SEO Rute<br/>/, /politika-privatnosti, /robots.txt, /sitemap.xml"]
        API["REST API (/api/*)<br/>Pydantic v2 + Honeypot + Anti-Spoof Rate Limit"]
    end
    DB[("SQLite (WAL mode)<br/>data/royal_dental.db")]
    Mail["Mailer Adapter<br/>Resend / SMTP / Local Outbox JSON"]

    Browser -->|HTTPS / HTTP| MW1 --> MW2
    MW2 --> Pages
    MW2 --> Static
    MW2 --> API
    API -->|Parametrizovani ? upiti| DB
    API -->|Reply-To + HTML Escape| Mail
```

### Struktura izvornog koda sajta
```text
royal-dental-novi-sad/
├── pyproject.toml                   # uv konfiguracija (Python >=3.11,<3.14, FastAPI, Pydantic, Pytest)
├── .env.example                     # Dokumentovane env varijable (bez tajni)
├── .gitignore                       # Štiti .env, .venv, data/*.db, data/outbox/
├── README.md                        # Uputstvo za pokretanje i testiranje
├── app/
│   ├── __init__.py
│   ├── main.py                      # FastAPI factory, MIME registracija, rute, legacy 301 redirecti
│   ├── config.py                    # Env konfiguracija + TRUST_PROXY_HEADERS podrška
│   ├── clinic_data.py               # Verifikovani podaci (9 usluga, 19 cena, 3 recenzije, radno vreme)
│   ├── database.py                  # SQLite WAL šema i CRUD (appointments, contact_messages)
│   ├── schemas.py                   # Pydantic v2 modeli na srpskom + CRLF zaštita
│   ├── security.py                  # Rate limiter, trusted proxy IP, BodySizeLimit, CSP/Security headers
│   └── mailer.py                    # Resend/SMTP/Outbox adapter sa HTML escape i Reply-To pravilom
├── static/
│   ├── index.html                   # Glavna stranica + Dentist JSON-LD Schema.org
│   ├── politika-privatnosti.html    # Politika privatnosti (sa OG tagovima)
│   ├── favicon.svg                  # Vektorski monogram NovaDent Studio
│   ├── robots.txt                   # Pravila indeksiranja
│   ├── sitemap.xml                  # XML mapa sajta
│   ├── css/
│   │   ├── tokens.css               # Boje, tipografija, spacing, reduced-motion
│   │   └── styles.css               # Kompletan responsive i 3D UI stil
│   ├── js/
│   │   ├── main.js                  # Mobile drawer, filter usluga, ARIA tabovi, scroll reveal
│   │   ├── motion-3d.js             # 3D video loop, drag-to-rotate 360°, .card-3d tilt
│   │   └── booking.js               # UX validacija i fetch ka /api/appointments i /api/contact
│   └── media/
│       ├── hero-tooth.webm          # 304 KB VP9 yuva420p transparentni 3D render
│       ├── hero-tooth-poster.webp   # 28.7 KB LCP poster sa alpha kanalom
│       └── hero-tooth.glb           # 127 KB Draco 3D model
├── tests/
│   └── test_api.py                  # 14 automatizovanih pytest testova
└── deploy/
    ├── Dockerfile                   # Produkcijski kontejner
    ├── nginx.conf.example           # Reverse proxy + security headers + static cache
    └── _headers.example             # Cloudflare / edge headers šablon
```

---

## 2. Frontend Arhitektura

1. **100% CSP-čist kod:** U `index.html` i `politika-privatnosti.html` postoji **0 izvršnih inline `<script>` blokova** (jedini `<script>` u HTML-u je deklarativni `application/ld+json` za Schema.org), **0 `onclick=` atributa** i **0 inline `style=""` atributa**.
2. **Bezbedna manipulacija DOM-om:** `booking.js` za ispis svih poruka sa servera koristi isključivo `textContent` — nikad `innerHTML`.
3. **Pristupačni interaktivni paterni (A11y):**
   - **ARIA tabovi cenovnika i formi:** Kompletna `role="tablist"`, `role="tab"`, `role="tabpanel"` implementacija sa punom tastaturnom navigacijom (`ArrowLeft`, `ArrowRight`, `Home`, `End`).
   - **Pametno povezivanje usluga i zakazivanja:** Klik na *„Zakažite pregled za ovu uslugu“* na bilo kojoj od 9 kartica usluga glatko vodi korisnika do forme za zakazivanje, aktivira tab zakazivanja i automatski bira tu uslugu u `<select>` polju.
   - **Mobile drawer meni:** Zaključava fokus, zatvara se na `Escape`, klik van menija ili klik na stavku, i uredno vraća fokus na dugme koje ga je otvorilo.
4. **Lokalni SEO & Schema.org `Dentist`:** Ugrađen validan JSON-LD sa tačnom adresom (`Bulevar Primera 12 (demo), 21000 Novi Sad`), telefonom (`+381600000000`), emailom i radnim vremenom po danima.

---

## 3. Backend REST API Ugovori

### `GET /api/health`
Provera zdravlja aplikacije (za monitoring / Docker healthcheck).
- **Odgovor (`200 OK`):**
  ```json
  { "ok": true, "service": "royal-dental-api", "status": "healthy" }
  ```

### `GET /api/clinic`
Vraća kompletne, verifikovane strukturirane podatke ordinacije (kontakt, radno vreme, 9 usluga, 5 kategorija cenovnika sa 19 stavki i 3 recenzije).

### `POST /api/appointments`
Zakazivanje besplatnog prvog pregleda ili stomatološke intervencije.
- **Zahtev (`application/json`):**
  ```json
  {
    "full_name": "Marko Petrović",
    "phone": "+381 63 123 456",
    "email": "marko@example.com",
    "service": "Izbeljivanje zuba",
    "preferred_day": "Ponedeljak",
    "preferred_time": "14:00",
    "message": "Želim konsultacije za lasersko beljenje zuba.",
    "consent": true,
    "website": ""
  }
  ```
- **Odgovori:**
  - `201 Created`: `{"ok": true, "booking_id": "RD-20261223-29E2C7", "message": "Zahtev za zakazivanje je uspešno primljen..."}`
  - `422 Unprocessable Content`: `{"ok": false, "error": "validation_error", "message": "...", "errors": {"phone": "...", "email": "..."}}` (poruke na srpskom za svako polje)
  - `429 Too Many Requests`: Prekoračen IP rate limit (uz `Retry-After` header).
  - `413 Content Too Large`: Telo zahteva veće od `32 KB`.

### `POST /api/contact`
Brzo pitanje / opšta kontakt poruka (`full_name`, `phone`, `email`, `message`, `consent`, `website`). Vraća `201 Created` sa čitljivim `inquiry_id` (`INQ-YYYYMMDD-XXXXXX`).

### `GET /api/admin/inquiries`
Pregled poslednjih zakazivanja i poruka iz SQLite baze.
- **Autorizacija:** Zahteva HTTP header `X-Admin-Token: <ADMIN_TOKEN>`.
- **Fail-closed dizajn:** Ako `ADMIN_TOKEN` nije podešen u okruženju ili se token ne poklapa (poređenje u konstantnom vremenu preko `secrets.compare_digest`), uvek vraća **`401 Unauthorized`** uz `Cache-Control: no-store`.

### Legacy WordPress `301` preusmerenja
Kako stari linkovi sa Google-a ne bi pucali na `404` pri zameni starog WordPress sajta, `app/main.py` automatski preusmerava stare putanje (`/usluge/`, `/cenovnik/`, `/kontakt/`, `/stomatoloska-ordinacija/`, `/komentari-pacijenata/`) statusom `301 Moved Permanently` na odgovarajuće sekcije novog sajta (`/#usluge`, `/#cenovnik`, `/#zakazivanje`, `/#o-nama`, `/#utisci`).

---

## 4. Višeslojna bezbednosna zaštita (Security Hardening)

1. **SQLite WAL & Parametrizovani upiti:** Svi upiti koriste isključivo `?` placeholdere (`0` string konkatenacije → otpornost na SQL Injection).
2. **CRLF Email Header Injection & HTML XSS odbrana:** `schemas.py` pre `.strip()` odbija bilo koji unos sa `\r`, `\n` ili `\x00` znakovima, dok `mailer.py` prolazi svako polje kroz `html.escape()` i koristi `Reply-To` (nikad ne lažira `From:` domen, čime čuva SPF/DKIM/DMARC reputaciju).
3. **Tihi Honeypot (`website`):** Ako bot popuni skriveno polje `website`, server tiho vraća lažni `201 Created` bez upisa u SQLite bazu i bez slanja mejla — ne otkrivajući botu da je detektovan.
4. **Anti-Spoofing IP Rate Limiter (`TRUST_PROXY_HEADERS`):** Podrazumevano ignoriše lažirane `X-Forwarded-For` headere i čita stvarnu socket IP adresu; iza pouzdanog reverse proxy-ja veruje samo adresama iz `TRUSTED_PROXY_IPS` i čita najdesniji nepouzdani hop.
5. **Streaming / Chunked Body Limit (`BodySizeLimitMiddleware`):** Čist ASGI middleware meri dolazne bajtove u realnom vremenu i prekida zahteve veće od `32 KB` čak i kada napadač izostavi `Content-Length` header (`Transfer-Encoding: chunked`).
6. **Eksplicitni MIME tipovi uz `nosniff`:** Eksplicitno registrovani `image/webp`, `model/gltf-binary`, `video/webm` i `image/svg+xml` kako Windows registar nikad ne bi vratio `application/octet-stream` pod `X-Content-Type-Options: nosniff`.

---

## 5. Lokalno pokretanje, testiranje i produkcijski deploy

### Pokretanje u lokalu (pomoću `uv`)
```powershell
cd royal-dental-novi-sad
uv sync --python 3.12
uv run pytest -v
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Pravilo za bezbedan DNS prelazak u produkciju
> [!WARNING]
> Pri povezivanju domena `novadent-demo.example` na produkcijski server:
> 1. Prvo napraviti kompletan backup/screenshot postojećih DNS zapisa.
> 2. **Nikad ne brisati niti menjati `MX`, `SPF`, `DKIM` i `DMARC` zapise** (kako poslovni mejl `kontakt@novadent-demo.example` ne bi imao nijednu sekundu prekida!).
> 3. Menjati isključivo `A` / `AAAA` / `CNAME` zapise za `@` i `www` tek nakon verifikacije na staging URL-u.
