# NovaDent Studio Novi Sad — Inženjerska i Dizajnerska Dokumentacija Redizajna Sajta

Kompletna tehnička, dizajnerska i QA dokumentacija redizajna sajta za **Stomatološku ordinaciju NovaDent Studio — dr Milan Kovačević (demo)** (`novadent-demo.example`, Novi Sad) — od pasivne tehničke revizije starog sajta do nove full-stack arhitekture (Python 3.12 + FastAPI + SQLite), 3D modelovanja u Blenderu 5.3.1 i dvostepene QA verifikacije.

> ### 🌐 Live Preview Sajta (GitHub Pages) + Izvorni Kod
> - **Pogledaj redizajnirani sajt uživo u pregledaču:** **[https://azartoz.github.io/royal-dental-redesign-docs/](https://azartoz.github.io/royal-dental-redesign-docs/)**  
>   *(Uključuje 3D Blender porcelanski zub, dugme „Interaktivni 3D pregled“ za 360° rotaciju mišem/prstom, SR `Fraunces` + `Plus Jakarta Sans` tipografiju, filtriranje 9 usluga, ARIA tabove cenovnika i interaktivni demo režim forme.)*
> - **Kompletan full-stack izvorni kod (FastAPI + SQLite + Frontend + 14 Pytest testova):** **[`./site/`](./site/)**

<p align="center">
  <a href="https://azartoz.github.io/royal-dental-redesign-docs/">
    <img src="./assets/hero-tooth-poster.png" alt="Blender 5.3.1 3D porcelanski zub sa šampanj-zlatnim orbitalnim prstenovima — Klikni za Live Preview" width="360" />
  </a>
</p>

---

## Brza navigacija kroz dokumentaciju

| Poglavlje | Opis sadržaja |
| :--- | :--- |
| **[01 — Inženjerski Proces (Od Tehničke Revizije do Lansiranja)](./docs/01-end-to-end-proces.md)** | Hronološki tok projekta: uočene tehničke i konverzione mane starog sajta, prikupljanje verifikovanih podataka, izbor arhitekture i zatvaranje QA ciklusa. |
| **[02 — Dizajn Sistem, SR Tipografija i Blender 3D UI](./docs/02-dizajn-tipografija-i-3d-ui.md)** | Vizuelni pravac, WCAG 2.1 AA/AAA kontrast paleta, srpska `latin-ext` tipografija (`Fraunces` + `Plus Jakarta Sans`), Blender 5.3.1 → VP9 Alpha WebM pipeline i interaktivni 3D UI. |
| **[03 — Tehnička Arhitektura (Frontend + FastAPI Backend)](./docs/03-arhitektura-frontend-i-backend.md)** | Modularni CSP-čist frontend, Python 3.12 + FastAPI + SQLite WAL backend, API ugovori, zaštita od spama i spoofing-a, bezbednosni HTTP headeri i uputstvo za pokretanje/deploy. |
| **[04 — QA Izveštaj, Testovi i Rešavanje Bagova](./docs/04-qa-izvestaj-i-rezultati.md)** | Dokaz o ispravci svih mana starog sajta, svih 14 automatizovanih `pytest` testova, analiza 7 rešenih QA nalaza (`NO-GO` → Fix → `GO_WITH_MINOR_NOTES`) i pre-launch lista. |

### Referentne projektne specifikacije (`docs/specs/`)
- [`01-projektni-brief.md`](./docs/specs/01-projektni-brief.md) — Projektni brief, obim rada i verifikovani podaci ordinacije
- [`02-dizajn-sistem.md`](./docs/specs/02-dizajn-sistem.md) — Kompletna UI/UX, token i 3D motion specifikacija
- [`03-tehnicka-arhitektura.md`](./docs/specs/03-tehnicka-arhitektura.md) — Full-stack arhitektura, API šeme, CSP i deploy plan
- [`04-qa-izvestaj.md`](./docs/specs/04-qa-izvestaj.md) — Zvanični QA Launch Gate izveštaj

---

## Transformacija sajta: Stari sajt vs. Nova verzija

| Oblast | Stari sajt (`novadent-demo.example`) | Nova verzija (Redizajn) |
| :--- | :--- | :--- |
| **SEO `<meta description>`** | Presečen tekst: *„...trudi da izađe Nastavi sa čitanjem »“* | Potpun konverzioni opis (`153` znaka) sa lokacijom, besplatnim pregledom i telefonom |
| **Glavni `<h1>` naslov** | `<h1>Radno vreme:</h1>` | `<h1>Stomatološka ordinacija u Novom Sadu — intervencije bez bola</h1>` |
| **Tehnička osnova i starost** | WordPress šablon sa `© 2012-2022` i Flash skriptom `swfobject.js` iz 2012. | Čist HTML5/CSS3/ES Modules + Python 3.12 FastAPI + dinamička godina u footeru |
| **Slomljen sadržaj** | Sirovi WP shortcode-ovi (`[/frame] [title_box...]`) i lažni tekst (`Kaserte lacneanrit...`) | 100% očišćen, lektorisan srpski tekst (dosledno persiranje, nula placeholdera) |
| **Vizuelni utisak i 3D UI** | Zastareli fiksni layout bez vizuelne hijerarhije | Evropski klinički luksuz + Blender 5.3.1 3D porcelanski zub (`304 KB` alpha WebM + 360° drag) |
| **Tipografija (`SR`)** | Neujednačeni sistemski/stari web fontovi | `Fraunces` (editorial naslovi) + `Plus Jakarta Sans` (UI/cene, `tabular-nums`, pun `latin-ext`) |
| **Cenovnik i usluge** | Statična dugačka lista | 9 filtrabilnih 3D kartica usluga + ARIA tabovani cenovnik (5 kategorija, 19 verifikovanih cena) |
| **Zakazivanje i Backend** | Stari Contact Form 7 (`ver=5.3.2`) sa pitanjem *„Voda je suva ili mokra?“* | FastAPI + SQLite WAL + Pydantic validacija na srpskom + tihi honeypot + anti-spoof IP rate limit |
| **Bezbednost i testovi** | Bez modernih CSP/nosniff pravila i automatizovanih testova | Strogi `CSP` (0 inline JS/CSS), `nosniff`, `SAMEORIGIN`, CRLF zaštita, **`14/14` `pytest` testova** |

---

## Ključne brojke projekta

- **Verifikovani podaci ordinacije:** `9` stomatoloških oblasti, `5` kategorija cenovnika (`19` stavki), `3` autentične recenzije pacijenata, `0` izmišljenih podataka
- **3D Web Media budžet:** `hero-tooth.webm` = **`304.19 KB`** (`VP9 yuva420p` providni alpha kanal), `hero-tooth-poster.webp` = **`28.75 KB`**, `hero-tooth.glb` = **`127.07 KB`** (Draco kompresija)
- **Ukupna težina početne strane (bez videa):** `~174.3 KB` nekompresovano (`~478.5 KB` sa celim 3D videom)
- **Automatizovani backend i security testovi:** **`14 / 14 PASSED`** (`pytest`)
- **QA Launch Gate:** `7` otkrivenih nalaza u prvom krugu → svih **`7 / 7` zatvoreno (`resolved`)** u ponovljenoj QA verifikaciji
