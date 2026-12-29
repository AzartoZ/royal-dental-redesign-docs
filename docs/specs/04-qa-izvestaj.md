# QA & Performance Report: Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)

- **Slug:** `royal-dental-novi-sad`
- **Datum inicijalne provere / Re-QA:** `2026-12-23` *(Ponovljena QA revizija nakon serverskih i klijentskih popravki)*
- **Testirani URL / build:** `http://127.0.0.1:8000` (restartovan lokalni FastAPI + Uvicorn server nad `C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad`) + `uv run pytest -v` + direktna revizija svih izmenjenih fajlova
- **Referentni dokumenti:** `brief.md`, `design-spec.md`, `architecture.md`
- **Finalna odluka (Launch Gate):** **`GO_WITH_MINOR_NOTES`** *(unapređeno sa `NO-GO` nakon Re-QA verifikacije svih nalaza `QA-01`–`QA-07`)*

> Pravilo za `GO` / `GO_WITH_MINOR_NOTES`: **0 otvorenih `Critical` i 0 otvorenih `High` nalaza.**  
> Trenutno stanje nakon Re-QA: **`0 Critical`**, **`0 High`**, **`0 Medium`**, **`0 Low` otvorenih tehničkih bagova** (svih 7 nalaza `QA-01`–`QA-07` verifikovano kao `resolved`). Zadržane su iskrene `NOT_MEASURED` / `CLIENT_PENDING` napomene za ručni pregled u pregledaču i produkcijsku konfiguraciju klijenta.

---

## 1. Sažetak po kategorijama (Re-QA)

| Kategorija | Status (`PASS` / `WARN` / `FAIL`) | Kratka napomena |
| :--- | :---: | :--- |
| Funkcionalnost (linkovi, forme, CTA, `tel:`/`mailto:`) | `PASS` | `15/15` ruta `200 OK`, legacy `301` redirecti, `tel:+381600000000`, `mailto:kontakt@novadent-demo.example`, WhatsApp/Viber/Maps, live `POST /api/appointments` (`201` / `422`), `GET /api/admin/inquiries` (`401`); **`14/14` `pytest` testova prošlo** (uključujući anti-XFF bypass, chunked `413` i MIME testove). Realno slanje mejla preko SMTP/Resend ostaje `NOT_VERIFIED` dok klijent ne dostavi kredencijale (aktivan bezbedni `local_outbox`). |
| Responsive (`390px`, `768px`, `1440px`, bez horizontalnog scrolla) | `WARN` *(NOT_MEASURED uživo)* | CSS revizija potvrđuje mobile-first grid, `overflow-x: clip`, sve tap targete `>= 44px` (uključujući `.footer-links a: 44px`), mobilni drawer i sticky CTA traku. Live Chrome DevTools vizuelna provera nije mogla biti pokrenuta (`DevToolsActivePort` ENOENT) — preporuka brzog ručnog pregleda na `http://127.0.0.1:8000`. |
| Motion & `prefers-reduced-motion` | `PASS` | **`QA-01` rešen:** `/static/media/hero-tooth-poster.webp` se uživo servira kao `image/webp` uz `X-Content-Type-Options: nosniff`, pa LCP poster i `prefers-reduced-motion` fallback rade bezbedno. **`QA-03` rešen:** `#hero-3d-controls` i `#toggle-3d-interactive` ostaju skriveni (`hidden` + CSS `display: none`) dok `hero-3d-video` ne potvrdi `readyState >= 2` i `duration > 0`. |
| Performance & Core Web Vitals | `WARN` *(NOT_MEASURED uživo)* | Težina početne strane na disku je odlična (`~478.5 KB` ukupno sa `304.19 KB` WebM videom; `hero-tooth-poster.webp` `28.75 KB`, `fetchpriority="high"`, `width="768" height="768"`, nula `opacity: 0` LCP blokade). **`LCP`/`CLS`/`INP` nisu mereni uživo u Lighthouse-u** (`NOT_MEASURED` zbog nedostupnog Chrome remote debugging-a). |
| Accessibility (A11y, kontrast, fokus, `alt`, labeli) | `PASS` | Tačno 1 `<h1>` po stranici, uredna hijerarhija `h1 → h2 → h3`, `<html lang="sr">`, skip-link, ARIA tablist + tastaturna navigacija, focus trap + `Escape` u draweru, `<label for>`, `aria-describedby`, `aria-invalid`, WCAG `>= 4.5:1` tokeni, svi linkovi u footeru podignuti na `min-height: 44px`. |
| Tehnički SEO & LocalBusiness Schema | `PASS` *(sa opcionom napomenom)* | `<title>` (`60` zn.), `<meta name="description">` (`153` zn.), `canonical`, `robots.txt`, `sitemap.xml`, `301` redirecti starih WP putanja, validan `Schema.org` `Dentist` JSON-LD i pun set `og:*` tagova na `/` i `/politika-privatnosti`. Opciono za produkciju: kreirati namensku `1200×630` `og-image.webp` social karticu umesto kvadratnog `hero-tooth-poster.webp`. |
| Sadržaj, jezik (`SR`), dijakritika i placeholdere | `PASS` | Nula `Lorem ipsum`, `swfobject`, WP shortcode-ova, `MISSING_FROM_CLIENT` ili internih pred-produkcijskih napomena; dosledna ekavica i persiranje (`Zakažite`, `Preskočite`, `Otvorite`, `Zatvorite`, `Filtrirajte`); `latin-ext` fontovi; svih 9 usluga, 19 cena i 3 recenzije verifikovani. |
| Rešene 3 mane iz inicijalne tehničke revizije | `PASS` | Sve 3 originalne mane starog sajta (i 4. dodatna stavka iz `brief.md`) dokazivo rešene (vidi §4). |

