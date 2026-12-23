# 01 — End-to-End Proces: Od Prvog Audita do Novog Sajta

Ovaj dokument opisuje kompletan, stvarni tok izrade projekta **`royal-dental-novi-sad`** (**Stomatološka ordinacija Royal Dental — Dr Nebojša Ničić**, Novi Sad) — od prvog pronalaska sajta do finalne `GO_WITH_MINOR_NOTES` odluke QA agenta.

---

## Korak 1: Pronalaženje leada i pasivni tehnički audit (Faza 1 — `lead-scout`)

Proces je započeo u **Fazi 1** kroz agenta **`lead-scout` (Agent 8)**, čiji je zadatak da na lokalnom tržištu (`Novi Sad`, niša `stomatolog`) pronađe aktivne ordinacije kojima zastareo sajt direktno umanjuje konverziju novih pacijenata sa Google pretrage.

Strogo poštujući etička pravila iz `AGENTS.md` (**isključivo pasivno čitanje javnog HTML-a, nula skeniranja ranjivosti ili agresivnih upita**), `lead-scout` je analizirao `https://www.stomatolog-novi-sad.rs/` i dokumentovao **3 konkretne, merljive i poslovno razumljive mane** u [`01-lead-scout-audit.md`](./artifacts/01-lead-scout-audit.md):

1. **Presečen Google `<meta name="description">`:** U HTML-u početne strane stajao je automatski isečak WordPress posta:  
   *„Stomatološka ordinacija Royal Dental se svakog meseca trudi da izađe Nastavi sa čitanjem »“*.
2. **Pogrešan `<h1>` naslov početne strane:** Jedini `<h1>` tag na naslovnoj strani bio je `<h1>Radno vreme:</h1>`, umesto jasne poruke šta ordinacija nudi i u kom je gradu.
3. **Vidljivi tragovi zastarelosti (2012–2022):** Footer je prikazivao `© 2012-2022`, dok je sajt u pozadini učitavao zastarelu Flash skriptu `swfobject.js?ver=2.2-20120417` iz 2012. godine.

Istovremeno je `lead-scout` zabeležio i **šta je na starom sajtu dobro** (postojeći HTTPS, klikabilan telefon, WhatsApp/Viber i Google Maps), čime je postavio iskren, ljudski temelj za komunikaciju (ocena prilike: **`80/100`, `High`**).

---

## Korak 2: Priprema personalizovanog prodajnog mejla (Faza 1 — `outreach`)

Drugi agent Faze 1, **`outreach` (Agent 9)**, preuzeo je strukturirani zapis iz `data/leads.csv` i audit fajl, pa sastavio personalizovani B2B draft na prirodnom poslovnom srpskom jeziku (ekavica, persiranje: *„Poštovani dr Ničiću,“*) po **Varijanti C (hibrid: mini-audit + konkretna ponuda)**, zajedno sa 2 nenametljiva follow-up mejla (+3 i +7 radnih dana) u [`02-outreach-email.md`](./artifacts/02-outreach-email.md).

> [!IMPORTANT]
> **Pravilo ljudske kontrole:** `outreach` agent nikad ne šalje mejlove automatski. On prebacuje status u `draft_ready` i predaje tekst čoveku na pregled — ili, kao u ovom slučaju, predaje projekat **Fazi 2** da izgradi kompletan funkcionalni redizajn sajta kao živu demonstraciju vrednosti.

---

## Korak 3: Dubinsko prikupljanje verifikovanih podataka sa javnog sajta

Pre paljenja agenata za izradu, izvršeno je pasivno čitanje javnih stranica ordinacije (`/`, `/kontakt/`, `/usluge/`, `/stomatoloska-ordinacija/`, `/cenovnik/`, `/komentari-pacijenata/`) kako nijedan podatak na novom sajtu ne bi bio izmišljen:

- **Identitet i lokacija:** Stomatološka ordinacija Royal Dental — Dr Nebojša Ničić, Teodora Pavlovića 9, 21102 Novi Sad, `+381 63 395 432` (`063/39-54-32`), `kontakt@stomatolog-novi-sad.rs`.
- **Glavni konverzioni magnet:** **Prvi pregled je besplatan** (uključuje konsultacije, analizu RTG snimaka i izradu plana terapije).
- **3 načela rada + laboratorija:** Bezbolne intervencije, tretiranje pacijenata kao bliskih prijatelja, moderne tehnologije i vrhunski materijali, uz usku saradnju sa zubotehničkom laboratorijom **Ceradent**.
- **Svih 9 oblasti rada** i **kompletan javni cenovnik** (5 kategorija, 19 stavki u EUR sa obaveznom napomenom o plaćanju u dinarskoj protivvrednosti).
- **3 stvarne recenzije pacijenata:** Anita (Osijek), Jovan (Novi Sad) i Aleksandar (Minhen).
- **Dodatni skriveni defekti starog sajta otkriveni čitanjem:**
  - Slomljeni WordPress shortcode-ovi vidljivi posetiocima u tekstu naslovne strane (`[/frame] [title_box title="Hijaluron"...]`).
  - Zaboravljeni lažni pseudo-latinski placeholder tekst na stranici *O nama* (`Kaserte lacneanrit maeluna onec accumsan ere miase... [/custom_list]`).
  - Nepostojeća ruta `/o-nama/` (`404 Not Found`) i zastarela anti-spam pitalica na kontakt formi (*„Voda je suva ili mokra?“*).

---

## Korak 4: Projektni Brief i Arhitektura (Faza 2 — Agent 1: `pm-architect`)

Prvi agent Faze 2, **`pm-architect`**, spojio je nalaze iz Faze 1, verifikovane podatke ordinacije i realno stanje lokalne mašine u dva temeljna dokumenta: [`03-pm-brief.md`](./artifacts/03-pm-brief.md) i [`05-architecture-plan.md`](./artifacts/05-architecture-plan.md).

### Pragmatična arhitekturna odluka
Proverom okruženja utvrđeno je da na radnoj mašini **nema Node.js/npm alata**, ali su instalirani:
- **`uv` (`0.14.0`)** za brzi Python menadžment,
- **Blender `5.3.1`** (`D:\SteamLibrary\steamapps\common\Blender\blender.exe`),
- **ffmpeg `9.1`** (`D:\Apps\ffmpeg\ffmpeg-9.1-full_build\bin\ffmpeg.exe`).

Umesto uvođenja nepotrebne kompleksnosti, `pm-architect` je izabrao čist, brz i produkcijski otporan stack:
- **Backend:** Python 3.12 + **FastAPI** + **Uvicorn** + **SQLite (WAL)** + Pydantic v2.
- **Frontend:** Modularni semantički **HTML5 + CSS3 Design Tokens + Vanilla ES Modules** (bez eksternih JS biblioteka i bez inline skripti).
- **3D UI:** Realni 3D model renderovan u **Blenderu 5.3.1** u transparentni `WebM VP9` + `WebP` poster + Draco `.glb`.
- **Paralelizacija bez konflikata:** Strogo je podeljeno vlasništvo nad fajlovima (`frontend` poseduje isključivo `static/`, dok `backend-devops` poseduje root, `app/`, `tests/` i `deploy/`).

---

## Korak 5: Dizajn Sistem, SR Tipografija i Blender 3D Model (Faza 2 — Agent 2: `ui-ux-motion`)

**`ui-ux-motion` (Agent 2)** je kreirao [`04-ui-ux-motion-design-spec.md`](./artifacts/04-ui-ux-motion-design-spec.md) i odmah izvršio 3D produkcijski pipeline:

1. **Estetski pravac:** Evropski boutique dentalni atelje — topla alabaster pozadina (`#F7F5F0`), duboki tamni petrol tekst (`#0C2329`, kontrast **`14.96:1`**) i diskretni šampanj-zlatni akcenti (`#C5A059` za dekoraciju/3D prstenove, a tamna bronza `#7D5E20` sa kontrastom **`5.52:1`** za tekst na svetloj podlozi).
2. **Tipografija za srpski jezik:** Odabran je i verifikovan par **`Fraunces`** (editorial serif za naslove) + **`Plus Jakarta Sans`** (čist UI i `tabular-nums` za cenovnik) sa punim `latin-ext` opsegom (`č ć ž š đ Č Ć Ž Š Đ`).
3. **Proceduralno 3D modelovanje u Blenderu 5.3.1:**
   - Napisana je Python skripta `build_royal_tooth.py` na `D:\BlenderWebProjects\royal-dental-novi-sad\` (poštujući lokalno pravilo da veliki render fajlovi nikad ne opterećuju `C:` disk).
   - Kroz **3 iteracije vizuelne provere** test frejmova oblikovana je anatomska porcelanska krunica sa 4 glatke kvržice i 2 korena, okružena sa 2 koso nagnuta brušena šampanj-zlatna prstena u studijskom osvetljenju na 100% providnoj pozadini.
   - Izrenderovano je `90` RGBA frejmova (`768×768`, `30fps`, 360° petlja) i enkodovano pomoću `ffmpeg`-a u `hero-tooth.webm` (**`304.19 KB`**, `yuva420p` alpha), `hero-tooth-poster.webp` (**`28.75 KB`**) i `hero-tooth.glb` (**`127.07 KB`**).

---

## Korak 6: Paralelna izrada Frontenda i Backenda (Agenti 3 i 4)

Zahvaljujući jasnim ugovorima u `architecture.md` i `design-spec.md`, **Agent 3 (`frontend`)** i **Agent 4 (`backend-devops`)** su radili **istovremeno**:

- **Agent 3 (`frontend`)** je izgradio `static/index.html`, `static/politika-privatnosti.html`, `tokens.css`, `styles.css`, `main.js`, `motion-3d.js`, `booking.js`, `robots.txt`, `sitemap.xml` i `favicon.svg` — uključujući interaktivni 360° drag-to-rotate 3D pregled, `.card-3d` kartice, ARIA tabove cenovnika, filter usluga, `Dentist` JSON-LD šemu i strogu CSP usklađenost (nula inline JS-a i nula inline `style` atributa).
- **Agent 4 (`backend-devops`)** je izgradio kompletan FastAPI server (`app/main.py`, `config.py`, `clinic_data.py`, `database.py`, `schemas.py`, `security.py`, `mailer.py`), `deploy/` konfiguracije (Docker, Nginx, Cloudflare `_headers`) i `pytest` testove (`11/11` prošlo iz prve).

---

## Korak 7: Prvi QA krug (`NO-GO`) → Paralelna popravka → Re-QA (`GO_WITH_MINOR_NOTES`)

Nakon podizanja lokalnog servera na `http://127.0.0.1:8000` i live HTTP/API testiranja, pokrenut je **Agent 5 (`qa-perf`)** kao strogi nezavisni kontrolor kvaliteta:

1. **Prvi QA krug (`NO-GO`):**
   - Agent 5 je odbio da pusti sajt u produkciju zbog **1 `High` blokera** (`QA-01`: na Windowsu Python `StaticFiles` podrazumevano servira `.webp` i `.glb` kao `application/octet-stream`, što u kombinaciji sa `X-Content-Type-Options: nosniff` može blokirati prikaz Hero 3D postera u strogim pregledačima!), uz još **3 `Medium`** i **3 `Low`** nalaza (npr. potencijalno zaobilaženje rate limitera lažiranjem `X-Forwarded-For`, vidljivo 3D dugme pre `canplay` događaja, i mešanje „Zakaži“ / „Zakažite“ na karticama usluga).
2. **Ciljana popravka:**
   - Nalazi su vraćeni direktno odgovornim agentima (`backend-devops` za `QA-01`, `QA-02`, `QA-06`; `frontend` za `QA-03`, `QA-04`, `QA-05`, `QA-07`).
   - Dodata su još 3 automatizovana bezbednosna i MIME testa (ukupno **`14/14` `pytest` testova prolazi za `8.68s`**).
3. **Re-QA i Launch Gate (`GO_WITH_MINOR_NOTES`):**
   - Ponovljeni live HTTP test potvrdio je `Content-Type: image/webp` i `model/gltf-binary` uz `nosniff`.
   - Agent 5 je verifikovao svih 7 popravki u kodu, označio ih kao `resolved` (`0 Critical, 0 High, 0 Medium, 0 Low`), ažurirao [`06-qa-launch-gate-report.md`](./artifacts/06-qa-launch-gate-report.md) i prebacio projekat u status **`ready_for_launch`**.
