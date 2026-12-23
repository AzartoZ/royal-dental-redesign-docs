# 02 — Sistem i Orkestracija AI Agenata

Projekat je izgrađen pomoću prilagođenog multi-agent sistema **`web-agency-agents`**, organizovanog tako da svaki agent ima **jasno ograničenu odgovornost**, sopstvenu proceduru (`SKILL.md`), referentne čekliste (`references/*.md`) i strukturirane handoff fajlove.

---

## 1. Filozofija organizacije (Zašto 7 specijalizovanih agenata umesto jednog chata?)

Kada jedan opšti AI razgovor istovremeno traži klijente, piše prodajne mejlove, dizajnira interfejs, modeluje 3D, piše backend i sam sebe „testira“, brzo dolazi do gubitka fokusa, halucinacija i površne provere sopstvenih grešaka.

Zato je sistem podeljen na **4 nivoa izolacije**:

1. **Workspace pravila (`AGENTS.md`):** Globalni „ustav“ agencije koji se automatski učitava svakom agentu (etika, zabrana izmišljanja činjenica, obavezni handoff fajlovi, validni statusi).
2. **Progresivne veštine (`.agents/skills/<agent>/SKILL.md`):** Detaljan opis uloge, ulaza, strogih ograničenja i korak-po-korak procedure za pojedinačnog agenta. U kontekst se učitavaju samo kada je taj agent pozvan.
3. **Izolovani konteksti izvršavanja (Subagents / Čisti chatovi):** Svaki agent radi u svom čistom kontekstu — npr. `qa-perf` čita izgrađeni kod svežim očima i nema „emotivnu vezanost“ za kod koji su napisali `frontend` i `backend-devops`.
4. **Handoff isključivo preko fajlova (ne „po sećanju“):** Nijedan agent ne zavisi od neformalnog razgovora; sve odluke moraju biti zapisane u standardizovanim Markdown/CSV dokumentima.

---

## 2. Zlatna pravila za sve agente (`AGENTS.md`)

> [!CAUTION]
> Ova pravila važe bez izuzetka kroz celu Fazu 1 i Fazu 2:

1. **Nula izmišljanja činjenica i metrika:** Svaka mana sajta, email, telefon, cena, recenzija ili QA metrika mora imati direktan izvor. Ako podatak nije javno dostupan ili izmeren, obavezno se upisuje `UNKNOWN`, `MISSING_FROM_CLIENT` ili `NOT_MEASURED` (npr. `qa-perf` nikad ne sme da izmisli Lighthouse skor).
2. **Strogo etičko ponašanje:** Zabranjeno je bilo kakvo skeniranje ranjivosti, pentesting ili agresivni skrejping tuđih sajtova. U Fazi 1 dozvoljena je isključivo pasivna provera javnog HTML-a, dok sigurnosno testiranje radi isključivo nad sopstvenim lokalnim/staging kodom.
3. **Čovek u petlji (Human-in-the-Loop):**
   - `outreach` nikad ne šalje mejlove sam — samo kreira draftove (`draft_ready`).
   - `backend-devops` nikad ne radi produkcijski deploy, brisanje baze ni izmenu živih DNS/`MX` zapisa bez izričitog odobrenja korisnika.

---

## 3. Mapa svih 7 aktivnih agenata

### Faza 1 — Prodaja i priprema prilike

| Agent | Skill identifikator | Ulaz | Izlaz (Handoff) | Ključna uloga |
| :--- | :--- | :--- | :--- | :--- |
| **Agent 8** | `lead-scout` | Niša, grad, jezik (`SR`/`EN`) | `data/leads.csv`<br/>`data/audits/<slug>.md` | Pronalazi lokalne biznise sa zastarelim sajtovima, računa prodajni skor (`0–100`) i izdvaja **tačno 3 konkretne, dokazive mane**. |
| **Agent 9** | `outreach` | `leads.csv`, `audits/<slug>.md`, `sender-profile.md` | `data/outreach/<slug>.md`<br/>(`status = draft_ready`) | Pretvara tehničke nalaze u kratak, ljudski mejl za vlasnika firme (70–135 reči, bez žargona tipa „LCP/CLS/DOM“) + 2 follow-upa. |

### Faza 2 — Izrada full-stack + 3D sajta