---

## 2. Provereni nalazi (Issues — Re-QA status)

| ID | Severnost | Oblast | Gde se vidi | Opis problema i dokaz popravke | Status |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **QA-01** | **`High`** | `backend-sloj` | `app/main.py` (`L33–41`, `L167`), `tests/test_api.py` (`L311–349`), live `http://127.0.0.1:8000` | **Rešeno:** Dodata funkcija `_register_static_mimetypes()` koja eksplicitno registruje `image/webp` (`.webp`), `model/gltf-binary` (`.glb`), `video/webm` (`.webm`) i `image/svg+xml` (`.svg`) pre montiranja `StaticFiles`. Uživo potvrđeno na restartovanom serveru: `/static/media/hero-tooth-poster.webp` → `200` `image/webp`, `/static/media/hero-tooth.glb` → `200` `model/gltf-binary`, `/static/media/hero-tooth.webm` → `200` `video/webm`, `/static/favicon.svg` → `200` `image/svg+xml` (svi uz `X-Content-Type-Options: nosniff`), plus `test_static_media_mime_types` prošao. | `resolved` |
| **QA-02** | **`Medium`** | `backend-sloj` | `app/security.py` (`L59–98`, `L261–265`), `app/config.py` (`L87–88`, `L146–150`), `.env.example` (`L33–36`), `tests/test_api.py` (`L247–308`) | **Rešeno:** `TRUST_PROXY_HEADERS` je podrazumevano `false` (ignoriše lažirani `X-Forwarded-For` i `X-Forwarded-Proto`), a kada je uključen iza Nginxa/Cloudflare-a proverava `TRUSTED_PROXY_IPS` i koristi `CF-Connecting-IP` → `X-Real-IP` → najdesniji nepouzdani hop iz `X-Forwarded-For`. Potvrđeno novim testovima `test_create_appointment_rate_limiting_cannot_be_bypassed_by_xff` i `test_trusted_proxy_headers_use_real_ip_and_rightmost_xff` (`PASS`). | `resolved` |
| **QA-03** | **`Medium`** | `frontend-sloj` | `static/index.html` (`L262–269`), `static/css/styles.css` (`L910–913`), `static/js/motion-3d.js` (`L36–63`, `L99–100`) | **Rešeno:** `#hero-3d-controls` i `#toggle-3d-interactive` imaju inicijalni `hidden` atribut i eksplicitno CSS pravilo `display: none`. `motion-3d.js` ih prikazuje tek kada `markVideoReady()` potvrdi `video.readyState >= 2 && videoDuration > 0`, a `setInteractiveMode(true)` odbija ulazak dok `isVideoReady` nije `true`. | `resolved` |
| **QA-04** | **`Medium`** | `frontend-sloj` / `klijent` | `static/politika-privatnosti.html` (`L10–16`, `L182–184`) | **Rešeno (tehnički):** Interna pred-produkcijska napomena u `.legal-callout` zamenjena je čistim, javno spremnim pravnim tekstom (dostupnost registarskih podataka u ordinaciji i na zahtev putem `kontakt@novadent-demo.example`), a u `<head>` su dodati svi `og:*` meta tagovi. *(Opciona klijentska napomena: izrada namenske `1200×630` `og-image.webp` social kartice pre javnog deljenja linka, ako klijent želi širu karticu umesto `hero-tooth-poster.webp`.)* | `resolved` |
| **QA-05** | **`Low`** | `frontend-sloj` | `static/index.html` (`L73`, `L112`, `L135`, `L436`, `L466–645`), `static/politika-privatnosti.html` (`L27`, `L63`, `L85`) | **Rešeno:** Svih 9 CTA dugmadi na karticama usluga ujednačeno na `Zakažite pregled za ovu uslugu`, a ujednačeni su i skip-link i aria-labeli (`Preskočite na sadržaj`, `Otvorite navigacioni meni`, `Zatvorite meni`, `Filtrirajte usluge po oblasti`). | `resolved` |
| **QA-06** | **`Low`** | `backend-sloj` | `app/main.py` (`L116–119`, `L141`), `app/security.py` (`L143–236`), `deploy/nginx.conf.example` (`L56–70`), `tests/test_api.py` (`L352–382`) | **Rešeno:** Uklonjene zastarele Starlette `422`/`413` konstante (0 aplikacionih deprecation upozorenja); uveden čisti ASGI `BodySizeLimitMiddleware` koji blokira i `Content-Length` i chunked/streamed zahteve preko limita (`test_body_size_limit_rejects_oversized_and_chunked_requests` `PASS`); `deploy/nginx.conf.example` ponavlja svih 6 security headera unutar `location /static/media/`. | `resolved` |
| **QA-07** | **`Low`** | `frontend-sloj` | `static/index.html` (`L1323–1328`), `static/css/styles.css` (`L2175`), `static/js/booking.js` (`L7`), `static/media/` | **Rešeno:** Duplirani `tel:` pill spojen u jedan (`060/000-0000 • +381 60 000 0000`), `.footer-links a` podignut na `min-height: 44px`, `PHONE_REGEX` u `booking.js` usklađen sa backendom (dozvoljava `.`), a suvišni duplikat `static/media/favicon.svg` obrisan sa diska (ostaje samo `static/favicon.svg`). | `resolved` |

