# Project Brief: Stomatološka ordinacija Royal Dental — Dr Nebojša Ničić

- **Slug:** `royal-dental-novi-sad`
- **Datum kreiranja:** `2026-12-23`
- **Status projekta:** `ready_for_launch` *(Faza 2 Re-QA prošla sa odlukom `GO_WITH_MINOR_NOTES` — svih 7 nalaza `QA-01`–`QA-07` rešeno, `14/14` pytest testova i live MIME/API provere prošle; preostaju ručni pregled u pregledaču i klijentove potvrde pre produkcije)*
- **Tržište / Jezik:** `Srbija` / `SR` *(ekavica, obavezan font sa `latin-ext` podrškom za `č ć ž š đ`)*
- **Niša:** `stomatolog`
- **Grad / Država:** `Novi Sad, Srbija`
- **Postojeći sajt:** `https://www.stomatolog-novi-sad.rs/`
- **Izvor podataka (Faza 1):** `data/audits/royal-dental-novi-sad.md`, `data/leads.csv`, `data/outreach/royal-dental-novi-sad.md` + pasivna provera javnih stranica postojećeg sajta (`/`, `/usluge/`, `/cenovnik/`, `/komentari-pacijenata/`, `/stomatoloska-ordinacija/`, `/kontakt`)

---

## 1. Cilj sajta i konverzija

- **Primarni cilj (1 glavna akcija):** Zakazivanje **besplatnog prvog pregleda** (online forma za zakazivanje termina na sajtu + direktan klikabilni telefonski poziv `+381 63 395 432` iznad pregiba i u sticky/brzom pristupu).
- **Sekundarni cilj:** Brz kontakt putem WhatsApp/Viber poruke, slanje opšteg pitanja preko kontakt forme i provera transparentnog cenovnika i lokacije u Novom Sadu.
- **Ciljna publika:**
  - Lokalni pacijenti u Novom Sadu (odrasli i deca) koji traže pouzdanog stomatologa za bezbolne intervencije, preventivu, beljenje zuba ili protetiku.
  - Pacijenti iz regiona i dijaspore (npr. Hrvatska, Nemačka — potvrđeno kroz postojeće recenzije) kojima su važni transparentne cene, brzina izrade protetskih radova i fleksibilni termini.
- **Ključni problemi starog sajta koje OBAVEZNO rešavamo (iz Faze 1 audita i pasivne provere):**
  1. **[Lokalni SEO / Meta opis]:** Na starom sajtu `<meta name="description">` je presečen i doslovno sadrži `Stomatološka ordinacija Royal Dental se svakog meseca trudi da izađe Nastavi sa čitanjem »`. **Rešenje:** Potpun, jasan SEO meta opis (140–160 znakova) sa lokacijom u Novom Sadu, besplatnim prvim pregledom i pozivom na zakazivanje, uz Open Graph tagove i `Schema.org` (`Dentist`) JSON-LD.
  2. **[Prvi utisak / Struktura]:** Jedini `<h1>` na početnoj strani je `Radno vreme:` umesto jasne vrednosne ponude i CTA-a. **Rešenje:** Jasan, konverzioni `<h1>` iznad pregiba (stomatološka ordinacija u Novom Sadu, intervencije bez bola, besplatan prvi pregled) uz primarni CTA za zakazivanje i klikabilan broj telefona.
  3. **[Zastarelost / Tehničko održavanje]:** Footer prikazuje `© 2012-2022`, a sajt učitava zastarelu `swfobject.js?ver=2.2-20120417` skriptu iz 2012. i staru Contact Form 7 stilizaciju. **Rešenje:** Potpuno nova, lagana i bezbedna tehnička osnova bez zastarelih skripti, sa aktuelnim footerom i modernim dizajnom.
  4. **[Dodatno uočeno — integritet sadržaja]:** Na staroj stranici `/stomatoloska-ordinacija/` nalaze se slomljeni WordPress shortcode-ovi (`[/frame] [title_box...]`) i zaboravljeni lažni Lorem Ipsum tekst (`Kaserte lacneanrit... [/custom_list]`). **Rešenje:** 100% čist, proveren sadržaj na prirodnom srpskom jeziku bez ikakvih zaostalih shortcode-ova i Lorem Ipsum ostataka.

---

## 2. Obim rada (Scope)

