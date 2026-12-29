# 01 — Inženjerski Proces: Od Tehničke Revizije do Novog Sajta

Ovaj dokument opisuje kompletan inženjerski i dizajnerski tok izrade projekta **`royal-dental-novi-sad`** (**Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)**, Novi Sad) — od pasivne tehničke revizije postojećeg sajta do finalne `GO_WITH_MINOR_NOTES` odluke pre lansiranja.

---

## Korak 1: Pasivna tehnička i UX revizija postojećeg sajta

Analizom javno dostupnog HTML-a sajta `https://novadent-demo.example/` (isključivo pasivnim pregledom javnih stranica) identifikovane su **3 ključne, merljive mane** koje su direktno umanjivale konverziju novih pacijenata sa Google pretrage:

1. **Presečen Google `<meta name="description">`:** U HTML-u početne strane stajao je automatski isečak WordPress posta:  
   *„Stomatološka ordinacija NovaDent Studio se svakog meseca trudi da izađe Nastavi sa čitanjem »“*.
2. **Pogrešan `<h1>` naslov početne strane:** Jedini `<h1>` tag na naslovnoj strani bio je `<h1>Radno vreme:</h1>`, umesto jasne poruke šta ordinacija nudi i u kom je gradu.
3. **Vidljivi tragovi zastarelosti (2012–2022):** Footer je prikazivao `© 2012-2022`, dok je sajt u pozadini učitavao zastarelu Flash skriptu `swfobject.js?ver=2.2-20120417` iz 2012. godine.

Istovremeno je evidentirano šta je na postojećem sajtu dobro (aktivan HTTPS, klikabilan telefon, WhatsApp/Viber kontakt i Google Maps lokacija), kako bi sve dobre prakse bile zadržane i unapređene u novoj verziji.

---

## Korak 2: Verifikacija javno dostupnih podataka ordinacije

Pre početka projektovanja izvršeno je detaljno čitanje javnih stranica ordinacije (`/`, `/kontakt/`, `/usluge/`, `/stomatoloska-ordinacija/`, `/cenovnik/`, `/komentari-pacijenata/`) kako nijedan podatak na novom sajtu ne bi bio izmišljen:

- **Identitet i lokacija:** Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo), Bulevar Primera 12 (demo), 21000 Novi Sad, `+381 60 000 0000` (`060/000-0000`), `kontakt@novadent-demo.example`.
- **Glavna vrednosna ponuda:** **Prvi pregled je besplatan** (uključuje konsultacije, analizu RTG snimaka i izradu plana terapije).
- **3 načela rada + laboratorija:** Bezbolne intervencije, tretiranje pacijenata kao bliskih prijatelja, moderne tehnologije i vrhunski materijali, uz usku saradnju sa zubotehničkom laboratorijom **DemoLab Partner**.
- **Svih 9 oblasti rada** i **kompletan javni cenovnik** (5 kategorija, 19 stavki u EUR sa obaveznom napomenom o plaćanju u dinarskoj protivvrednosti).
- **3 autentične recenzije pacijenata:** Anita (Osijek), Jovan (Novi Sad) i Aleksandar (Minhen).
- **Dodatni skriveni defekti starog sajta otkriveni pregledom:**
  - Slomljeni WordPress shortcode-ovi vidljivi posetiocima u tekstu naslovne strane (`[/frame] [title_box title="Hijaluron"...]`).
  - Zaboravljeni lažni pseudo-latinski placeholder tekst na stranici *O nama* (`Kaserte lacneanrit maeluna onec accumsan ere miase... [/custom_list]`).
  - Nepostojeća ruta `/o-nama/` (`404 Not Found`) i zastarela anti-spam pitalica na kontakt formi (*„Voda je suva ili mokra?“*).

---

## Korak 3: Projektni Brief i Tehnička Arhitektura

Svi verifikovani podaci, obim rada i tehničke odluke formalizovani su u dokumentima [`01-projektni-brief.md`](./specs/01-projektni-brief.md) i [`03-tehnicka-arhitektura.md`](./specs/03-tehnicka-arhitektura.md).

### Pragmatična arhitekturna odluka
Za maksimalnu brzinu odziva, nultu zavisnost od teških frontend bundlera i visoku serversku bezbednost izabran je moderan, čist stack:
- **Backend:** Python 3.12 (`uv`) + **FastAPI** + **Uvicorn** + **SQLite (WAL)** + Pydantic v2.
- **Frontend:** Modularni semantički **HTML5 + CSS3 Design Tokens + Vanilla ES Modules** (bez eksternih JS biblioteka i bez inline skripti).
- **3D UI:** Realni 3D model renderovan u **Blenderu 5.3.1** u transparentni `WebM VP9` + `WebP` poster + Draco `.glb`.
- **Čisto razdvajanje slojeva:** Klijentski interfejs živi u `static/`, dok serverska logika, validacija, testovi i deploy konfiguracije žive u `app/`, `tests/` i `deploy/`.