---

## 3. Core Web Vitals, Live Server & Test Metrike (Re-QA)

- **Automatski testovi (`uv run pytest -v`):** **`PASS` (`14 passed, 1 warning in 8.68s`)**
  - Sve 3 aplikacione `422`/`413` Starlette deprecation opomene uklonjene; jedino preostalo upozorenje je interno FastAPI `TestClient` upozorenje za `httpx2`.
  - Novi prošli testovi:
    - `test_create_appointment_rate_limiting_cannot_be_bypassed_by_xff` (`PASS`)
    - `test_trusted_proxy_headers_use_real_ip_and_rightmost_xff` (`PASS`)
    - `test_static_media_mime_types` (`PASS`)
    - `test_body_size_limit_rejects_oversized_and_chunked_requests` (`PASS`)
- **Live HTTP MIME & route provera na `http://127.0.0.1:8000`:** **`PASS` (`0` broken links / `404`)**
  - `[200] /static/media/hero-tooth-poster.webp` | `Content-Type: image/webp` | `X-Content-Type-Options: nosniff`
  - `[200] /static/media/hero-tooth.glb` | `Content-Type: model/gltf-binary` | `X-Content-Type-Options: nosniff`
  - `[200] /static/media/hero-tooth.webm` | `Content-Type: video/webm` | `X-Content-Type-Options: nosniff`
  - `[200] /static/favicon.svg` | `Content-Type: image/svg+xml` | `X-Content-Type-Options: nosniff`
  - Sve HTML/SEO/CSS/JS/API rute (`/`, `/politika-privatnosti`, `/robots.txt`, `/sitemap.xml`, `/static/css/*`, `/static/js/*`, `/api/health`, `/api/clinic`) vratile `200 OK`; duplikat `static/media/favicon.svg` uklonjen.