- **Tip sajta:** Moderan prezentacioni & booking sajt sa jednim glavnim konverzionim tokom (`/`) + zasebna stranica privatnosti (`/politika-privatnosti`) + FastAPI backend za obradu zakazivanja, kontakt upita i serviranje verifikovanih podataka ordinacije.
- **Spisak stranica / sekcija (Sitemap):**
  - `/` — **Početna stranica (glavni konverzioni tok):**
    1. **Header & Navigacija:** Naziv/logo ordinacije, brzi linkovi ka sekcijama (`Usluge`, `Cenovnik`, `O ordinaciji`, `Iskustva`, `Kontakt`), klikabilan telefon i primarno CTA dugme (`Zakažite besplatan pregled`).
    2. **Hero sekcija (iznad pregiba):** Jedinstven `<h1>`, jasna poruka (`Intervencije bez bola` + `Prvi pregled je besplatan`), primarni CTA (`Zakažite besplatan pregled`) + sekundarni CTA (`Pozovite 063/39-54-32`), kartica radnog vremena/adrese i **3D dentalni centerpiece** (iz `blender-web-3d` produkcije).
    3. **Ponuda besplatnog prvog pregleda i 3 načela rada:** Konsultacije, analiza RTG snimaka, izrada plana terapije + 3 verifikovana načela (01 pacijenti kao bliski prijatelji, 02 praćenje i primena najnovijih tehnoloških trendova, 03 najbolji materijali na tržištu) i saradnja sa laboratorijom **Ceradent**.
    4. **Usluge (`#usluge`):** Svih 9 verifikovanih stomatoloških usluga sa jasnim opisima i direktnim linkom ka zakazivanju konkretne usluge.
    5. **Cenovnik (`#cenovnik`):** Transparentan, filtriran/kategorisan prikaz verifikovanog cenovnika u 5 grupa (`Plombe i lečenje`, `Higijena i dijagnostika`, `Beljenje zuba`, `Fasete i krunice`, `Proteze`), sa jasno istaknutom napomenom da se plaćanje vrši isključivo u dinarskoj protivvrednosti.
    6. **Iskustva pacijenata (`#iskustva`):** Prikaz tačno 3 verifikovane recenzije pacijenata (Anita iz Osijeka, Jovan iz Novog Sada, Aleksandar iz Minhena) — bez izmišljenih ocena ili lažnih komentara.
    7. **Online zakazivanje i kontakt (`#zakazivanje` / `#kontakt`):** Dve jasno razdvojene ili tabovane forme povezane na backend (`POST /api/appointments` za zakazivanje termina i `POST /api/contact` za opšta pitanja), uz klikabilan telefon, WhatsApp, Viber, email, radno vreme (sa napomenom za zakazivanje van radnog vremena na poziv) i Google Maps prikaz adrese `Teodora Pavlovića 9, 21102 Novi Sad`.
    8. **Footer:** Podaci ordinacije, radno vreme, brzi linkovi, link ka `/politika-privatnosti` i aktuelna godina autorskih prava.
  - `/politika-privatnosti` — Osnovna stranica politike privatnosti (obrada podataka iz formi za zakazivanje i kontakt, čuvanje podataka, kontakt za brisanje/izmenu podataka).
  - `/robots.txt` i `/sitemap.xml` — Tehnički SEO fajlovi.
- **Van obima (Out of scope — ne graditi u v1 bez posebnog dogovora):**
  - Korisnički nalozi / pacijentski portal i elektronski zdravstveni kartoni
  - Online naplata / e-commerce korpa
  - Blog / CMS uređivački panel za klijenta
  - Automatska sinhronizacija sa internim kalendarom ordinacije (Google Calendar / stomatološki softver)
  - Višejezična verzija (`EN` / `DE`) — v1 je isključivo na srpskom jeziku (`SR`)

---

## 3. Sadržaj i podaci od klijenta

> **Pravilo:** Svi podaci ispod su direktno verifikovani sa javnog sajta `https://www.stomatolog-novi-sad.rs/`. Sve što nije potvrđeno označeno je sa `MISSING_FROM_CLIENT` ili `CLIENT_CONFIRM` i ne sme se izmišljati.

