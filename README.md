# Royal Dental Novi Sad — End-to-End Redizajn Sajta & Multi-Agent Dokumentacija

Kompletna tehnička, dizajnerska i procesna dokumentacija redizajna sajta za **Stomatološku ordinaciju Royal Dental — Dr Nebojša Ničić** (`stomatolog-novi-sad.rs`, Novi Sad), izvedenog kroz **višefazni sistem specijalizovanih AI agenata** — od pasivnog audita i prodajnog outreach mejla (**Faza 1**) do arhitekture, 3D modelovanja u Blenderu 5.3.1, full-stack izrade u Python/FastAPI-ju i dvostepenog QA Launch Gate procesa (**Faza 2**).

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
| **[01 — End-to-End Proces (Od Audita do Lansiranja)](./docs/01-end-to-end-proces.md)** | Hronološki tok celog projekta korak po korak: kako je uočen problem na starom sajtu, kako su agenti predavali posao jedan drugom i kako je zatvoren QA ciklus. |
| **[02 — Sistem i Orkestracija AI Agenata](./docs/02-sistem-agenata.md)** | Detaljna arhitektura svih **7 agenata** (Faza 1 + Faza 2), zlatna pravila (`AGENTS.md`), progresivno učitavanje veština (`SKILL.md`) i handoff protokol preko fajlova. |
| **[03 — Dizajn Sistem, SR Tipografija i Blender 3D UI](./docs/03-dizajn-tipografija-i-3d-ui.md)** | Vizuelni pravac, WCAG 2.1 AA/AAA kontrast paleta, srpska `latin-ext` tipografija (`Fraunces` + `Plus Jakarta Sans`), Blender 5.3.1 → VP9 Alpha WebM pipeline i interaktivni 3D UI. |
| **[04 — Tehnička Arhitektura (Frontend + FastAPI Backend)](./docs/04-arhitektura-frontend-i-backend.md)** | Modularni CSP-čist frontend, Python 3.12 + FastAPI + SQLite WAL backend, API ugovori, zaštita od spama i spoofing-a, bezbednosni HTTP headeri i uputstvo za pokretanje/deploy. |
| **[05 — QA Izveštaj, Testovi i Rešavanje Bagova](./docs/05-qa-izvestaj-i-rezultati.md)** | Dokaz o ispravci svih mana starog sajta, svih 14 automatizovanih `pytest` testova, analiza 7 ulovljenih QA nalaza (`NO-GO` → Fix → `GO_WITH_MINOR_NOTES`) i pre-launch lista. |

### Izvorni handoff artefakti agenata (`docs/artifacts/`)
Autentični dokumenti koje su agenti generisali i koristili za međusobnu predaju posla tokom izrade:
- [`01-lead-scout-audit.md`](./docs/artifacts/01-lead-scout-audit.md) — Pasivni mini-audit starog sajta (Agent 8: `lead-scout`)
- [`02-outreach-email.md`](./docs/artifacts/02-outreach-email.md) — Personalizovani prodajni mejl i follow-up sekvenca (Agent 9: `outreach`)
- [`03-pm-brief.md`](./docs/artifacts/03-pm-brief.md) — Projektni brief, scope i verifikovani podaci ordinacije (Agent 1: `pm-architect`)
- [`04-ui-ux-motion-design-spec.md`](./docs/artifacts/04-ui-ux-motion-design-spec.md) — Kompletna UI/UX, token i 3D motion specifikacija (Agent 2: `ui-ux-motion`)
- [`05-architecture-plan.md`](./docs/artifacts/05-architecture-plan.md) — Full-stack arhitektura, API šeme, CSP i deploy plan (Agent 1 + Agent 4: `backend-devops`)
- [`06-qa-launch-gate-report.md`](./docs/artifacts/06-qa-launch-gate-report.md) — Zvanični QA & Re-QA Launch Gate izveštaj (Agent 5: `qa-perf`)

---

## Transformacija sajta: Stari sajt vs. Nova verzija

| Oblast | Stari sajt (`stomatolog-novi-sad.rs`) | Nova verzija (Faza 2 Redizajn) |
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

## Vizuelni tok rada svih agenata (Pipeline)

```mermaid
flowchart TD
    subgraph F1["FAZA 1 — Akvizicija i priprema (Prodaja)"]
        A8["Agent 8: lead-scout<br/>Pasivni javni audit (3 mane)"] -->|leads.csv + audit.md| A9["Agent 9: outreach<br/>SR personalizovani mejl + 2 follow-upa"]
    end

    subgraph F2["FAZA 2 — Izrada full-stack + 3D sajta (Delivery)"]
        A1["Agent 1: pm-architect<br/>Verifikacija činjenica, Scope & Stack"] -->|brief.md + architecture.md| A2["Agent 2: ui-ux-motion<br/>Design Tokens + Blender 5.3.1 3D render"]
        A2 -->|design-spec.md + WebM/WebP/GLB| A3["Agent 3: frontend<br/>HTML5, CSS3, 3D UI, ARIA, Schema.org"]
        A2 -->|architecture.md + CSP zahtevi| A4["Agent 4: backend-devops<br/>FastAPI, SQLite, Validacija, Security, Pytest"]
        A3 -->|static/*| A5["Agent 5: qa-perf<br/>Prvi QA prolaz"]
        A4 -->|app/* + tests/*| A5
        A5 -->|NO-GO: 1 High + 3 Med + 3 Low| FIX["Paralelna popravka<br/>Frontend + Backend/DevOps"]
        FIX -->|14/14 pytest PASS + MIME fix| REQA["Agent 5: qa-perf (Re-QA)<br/>0 otvorenih nalaza → GO_WITH_MINOR_NOTES"]
    end

    A9 -->|Klijent / Demo projekat| A1
```

---

## Ključne brojke projekta

- **Ukupno aktiviranih agenata:** `7` (`2` u Fazi 1 + `5` u Fazi 2)
- **Verifikovani podaci ordinacije:** `9` stomatoloških oblasti, `5` kategorija cenovnika (`19` stavki), `3` autentične recenzije pacijenata, `0` izmišljenih podataka
- **3D Web Media budžet:** `hero-tooth.webm` = **`304.19 KB`** (`VP9 yuva420p` providni alpha kanal), `hero-tooth-poster.webp` = **`28.75 KB`**, `hero-tooth.glb` = **`127.07 KB`** (Draco kompresija)
- **Ukupna težina početne strane (bez videa):** `~174.3 KB` nekompresovano (`~478.5 KB` sa celim 3D videom)
- **Automatizovani backend i security testovi:** **`14 / 14 PASSED`** (`pytest`)
- **QA Launch Gate:** `7` otkrivenih nalaza u prvom krugu → svih **`7 / 7` zatvoreno (`resolved`)** u Re-QA krugu