- **Live API end-to-end na `http://127.0.0.1:8000`:**
  - `POST /api/appointments` validan → `201 Created` (`booking_id: RD-20261223-29E2C7`, upisan u SQLite i `data/outbox/`)
  - `POST /api/appointments` nevalidan → `422` sa srpskim per-field greškama
  - `GET /api/admin/inquiries` bez tokena → `401 Unauthorized`
  - Slanje pravog emaila (SMTP/Resend) → **`NOT_VERIFIED / WARN`** (aktivan bezbedni lokalni `EMAIL_PROVIDER=local` dok klijent ne dostavi produkcijske kredencijale)
- **Live Chrome DevTools vizuelna / Lighthouse provera:** **`NOT_MEASURED / WARN`** — Chrome remote debugging nije bio uključen na mašini (`DevToolsActivePort` ENOENT). Server je podignut na `http://127.0.0.1:8000` za brzu ručnu vizuelnu proveru korisnika.
  - **Console errors u pregledaču:** `NOT_MEASURED`
  - **LCP (cilj `< 2.5s`):** `NOT_MEASURED`
  - **CLS (cilj `< 0.1`):** `NOT_MEASURED`
  - **INP (cilj `< 200ms`):** `NOT_MEASURED`
- **Izmerena težina resursa početne strane (`/`, nekompresovano na disku nakon Re-QA):**
  - `index.html`: `70,853 B` (`69.19 KB`)
  - CSS (`tokens.css` + `styles.css`): `49,440 B` (`48.28 KB`)
  - JS (`main.js` + `motion-3d.js` + `booking.js`): `28,263 B` (`27.60 KB`)
  - `favicon.svg`: `527 B` (`0.51 KB`)
  - `hero-tooth-poster.webp`: `29,444 B` (`28.75 KB`) *(cilj `< 300 KB` — `PASS`)*
  - `hero-tooth.webm`: `311,488 B` (`304.19 KB`) *(cilj `< 5 MB` — `PASS`)*
  - **Ukupan lokalni payload `/` (sa WebM videom, bez Google Fonts i lazy Google Maps iframe-a):** **`490,015 B` (`~478.5 KB`)**; kritični inicijalni payload bez videa: **`178,527 B` (`~174.3 KB`)**.
  - *(Arhivski/progresivni 3D model `hero-tooth.glb` = `130,120 B` / `127.07 KB`, ne učitava se pri inicijalnom renderu.)*
- **Bezbednost tajni i higijena repozitorijuma:** `.env` ne postoji u projektu, nema hardkodovanih tajni ni `Lorem ipsum` / `MISSING_FROM_CLIENT` ostataka u kodu.

---

## 4. Verifikacija 3 mane iz inicijalne tehničke revizije (+ dodatna stavka iz brief-a)

1. **[Lokalni SEO / Meta opis] — Presečen `<meta name="description">` (`...Nastavi sa čitanjem »`)** → **Status:** **`PASS`**  
   - **Dokaz:** `static/index.html` (`L7`) sadrži potpun, jasan srpski meta opis od `153` znaka (`Stomatološka ordinacija NovaDent Studio Novi Sad — dr Milan Kovačević (demo). Bezbolne intervencije, jasan cenovnik i besplatan prvi pregled. Zakažite: 060/000-0000.`), uz `<title>` (`60` zn.), `canonical`, Open Graph / Twitter tagove i validan `Schema.org` `Dentist` JSON-LD (`L36–70`).