### Osnovni i kontakt podaci (verifikovano)
- **Tačan naziv ordinacije:** Stomatološka ordinacija Royal Dental — Dr Nebojša Ničić
- **Vodeći lekar:** dr Nebojša Ničić
- **Adresa:** Teodora Pavlovića 9, 21102 Novi Sad
- **Telefon:** `+381 63 395 432` *(prikaz na sajtu: `063/39-54-32` / `+381 63 395 432`; link: `tel:+38163395432`)*
- **Email:** `kontakt@stomatolog-novi-sad.rs` *(link: `mailto:kontakt@stomatolog-novi-sad.rs`)*
- **Radno vreme:**
  - Ponedeljak, Sreda, Petak: `11:00–19:00`
  - Utorak, Četvrtak: `10:00–18:00`
  - Subota i Nedelja: Ne radimo
  - *Napomena:* Mogućnost zakazivanja i van radnog vremena na poziv.
- **WhatsApp / Viber / Mapa:**
  - WhatsApp i Viber: na starom sajtu postoje direktni linkovi vezani za `+381 63 395 432` (`CLIENT_CONFIRM` za tačan broj ako se razlikuje od glavnog telefona).
  - Google Maps: lokacija `Teodora Pavlovića 9, 21102 Novi Sad`.
  - Instagram / Facebook / ostale društvene mreže: `MISSING_FROM_CLIENT` *(ne dodavati lažne linkove u footer)*.

### Ključna ponuda i načela rada (verifikovano)
- **Ključna ponuda:** **Prvi pregled je besplatan** — uključuje konsultacije, analizu RTG snimaka i izradu plana terapije.
- **Obećanje tretmana:** Intervencije bez bola.
- **3 načela rada:**
  - `01` Naše pacijente tretiramo kao bliske prijatelje.
  - `02` Praćenje i primena najnovijih tehnoloških trendova u stomatologiji.
  - `03` Najbolji materijali na tržištu.
- **Partnerstvo:** Uska saradnja sa zubotehničkom laboratorijom **Ceradent**.

### 9 verifikovanih usluga (sa `/usluge/`)
1. **Fiksna protetika** (mostovi i krunice)
2. **Mobilna protetika** (proteze)
3. **Zubna tehnika** (saradnja sa Ceradent laboratorijom)
4. **Oralna hirurgija**
5. **Ortodoncija** (mobilni i fiksni aparati)
6. **Parodontologija**
7. **Dečja stomatologija**
8. **Izbeljivanje zuba** (lasersko, ordinacijsko, kućno)
9. **Endodoncija** (lečenje zubnih kanala)

### Verifikovani cenovnik (sa `/cenovnik/`)
> *Cene su izražene u evrima (€); plaćanje se vrši isključivo u dinarskoj protivvrednosti. (`CLIENT_CONFIRM` pre produkcijskog lansiranja da su sve aktuelne i promotivne cene i dalje na snazi.)*

| Kategorija | Usluga | Cena | Napomena |
| :--- | :--- | :--- | :--- |
| **Plombe i lečenje** | Kompozitni ispun (bela plomba) | od 30 € | — |
| **Plombe i lečenje** | Kompozitni ispun MOD | 35 € | — |
| **Plombe i lečenje** | Kompozitna nadogradnja | 38 € | — |
| **Plombe i lečenje** | Aplikacija leka | 17 € | — |
| **Higijena i dijagnostika** | Uklanjanje zubnog kamenca i poliranje | 25 € | — |
| **Higijena i dijagnostika** | Peskiranje zuba | 13 € | — |
| **Higijena i dijagnostika** | Obrada parodontalnog džepa | 13 € | — |
| **Higijena i dijagnostika** | RTG snimak jednog zuba | 8 € | — |
| **Beljenje zuba** | Lasersko beljenje | 125 € | Redovna cena: 240 € |
| **Beljenje zuba** | Ordinacijsko beljenje | 125 € | Redovna cena: 240 € |
| **Beljenje zuba** | Kućno beljenje splintovima | 125 € | Redovna cena: 240 € |
| **Fasete i krunice** | Kompozitne fasete | 52 € | — |
| **Fasete i krunice** | Metalokeramička kruna | od 115 € | Redovna cena: 125 € |
| **Fasete i krunice** | Cirkonijum (bezmetalna) keramička kruna | od 220 € | Redovna cena: 240 € |
| **Fasete i krunice** | Livena nadogradnja | 25 € | — |
| **Fasete i krunice** | Fiberglas nadogradnja | 50 € | Redovna cena: 60 € |
| **Proteze** | Totalna proteza | 300 € | — |
| **Proteze** | Parcijalna akrilatna proteza | 330 € | — |
| **Proteze** | Beli vironit / Thermosense savitljiva proteza | 425 € | — |