---

## Korak 4: Dizajn Sistem, SR Tipografija i Blender 3D Produkcija

U skladu sa [`02-dizajn-sistem.md`](./specs/02-dizajn-sistem.md) definisan je vizuelni sistem i izvršen 3D produkcijski pipeline:

1. **Estetski pravac:** Evropski boutique dentalni atelje — topla alabaster pozadina (`#F7F5F0`), duboki tamni petrol tekst (`#0C2329`, kontrast **`14.96:1`**) i diskretni šampanj-zlatni akcenti (`#C5A059` za dekoraciju/3D prstenove, a tamna bronza `#7D5E20` sa kontrastom **`5.52:1`** za tekst na svetloj podlozi).
2. **Tipografija za srpski jezik:** Verifikovan je par **`Fraunces`** (editorial serif za naslove) + **`Plus Jakarta Sans`** (čist UI i `tabular-nums` za cenovnik) sa punim `latin-ext` opsegom (`č ć ž š đ Č Ć Ž Š Đ`).
3. **Proceduralno 3D modelovanje u Blenderu 5.3.1:**
   - Kroz 3 iteracije vizuelne kontrole oblikovana je anatomska porcelanska krunica sa 4 glatke kvržice i 2 korena, okružena sa 2 koso nagnuta brušena šampanj-zlatna prstena u studijskom osvetljenju na 100% providnoj pozadini.
   - Izrenderovano je `90` RGBA frejmova (`768×768`, `30fps`, 360° petlja) i enkodovano pomoću `ffmpeg`-a u `hero-tooth.webm` (**`304.19 KB`**, `yuva420p` alpha), `hero-tooth-poster.webp` (**`28.75 KB`**) i `hero-tooth.glb` (**`127.07 KB`**).

---

## Korak 5: Implementacija Frontend i Backend Slojeva

- **Frontend sloj (`static/`):** Izgrađeni su `index.html`, `politika-privatnosti.html`, `tokens.css`, `styles.css`, `main.js`, `motion-3d.js`, `booking.js`, `robots.txt`, `sitemap.xml` i `favicon.svg` — uključujući interaktivni 360° drag-to-rotate 3D pregled, `.card-3d` kartice, ARIA tabove cenovnika, filter usluga, `Dentist` JSON-LD šemu i strogu CSP usklađenost (nula inline JS-a i nula inline `style` atributa).
- **Backend sloj (`app/`, `tests/`, `deploy/`):** Izgrađen je kompletan FastAPI server (`main.py`, `config.py`, `clinic_data.py`, `database.py`, `schemas.py`, `security.py`, `mailer.py`), `deploy/` konfiguracije (Docker, Nginx, Cloudflare `_headers`) i integracioni `pytest` testovi.

---

## Korak 6: Dvostepena QA Verifikacija (`NO-GO` → Popravka → `GO_WITH_MINOR_NOTES`)

Nakon podizanja lokalnog servera na `http://127.0.0.1:8000` i live HTTP/API testiranja sprovedena je stroga QA revizija:

1. **Prvi QA krug (`NO-GO`):**
   - Otkriven je **1 `High` bloker** (`QA-01`: na Windowsu Python `StaticFiles` podrazumevano može servirati `.webp` i `.glb` kao `application/octet-stream`, što u kombinaciji sa `X-Content-Type-Options: nosniff` blokira prikaz Hero 3D postera u strogim pregledačima), uz **3 `Medium`** i **3 `Low`** nalaza (zaštita rate limitera od lažiranog `X-Forwarded-For`, sakrivanje 3D dugmeta pre `canplay` događaja i ujednačavanje persiranja „Zakažite“ na karticama usluga).
2. **Ciljana popravka i proširenje testova:**
   - Ispravljene su sve stavke u serverskom i klijentskom sloju i dodata još 3 automatizovana bezbednosna i MIME testa (ukupno **`14/14` `pytest` testova prolazi**).
3. **Ponovljena QA verifikacija (`GO_WITH_MINOR_NOTES`):**
   - Ponovljeni live HTTP test potvrdio je `Content-Type: image/webp` i `model/gltf-binary` uz `nosniff`.
   - Svih 7 popravki je verifikovano u kodu (`0 Critical, 0 High, 0 Medium, 0 Low`), dokumentovano u [`04-qa-izvestaj.md`](./specs/04-qa-izvestaj.md) i projekat je prebačen u status **`ready_for_launch`**.