| Agent | Skill identifikator | Ulaz | Izlaz (Handoff) | Ključna uloga |
| :--- | :--- | :--- | :--- | :--- |
| **Agent 1** | `pm-architect` | `leads.csv`, `audits/<slug>.md`, javni podaci klijenta | `projects/<slug>/brief.md`<br/>`projects/<slug>/architecture.md` | Definiše cilj konverzije, sitemap, `Out of scope`, bira najjednostavniji pouzdan stack i deli vlasništvo fajlova za paralelnu gradnju. |
| **Agent 2** | `ui-ux-motion` *(+ `blender-web-3d`)* | `brief.md`, `architecture.md` | `projects/<slug>/design-spec.md`<br/>`static/media/hero-tooth.*` | Kreira ne-generički vizuelni identitet, WCAG `>= 4.5:1` tokene, SR `latin-ext` tipografiju, motion budžet i renderuje 3D assete u Blenderu 5.3.1. |
| **Agent 3** | `frontend` | `brief.md`, `design-spec.md`, `architecture.md` | `static/**` (HTML, CSS, JS, SVG, SEO) | Implementira mobile-first UI, 3D interaktivnost, ARIA tabove, forme, `Dentist` JSON-LD i `prefers-reduced-motion` bez inline skripti. |
| **Agent 4** | `backend-devops` | `brief.md`, `architecture.md`, `design-spec.md` | `app/**`, `tests/**`, `deploy/**`, `.env.example` | Gradi FastAPI endpointe, SQLite WAL bazu, Pydantic validaciju, honeypot, anti-spoof rate limiter, CSP/security headere i `pytest` suite. |
| **Agent 5** | `qa-perf` | Svi projektni dokumenti + izgrađeni kod + live server | `projects/<slug>/qa-report.md`<br/>(`GO` / `NO-GO`) | Nezavisno testira kod, API, MIME tipove, pristupačnost, SEO i audit ispravke; blokira lansiranje (`NO-GO`) dok god postoji `Critical`/`High` bug. |

---

## 4. Sekvenca komunikacije i Handoff protokol

```mermaid
sequenceDiagram
    autonumber
    participant LS as Agent 8 (lead-scout)
    participant OR as Agent 9 (outreach)
    participant PM as Agent 1 (pm-architect)
    participant UX as Agent 2 (ui-ux-motion + Blender)
    participant FE as Agent 3 (frontend)
    participant BE as Agent 4 (backend-devops)
    participant QA as Agent 5 (qa-perf)

    LS->>OR: data/leads.csv + data/audits/royal-dental-novi-sad.md
    OR->>PM: data/outreach/royal-dental-novi-sad.md + verifikovani podaci sajta
    PM->>UX: brief.md (scope, 9 usluga, 19 cena, 3 recenzije) + architecture.md
    UX->>UX: Headless Blender 5.3.1 render (90 RGBA frejmova) + ffmpeg VP9/WebP/GLB
    par Paralelna izrada bez preklapanja fajlova
        UX->>FE: design-spec.md + static/media/hero-tooth.{webm,webp,glb}
        UX->>BE: architecture.md + CSP zahtevi (Google Fonts & Maps)
    end
    FE->>QA: static/* (HTML5, CSS tokens, 3D JS, ARIA cenovnik, JSON-LD)
    BE->>QA: app/* + tests/test_api.py (11/11 PASS) + live server :8000
    QA-->>BE: NO-GO (QA-01 High MIME .webp/.glb, QA-02 XFF rate-limit, QA-06)
    QA-->>FE: NO-GO (QA-03 3D dugme pre canplay, QA-04 OG/pravni tekst, QA-05/07)
    par Paralelna popravka nalaza
        BE->>QA: MIME registracija + TRUST_PROXY_HEADERS + BodySizeLimit (14/14 pytest PASS)
        FE->>QA: Progresivni 3D toggle + OG tagovi + dosledno persiranje „Zakažite“
    end
    QA->>PM: qa-report.md (0 otvorenih nalaza → GO_WITH_MINOR_NOTES / ready_for_launch)
```

---

## 5. Planirana Faza 3 (Štit i rast — spremna arhitekturna ekstenzija)

Sistem u `AGENTS.md` već predviđa priključivanje još 3 agenta nakon što sajt dobije `GO` u Fazi 2:
- **`security-blue-team` (Agent 6):** Dodatno ojačavanje produkcione infrastrukture, WAF pravila, backup verifikacija i monitoring.
- **`security-red-team` (Agent 7):** Autorizovano penetraciono testiranje **isključivo** nad sopstvenim lokalnim ili staging sajtom pre puštanja u rad.
- **`marketing` (Agent 10):** Kreiranje case study objava, lokalnog Google Business sadržaja i SEO kampanja na osnovu izmerenih poboljšanja.