### 3 verifikovane recenzije pacijenata (sa `/komentari-pacijenata/`)
1. **Anita, Osijek (Menadžer):**
   > „Već dvije godine ja i moja obitelj dolazimo u ordinaciju i nije nam problem da putujemo do Novog Sada da bi sredili zube. Svaka preporuka za Dr. Ničića jer nam uvijek izađe u susret s terminima, a i sa cijenom. Novi zubi su mi prelijepi.“
2. **Jovan, Novi Sad (Programer):**
   > „Moja devojka i ja dolazimo već duže vreme i uvek smo zadovoljni kvalitetom i cenom. Zahvaljujem se doktoru Nebojši jer sam uz pomoć njega izgubio strah od zubara. Sve preporuke, uvek se osećamo kao kod kuće.“
3. **Aleksandar, Minhen (Prodavac):**
   > „U ordinaciji su mi urađene navlake na 6 zuba. Hvala puno doktoru Nebojši jer mi je izašao u susret sa terminima i brzinom kojom je rad završen. Veliki pozdrav iz Minhena!“

### Status brend materijala i tona
- **Brand materijali (logo, originalne fotografije ordinacije/tima, portret dr Ničića):** `MISSING_FROM_CLIENT` *(u v1 koristimo čist tipografski/vektorski monogram Royal Dental, sopstveni 3D Blender dentalni centerpiece i čiste UI grafike bez lažnih stock fotografija „našeg tima“)*.
- **Tekstovi / ponuda / cenovnik:** Verifikovani sa javnog sajta; potrebna finalna potvrda klijenta (`CLIENT_CONFIRM`) za ažurnost promotivnih cena i teksta politike privatnosti (PIB/MB ordinacije ako je potrebno navesti).
- **Ton komunikacije:** Stručan, smiren, topao i pristupačan srpski jezik (ekavica, persiranje posetiocu), bez medicinskog zastrašivanja i bez marketinških klišea.

---

## 4. Tehnički izbor i integracije

- **Izabrani stack:** Python 3.12 (`uv`) + **FastAPI** + **Uvicorn** + **SQLite** (backend & serviranje statike) + modularni **HTML5 + CSS3 (design tokens, glass/3D UI depth) + Vanilla ES Modules** (frontend). Detalji u `projects/royal-dental-novi-sad/architecture.md`.
- **Potrebne integracije:**
  - Online forma za zakazivanje termina (`POST /api/appointments`) i kontakt forma (`POST /api/contact`) sa perzistencijom u SQLite bazi i email obaveštenjem (adapter sa bezbednim lokalnim fallbackom dok se ne unesu produkcijski kredencijali).
  - Klikabilni `tel:`, `mailto:`, WhatsApp i Viber linkovi.
  - Google Maps ugrađena mapa / link ka ruti za `Teodora Pavlovića 9, 21102 Novi Sad`.
  - Strukturirani podaci `Schema.org` (`Dentist` JSON-LD) + Open Graph meta tagovi.