2. **[Prvi utisak / Struktura] — Glavni `<h1>` na starom sajtu bio je „Radno vreme:“** → **Status:** **`PASS`**  
   - **Dokaz:** `static/index.html` ima tačno jedan `<h1>` (`L178–180`) iznad pregiba (`Stomatološka ordinacija u Novom Sadu — intervencije bez bola`), odmah uz ponudu besplatnog prvog pregleda i dva primarna CTA dugmeta (`Zakažite besplatan pregled` i `Pozovite 060/000-0000`).
3. **[Zastarelost / Tehničko održavanje] — Footer `© 2012-2022` i zastarela `swfobject.js?ver=2.2-20120417` / CF7 skripta** → **Status:** **`PASS`**  
   - **Dokaz:** `0` pojava `swfobject.js`, CF7 ili `2012-2022`; frontend koristi 3 lagana lokalna Vanilla ES modula, a footer prikazuje dinamičku godinu (`© <span data-current-year>2026</span>`).
4. **[Dodatno iz `brief.md` §1.4 — Integritet sadržaja] — Slomljeni WordPress shortcode-ovi i Lorem Ipsum sa `/stomatoloska-ordinacija/`** → **Status:** **`PASS`**  
   - **Dokaz:** `0` pojava `Lorem`, `Ipsum` i WP shortcode-ova; kompletan sadržaj (9 usluga, 19 stavki cenovnika u 5 grupa, 3 recenzije, radno vreme, kontakt podaci) 100% usklađen sa verifikovanim podacima iz `brief.md`.

---

## 5. Preostale stavke pre javnog produkcijskog puštanja (`CLIENT_PENDING` / ručna provera)

- [ ] **Brza ručna vizuelna provera na `http://127.0.0.1:8000`** (`390×844`, `768×1024`, `1440×900` + Lighthouse u pregledaču, pošto Chrome remote debugging nije bio povezan).
- [ ] **Potvrda aktuelnosti cena (`CLIENT_CONFIRM`):** Potvrditi svih 19 cena i akcija (posebno beljenje zuba `125 €` umesto `240 €` i krunice).
- [ ] **Opcioni pravni / social dodaci (`CLIENT_CONFIRM`):** Opciono dopisati PIB/MB na `/politika-privatnosti` ako klijent želi direktnu objavu; opciono kreirati namensku `1200×630` `og-image.webp` social karticu za lepši preview na Viberu/WhatsApp-u/Facebook-u.
- [ ] **Komunikacioni kanali i vizuali (`CLIENT_CONFIRM` / `MISSING_FROM_CLIENT`):** Potvrditi WhatsApp/Viber na `+381 60 000 0000`, eventualne Instagram/Facebook profile i (opciono) originalni logo / fotografije ordinacije.
- [ ] **Produkcijski env i DNS (`MISSING_FROM_CLIENT`):** Uneti SMTP/Resend kredencijale (`EMAIL_PROVIDER`, `MAIL_FROM`, `RESEND_API_KEY` / SMTP + SPF/DKIM), jak `ADMIN_TOKEN`, `TRUST_PROXY_HEADERS=true` + `TRUSTED_PROXY_IPS=127.0.0.1,::1` iza Nginxa, i sačuvati postojeće `MX` zapise za `kontakt@novadent-demo.example`.

---

## 6. Sledeći korak

Sajt je prošao QA Launch Gate sa odlukom **`GO_WITH_MINOR_NOTES`** (`PROJECT_STATUS = ready_for_launch` u `brief.md`):
1. Otvoriti `http://127.0.0.1:8000` u pregledaču radi kratkog ručnog vizuelnog pregleda (`390px`/`768px`/`1440px`) i opcionalnog Lighthouse testa.
2. Sprovesti opcionu dodatnu bezbednosnu proveru na staging instanci ili proslediti klijentu pregled za potvrdu stavki iz §5 pre konačnog odobrenja za produkcijski deploy.
