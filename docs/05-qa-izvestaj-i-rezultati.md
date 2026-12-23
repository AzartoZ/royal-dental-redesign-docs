# 05 — QA Izveštaj, Automatizovani Testovi i Zatvaranje Bagova

Ovaj dokument sumira rad **Agenta 5 (`qa-perf`)** i dokazuje kako nezavisni QA proces u Fazi 2 hvata realne produkcijske probleme pre nego što sajt stigne do klijenta. Kompletan sirovi izveštaj nalazi se u [`06-qa-launch-gate-report.md`](./artifacts/06-qa-launch-gate-report.md).

---

## 1. Dokaz o rešavanju svih mana starog sajta (Faza 1 Audit → Faza 2 Kod)

| # | Problem na starom sajtu (`stomatolog-novi-sad.rs`) | Rešenje u novoj verziji | Status |
| :---: | :--- | :--- | :---: |
| **1** | `<meta name="description">` presečen na *„...Nastavi sa čitanjem »“* | Jedinstven konverzioni meta opis (`153` znaka) + kompletni Open Graph, Twitter i `canonical` tagovi na `/` i `/politika-privatnosti` | **PASS** |
| **2** | Jedini `<h1>` na početnoj strani bio je `<h1>Radno vreme:</h1>` | Tačno jedan semantički `<h1>` u Hero sekciji: *„Stomatološka ordinacija u Novom Sadu — intervencije bez bola“* + 2 jasna CTA dugmeta | **PASS** |
| **3** | Footer `© 2012-2022` i zastarela Flash skripta `swfobject.js` iz 2012. | Čista moderna arhitektura bez ijedne zastarele skripte + dinamička aktuelna godina u footeru (`main.js`) | **PASS** |
| **+4** | Slomljeni WordPress shortcode-ovi (`[/frame]`, `[title_box]`) i lažni tekst (`Kaserte lacneanrit...`) | 100% verifikovan tekst na prirodnom srpskom jeziku; automatskom pretragom potvrđeno `0` pojavljivanja bilo kog zabranjenog šablona | **PASS** |

---

## 2. Automatizovani Backend & Security Testovi (`14 / 14 PASSED`)

Komanda `uv run pytest -v` izvršava **14 integracionih testova** (`8.68s`) nad FastAPI aplikacijom i SQLite bazom:

1. `test_health_and_security_headers` — Proverava `/api/health` i prisustvo svih bezbednosnih HTTP headera (`CSP`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options: SAMEORIGIN`, `Permissions-Policy`).
2. `test_production_hsts_and_disabled_docs` — Potvrđuje da se u produkcijskom režimu (`APP_ENV=production`) uključuje `Strict-Transport-Security` i gase javni `/docs` i `/redoc`.
3. `test_clinic_endpoint_verified_data` — Potvrđuje da `/api/clinic` vraća svih 9 usluga, 5 kategorija cenovnika i 3 verifikovane recenzije.
4. `test_create_appointment_valid_persists_sqlite_and_outbox` — End-to-end upis validnog zakazivanja u SQLite (`RD-...`) i kreiranje bezbednog zapisa u `data/outbox/`.
5. `test_create_appointment_validation_errors` — Proverava `422` odgovore i srpske poruke grešaka za prazna polja, loš telefon/email i `consent: false`.
6. `test_create_appointment_rejects_crlf_header_injection` — Potvrđuje blokadu `\r\n` napada na poljima imena i emaila.
7. `test_create_appointment_honeypot_silent_201_without_db_or_mail` — Dokazuje da popunjeno `website` polje vraća tihi `201` bez upisa u bazu i bez slanja mejla.
8. `test_create_appointment_rate_limiting_cannot_be_bypassed_by_xff` — Dokazuje da napadač **ne može** zaobići IP rate limit (`429`) slanjem lažnih `X-Forwarded-For` adresa.
9. `test_trusted_proxy_headers_use_real_ip_and_rightmost_xff` — Proverava ispravno čitanje klijentske IP adrese kada aplikacija radi iza pouzdanog reverse proxy-ja (`TRUST_PROXY_HEADERS=true`).
10. `test_static_media_mime_types` — Potvrđuje da `.webp`, `.glb`, `.webm` i `.svg` vraćaju strogo ispravne `Content-Type` headere kompatibilne sa `nosniff`.
11. `test_body_size_limit_rejects_oversized_and_chunked_requests` — Potvrđuje `413` blokadu prevelikih payload-a i kod standardnih i kod `chunked` zahteva bez `Content-Length` headera.
12. `test_contact_valid_invalid_and_honeypot` — Pokriva `/api/contact` tok, HTML escape u email outboxu i `Reply-To` zaglavlje.
13. `test_admin_inquiries_auth_and_data` — Proverava `401` za neautorizovan pristup i `200` sa podacima uz ispravan `X-Admin-Token`.
14. `test_admin_inquiries_fails_closed_when_token_unconfigured` — Dokazuje *fail-closed* ponašanje (`401`) kada `ADMIN_TOKEN` nije konfigurisan.

---

## 3. Istorija QA ciklusa: Svih 7 ulovljenih i rešenih nalaza

U prvom QA krugu Agent 5 (`qa-perf`) je izdao **`NO-GO`** zbog 7 nalaza (`1 High`, `3 Medium`, `3 Low`). Nakon paralelnih popravki od strane `backend-devops` i `frontend` agenata, u Re-QA krugu svih **7/7 nalaza je verifikovano kao `resolved`**:

| ID | Severnost | Vlasnik | Opis uočenog problema | Kako je rešeno i verifikovano | Status |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **QA-01** | **`High`** | `backend-devops` | Windows `mimetypes` je servirao `.webp` i `.glb` kao `application/octet-stream`, što uz `nosniff` može blokirati Hero 3D poster. | Dodat `_register_static_mimetypes()` u `app/main.py` + `test_static_media_mime_types` + live HTTP potvrda (`image/webp`, `model/gltf-binary`). | `resolved` |
| **QA-02** | `Medium` | `backend-devops` | `get_client_ip()` je verovao prvom `X-Forwarded-For` headeru, omogućavajući zaobilaženje rate limitera. | Uvedeni `TRUST_PROXY_HEADERS` (default `false`) i `TRUSTED_PROXY_IPS` uz čitanje najdesnijeg nepouzdanog hopa + 2 nova `pytest` testa. | `resolved` |
| **QA-03** | `Medium` | `frontend` | Dugme *„Interaktivni 3D pregled“* bilo je vidljivo i pre nego što `hero-tooth.webm` potvrdi spremnost (`canplay`). | Kontrola je inicijalno skrivena (`hidden`) i prikazuje se tek kada `markVideoReady()` potvrdi `readyState >= 2` i `duration > 0`. | `resolved` |
| **QA-04** | `Medium` | `frontend` | Stranica `/politika-privatnosti` nije imala `og:*` tagove i sadržala je internu razvojnu napomenu u `.legal-callout`. | Dodati kompletni `og:*` tagovi i profesionalna javna pravna formulacija o dostupnosti registarskih podataka ordinacije. | `resolved` |
| **QA-05** | `Low` | `frontend` | Na 9 kartica usluga pisalo je *„Zakaži...“* (`ti`), dok ostatak sajta persira (*„Zakažite“*). | Svih 9 kartica i svi ARIA/skip-link natpisi usklađeni na 100% dosledno persiranje (*„Zakažite pregled za ovu uslugu“*). | `resolved` |
| **QA-06** | `Low` | `backend-devops` | Starlette `422`/`413` deprecation upozorenja u `pytest`, nedostatak chunked body limita i Nginx `add_header` nasleđivanje. | Prebačeno na čiste `422`/`413` kodove, dodat ASGI `BodySizeLimitMiddleware` za chunked streamove i dopunjen `nginx.conf.example`. | `resolved` |
| **QA-07** | `Low` | `frontend` | Dupli `tel:` pill u brzom kontaktu, footer linkovi `36px` (`< 44px`), tačka `.` u `PHONE_REGEX` i dupli `favicon.svg`. | Spojen telefon pill, `.footer-links a` podignut na `44px`, usklađen `PHONE_REGEX` i obrisan suvišni `static/media/favicon.svg`. | `resolved` |

---

## 4. Iskrena transparentnost merenja i Pre-Launch lista

U skladu sa Zlatnim pravilom #1 iz `AGENTS.md` (*nikad ne izmišljaj metrike*), finalna odluka je **`GO_WITH_MINOR_NOTES`** (`PROJECT_STATUS = ready_for_launch`), uz sledeće stavke pre javnog preusmeravanja produkcijskog domena:

- [x] **Lokalni ručni pregled u pregledaču (`http://127.0.0.1:8000`):** Potvrđen od strane korisnika („Test je uspešno prošao“).
- [ ] **Produkcijski email kredencijali (`.env`):** Uneti `RESEND_API_KEY` ili SMTP parametre ordinacije i uraditi 1 realan test slanja na `kontakt@stomatolog-novi-sad.rs`.
- [ ] **Potvrda klijenta (`CLIENT_CONFIRM`):** Potvrditi sa dr Nebojšom Ničićem aktuelnost akcijskih cena, zvanični PIB/matični broj za Politiku privatnosti i opciono ubaciti autentične fotografije enterijera ordinacije.
- [ ] **Lighthouse merenje na staging domenu:** Izmeriti realne produkcijske `LCP`, `CLS` i `INP` vrednosti nad HTTPS staging URL-om pre prebacivanja DNS `A`/`CNAME` zapisa (uz obavezno očuvanje postojećih `MX` mejl zapisa).