- **3D / napredni motion:** `blender-web-3d` — realan 3D dentalni centerpiece modelovan i renderovan u Blender 5.3.1 (`D:\BlenderWebProjects\royal-dental-novi-sad\`), eksportovan kao transparentni `WebM VP9` + `H.264 MP4` fallback + `WebP` poster + `.glb`, uz suptilne 3D interaktivne UI kartice (CSS 3D perspective tilt + parallax) i punu podršku za `prefers-reduced-motion`.
- **Hosting / domen / deploy:** Ciljni produkcijski domen `https://www.stomatolog-novi-sad.rs/` (`CLIENT_CONFIRM` za DNS/hosting pristup); pripremljen Docker/Nginx/VPS deploy paket i staging verifikacija pre objave.
- **Rok / ciljni datum lansiranja:** `CLIENT_CONFIRM` *(interni MVP redizajn spreman odmah nakon prolaza Faze 2 QA Launch Gate-a)*.

---

## 5. Kriterijumi prihvatanja (Definition of Done)

- [ ] Sve 3 glavne mane iz Faze 1 audita (SEO meta opis, smislen `<h1>` iznad pregiba, uklonjene zastarele skripte i osvežen footer) + uklanjanje shortcode/Lorem Ipsum ostataka su dokazivo rešene.
- [ ] Svaka stranica i sekcija radi čitljivo i bez horizontalnog skrola na mobilnom (`390px`), tabletu (`768px`) i desktopu (`1440px`).
- [ ] Svi srpski dijakritici (`č ć ž š đ`) se ispravno prikazuju bez zamene fonta.
- [ ] Klikabilni `tel:+38163395432`, `mailto:kontakt@stomatolog-novi-sad.rs`, WhatsApp/Viber i Google Maps rade ispravno.
- [ ] Forme `POST /api/appointments` i `POST /api/contact` imaju server-side i klijentsku validaciju, honeypot, rate limit, upis u SQLite bazu i jasne poruke o uspehu/grešci.
- [ ] 3D dentalni centerpiece ima `WebP` poster, ne blokira LCP, poštuje `prefers-reduced-motion` i radi glatko bez JS/console grešaka.
- [ ] `GET /api/admin/inquiries` odbija neautorizovane zahteve sa `401 Unauthorized` i vraća podatke samo uz ispravan `X-Admin-Token`.
- [ ] `qa-perf` je dao status `GO` ili `GO_WITH_MINOR_NOTES` u `projects/royal-dental-novi-sad/qa-report.md` (nula otvorenih `Critical`/`High` nalaza).
- [ ] Sajt je spreman za opcionu Fazu 3 (`security-blue-team` / `security-red-team` na stagingu) i klijentovu finalnu potvrdu pre lansiranja.

---

## 6. Otvorena pitanja za klijenta (ne blokiraju izradu MVP-a)

- [ ] **Cene (`CLIENT_CONFIRM`):** Potvrditi da li su sve cene i akcije iz cenovnika (posebno beljenje zuba `125 €` umesto `240 €` i krunice) i dalje važeće.
- [ ] **Vizuelni materijali (`MISSING_FROM_CLIENT`):** Dostaviti originalan vektorski logo (ako postoji), autentične fotografije ordinacije i portret dr Nebojše Ničića (opciono za zamenu ilustrativnih blokova).
- [ ] **Pravni podaci za politiku privatnosti (`MISSING_FROM_CLIENT`):** Pun zvaničan pravni naziv preduzetničke radnje/ordinacije, PIB i matični broj za stranicu `/politika-privatnosti`.
- [ ] **Komunikacioni kanali (`CLIENT_CONFIRM`):** Potvrditi da li se WhatsApp i Viber koriste na broju `+381 63 395 432` i da li ordinacija ima zvanične Instagram/Facebook naloge.
- [ ] **Domen, DNS i email isporuka (`MISSING_FROM_CLIENT`):** Pristup DNS panelu za `stomatolog-novi-sad.rs` (uz očuvanje postojećih MX zapisa!) i izbor SMTP / Resend naloga za slanje obaveštenja na `kontakt@stomatolog-novi-sad.rs`.

---

## 7. Plan izvršavanja (Redosled agenata Faze 2)

1. **`ui-ux-motion` (Agent 2)** → čita `brief.md` i `architecture.md`, definiše kompletan dizajn sistem, layout wireframe, tipografiju (`latin-ext`), 3D Blender scenu i motion pravila u `projects/royal-dental-novi-sad/design-spec.md`.
2. **`frontend` (Agent 3) + `backend-devops` (Agent 4)** *(paralelno po razdvojenom vlasništvu fajlova iz `architecture.md`)* → grade aplikaciju u `C:\Users\Marko\.gemini\antigravity\scratch\sites\royal-dental-novi-sad` i 3D assete u `D:\BlenderWebProjects\royal-dental-novi-sad\`.
3. **`qa-perf` (Agent 5)** → pokreće testove, proverava uživo lokalni server, responsive prikaz, SEO, pristupačnost, 3D performanse i bezbednosne headere, i piše `projects/royal-dental-novi-sad/qa-report.md` (`GO` / `NO-GO`).
4. *(Opciono, Faza 3 pre produkcije)* → `security-blue-team` → `security-red-team` na staging instanci → produkcijski deploy nakon klijentovog odobrenja.
