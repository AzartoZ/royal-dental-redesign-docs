# Design & Motion Spec: Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)

- **Slug:** `royal-dental-novi-sad`
- **Datum:** `2026-12-23`
- **Izvor:** `brief.md`, `architecture.md` i inicijalna tehnička revizija postojećeg sajta
- **Status:** `ready_for_build` *(dizajn sistem i 3D Blender resursi spremni za razvoj frontend i backend sloja)*

---

## 1. Vizuelni pravac

- **Utisak / karakter brenda (3 prideva):** `klinički besprekoran, topao, diskretno luksuzan`
- **Koncept („European Boutique Dental Atelier“):**
  Umesto hladnih bolničkih plavo-belih šablona ili generičkih tamnih „AI SaaS“ gradijenata, NovaDent Studio vizuelni identitet spaja **švajcarsku kliničku preciznost** i **topao ljudski pristup** dr Milana Kovačevića. Pozadina je topli porcelanski alabaster (`#F7F5F0`), tipografija kombinuje editorial karakter (`Fraunces`) sa izuzetno čitljivim geometrijskim sans-serifom (`Plus Jakarta Sans`), dok akcenti od brušenog šampanj-zlata (`#C5A059`) i dubokog petrol mastila (`#0C2329`) daju suptilan utisak poverenja, čistoće i dugotrajnog kvaliteta.
- **Pravilo prvih 5 sekundi (Konverzija iznad pregiba):**
  Posetilac odmah vidi: (1) *ko smo* (`Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)`), (2) *gde smo* (`Bulevar Primera 12 (demo), Novi Sad`), (3) *ključnu vrednost* (`Intervencije bez bola • Prvi pregled je besplatan`) i (4) *kako da deluje odmah* (`Zakažite besplatan pregled` + klikabilan `060/000-0000`).
- **Šta strogo izbegavamo (Anti-slop):**
  - Bez ljubičasto-cijan/neonskih AI gradijenata, bez tamnih „cyber“ kartica i bez kič zlatnog teksta slabog kontrasta.
  - Bez izmišljenih stock fotografija „osmeha sa reklamnog plakata“ ili lažnih portreta doktora (`MISSING_FROM_CLIENT` — koristimo originalnu 3D porcelansku skulpturu iz Blendera, vektorski monogram `RD` i čiste arhitektonske kartice).
  - Bez lažnih zvezdica, izmišljenih brojki pacijenata i zaostalih WordPress shortcode/Lorem Ipsum elemenata.
  - Bez blokiranja LCP-a animacijama (`opacity: 0` na hero H1/vizualu je zabranjeno).
- **Vizuelna referenca (stil, bez kopiranja):** Savremene evropske/švajcarske privatne dentalne klinike i Apple produktna studijska estetika (puno belog prostora, porcelanski sjaj, precizne tanke linije `1px`, taktilna 3D dubina bez vizuelne buke).

---

## 2. Design Tokens (`static/css/tokens.css`)

### Boje (svaki par teksta i pozadine verifikovan na WCAG >= 4.5:1)

| Token | Hex / Vrednost | Namena | Proveren kontrast |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F7F5F0` | Glavna pozadina (topli porcelan / alabaster) | — |
| `--color-surface` | `#FFFFFF` | Kartice, forme, modal/drawer (čisto klinički belo) | — |
| `--color-surface-alt` | `#EFECE4` | Suptilna smena sekcija, tab trake, tagovi | — |
| `--color-surface-dark` | `#0C2329` | Footer, tamni akcentni blok (duboki petrol) | — |
| `--color-text` | `#0C2329` | Glavni tekst i naslovi | `14.96:1` na `#F7F5F0` / `16.30:1` na `#FFFFFF` (AAA) |
| `--color-text-muted` | `#485E63` | Sekundarni tekst, opisi, meta informacije | `6.31:1` na `#F7F5F0` / `6.87:1` na `#FFFFFF` (AA+) |
| `--color-text-on-dark` | `#F7F5F0` | Glavni tekst na tamnoj `#0C2329` pozadini | `14.96:1` (AAA) |
| `--color-text-on-dark-muted` | `#C3D4D8` | Sekundarni tekst u footeru | `10.9:1` na `#0C2329` (AAA) |
| `--color-primary` | `#0C2329` | Primarno CTA dugme (Default) | `#FFFFFF` tekst: `16.30:1` (AAA) |
| `--color-primary-hover` | `#0F5C58` | Primarno CTA dugme (Hover) / Aktivni tab | `#FFFFFF` tekst: `7.80:1` (AAA) |
| `--color-primary-contrast` | `#FFFFFF` | Tekst na primarnom dugmetu | `>= 7.80:1` |
| `--color-link` | `#0F5C58` | Inline linkovi, interaktivni tekst, aktivne oznake | `7.16:1` na `#F7F5F0` / `7.80:1` na `#FFFFFF` (AAA) |
| `--color-accent` | `#C5A059` | **Royal Champagne Gold** — dekorativne ivice, ikone, linije, 3D prstenovi, tekst **isključivo** na `#0C2329` | `6.63:1` na `#0C2329` (AA+). *Ne koristiti kao tekst na beloj pozadini!* |
| `--color-accent-text` | `#7D5E20` | **WCAG-bezbedna zlatno-bronzana** za eyebrow natpise, akcijske bedževe i zlatni tekst na svetlim pozadinama | `5.52:1` na `#F7F5F0` / `6.01:1` na `#FFFFFF` / `5.10:1` na `#EFECE4` (AA+) |
| `--color-accent-soft` | `rgba(197, 160, 89, 0.14)` | Blagi šampanj okvir za ikone i istaknute bedževe | Dekorativni podton |
| `--color-teal-soft` | `rgba(15, 92, 88, 0.10)` | Suptilna pozadina za aktivne filtere i info kartice | Dekorativni podton |
| `--color-border` | `#DFDBD0` | Arhitektonske 1px linije i okviri kartica | — |
| `--color-border-strong` | `#C7C1B2` | Okviri input polja i hover ivice | — |
| `--color-error` | `#B42318` | Poruke o grešci u formi | `6.12:1` na `#FFFFFF` (AA+) |
| `--color-error-bg` | `#FEF3F2` | Pozadina banera greške | — |
| `--color-success` | `#116530` | Potvrda uspešnog zakazivanja/slanja | `6.85:1` na `#FFFFFF` (AA+) |
| `--color-success-bg` | `#ECFDF3` | Pozadina banera uspeha | — |

```css
:root {
  /* Palette */
  --color-bg: #F7F5F0;
  --color-surface: #FFFFFF;
  --color-surface-alt: #EFECE4;
  --color-surface-dark: #0C2329;

  --color-text: #0C2329;
  --color-text-muted: #485E63;
  --color-text-on-dark: #F7F5F0;
  --color-text-on-dark-muted: #C3D4D8;

  --color-primary: #0C2329;
  --color-primary-hover: #0F5C58;
  --color-primary-contrast: #FFFFFF;
  --color-link: #0F5C58;

  --color-accent: #C5A059;
  --color-accent-text: #7D5E20;
  --color-accent-soft: rgba(197, 160, 89, 0.14);
  --color-teal-soft: rgba(15, 92, 88, 0.10);

  --color-border: #DFDBD0;
  --color-border-strong: #C7C1B2;
  --color-error: #B42318;
  --color-error-bg: #FEF3F2;
  --color-success: #116530;
  --color-success-bg: #ECFDF3;

  /* Typography */
  --font-display: 'Fraunces', Georgia, 'Times New Roman', serif;
  --font-body: 'Plus Jakarta Sans', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;

  --text-xs: 0.8125rem;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.125rem;
  --text-h3: clamp(1.18rem, 1.8vw, 1.375rem);
  --text-h2: clamp(1.75rem, 3.2vw, 2.65rem);
  --text-h1: clamp(2.25rem, 4.4vw, 3.65rem);

  /* Layout & Spacing */
  --container-max: 1200px;
  --container-pad: clamp(1rem, 4vw, 2rem);
  --section-space: clamp(4rem, 7.5vw, 6.5rem);
  --header-height: 76px;

  /* Radius */
  --radius-sm: 10px;
  --radius-md: 16px;
  --radius-lg: 24px;
  --radius-pill: 999px;

  /* Elevation (suptilna porcelanska dubina, bez jakih crnih drop-shadow efekata) */
  --shadow-sm: 0 2px 10px rgba(12, 35, 41, 0.05);
  --shadow-md: 0 12px 32px -8px rgba(12, 35, 41, 0.09), 0 2px 6px rgba(12, 35, 41, 0.04);
  --shadow-lg: 0 24px 54px -14px rgba(12, 35, 41, 0.13), 0 4px 12px rgba(12, 35, 41, 0.05);
  --shadow-float: 0 16px 36px -10px rgba(12, 35, 41, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.85);

  /* Focus Ring */
  --focus-ring: 0 0 0 3px rgba(15, 92, 88, 0.35);

  /* Motion */
  --ease-out-expo: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-fast: 160ms;
  --dur-med: 260ms;
  --dur-reveal: 520ms;

  /* Z-index layers */
  --z-base: 1;
  --z-float: 10;
  --z-header: 40;
  --z-mobile-bar: 45;
  --z-drawer: 60;
}
```

### Tipografija (100% proverena SR `latin-ext` podrška za `č ć ž š đ Č Ć Ž Š Đ`)

- **Display / Naslovi:** **`Fraunces`** (optički varijabilni serif sa toplim, suptilnim karakterom; težine `400`, `500`, `600`, italic `400`).
- **Body / UI / Cene:** **`Plus Jakarta Sans`** (moderan, izuzetno čitljiv humanističko-geometrijski sans-serif; težine `400`, `500`, `600`, `700`).
- **Obavezni Google Fonts `<link>` u `<head>`** (uključuje `latin-ext` i `display=swap`):
  ```html
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&subset=latin-ext&display=swap" rel="stylesheet">
  ```
  *(Napomena za serverski CSP: `style-src` mora dozvoliti `https://fonts.googleapis.com`, a `font-src` mora dozvoliti `https://fonts.gstatic.com`.)*
- **Tipografska pravila:**
  - `body`: `16px` (`1rem`), `line-height: 1.65`, `-webkit-font-smoothing: antialiased`.
  - `h1`, `h2`: `font-family: var(--font-display)`, `letter-spacing: -0.02em`, `line-height: 1.12`, `font-weight: 500`.
  - Cenovnik i radno vreme: `font-variant-numeric: tabular-nums;` za perfektno poravnanje cifara.
  - Eyebrow oznake: `font-size: 0.78rem`, `font-weight: 700`, `letter-spacing: 0.12em`, `text-transform: uppercase`, `color: var(--color-accent-text)`.

---

## 3. 3D UI Sistem (Blender 5.3.1 + Frontend 3D dubina)

### 3.1 Hero 3D Centerpiece (Blender 5.3.1 3D Produkcija)
- **3D Scena (izgrađena i renderovana u Blender 5.3.1 na `D:\BlenderWebProjects\royal-dental-novi-sad\`):**
  - Anatomski skulpturalna porcelansko-biserasta krunica molara (glatke četiri kvržice, blaga centralna fosa, čist cervikalni prelaz u dva skladna, blago zaobljena korena, Voxel Remesh + Smooth Shading, keramički višeslojni šejder sa porcelanskom glazurom i suptilnom toplom bazom).
  - Dva koso nagnuta, tanka orbitalna prstena od brušenog šampanj-zlata (`#C5A059` metalik) sa po jednim diskretnim zlatnim akcentnim zrnom, koji se u suprotnim smerovima kreću u realnom 3D prostoru ispred i iza zuba.
  - Studijsko 3-point + rim + negativno petrol osvetljenje na 100% transparentnoj pozadini (`film_transparent = True`, `RGBA`), bez oštrih senki ili isečenih ivica (`~12%` sigurne margine).
- **Eksportovani optimizovani web fajlovi u `static/media/`:**
  - `hero-tooth.webm` — Transparentni 360° loop video (`768x768`, `30fps`, `90` frejmova = `3.0s`, `VP9` + `yuva420p` alpha kanal).
  - `hero-tooth-poster.webp` — Visokokvalitetan prvi/najbolji frejm sa providnom pozadinom za instant LCP i `prefers-reduced-motion` fallback.
  - `hero-tooth.glb` — Optimizovan Draco-kompresovan 3D model za arhivu i progresivno WebGL/3D unapređenje.
- **Prikaz u Hero sekciji (`motion-3d.js`):**
  1. **LCP & Instant Paint:** `<img class="hero-3d-poster" src="/static/media/hero-tooth-poster.webp" width="768" height="768" alt="3D porcelanska skulptura zuba sa zlatnim prstenovima — NovaDent Studio Novi Sad" loading="eager" fetchpriority="high">` prikazuje se odmah bez čekanja JS-a.
  2. **Glatki 3D Loop:** Kada nije uključen `prefers-reduced-motion`, `<video class="hero-3d-video" autoplay muted loop playsinline preload="metadata" poster="/static/media/hero-tooth-poster.webp">` sa `<source src="/static/media/hero-tooth.webm" type="video/webm">` preuzima neprekidnu rotaciju (`opacity: 0 -> 1` tek kada `canplay` okine, bez bljeska).
  3. **Interaktivni 3D režim („Rotiraj 3D model“ toggle — 0 eksternih CDN skripti, 100% CSP-bezbedan):**
     - Ispod 3D stejdža nalazi se suptilno dugme (`aria-pressed="false"`): **„Interaktivni 3D pregled“**.
     - Klikom se pauzira automatska petlja, kursor postaje `grab` / `grabbing`, a korisnik prevlačenjem mišem ili prstom (horizontalni drag) **glatko rotira 3D zub za punih 360°** (precizan pointer-scrubbing `video.currentTime` po kružnoj modulo skali `[0, duration)` + blagi 3D nagib stejdža po Y osi `perspective(1200px) rotateX(±6deg)`).
     - Ponovni klik (`„Nastavi automatsku rotaciju“`) vraća mirnu petlju. Dostupni su i tasteri levo/desno (`ArrowLeft`/`ArrowRight`) na fokusiranom stejdžu za pristupačnost tastaturom.
     - Pod `prefers-reduced-motion: reduce`: video ostaje pauziran, prikazuje se oštar `hero-tooth-poster.webp`, a interaktivni toggle je sakriven ili nudi diskretnu statičnu promenu ugla bez kontinualnog pokreta.

### 3.2 Plutajuće 3D-slojevite kartice oko Hero vizuala
Oko centralnog 3D stejdža na desktopu (`>= 1024px`) lebde **3 taktilne porcelansko-staklene kartice** (`rgba(255, 255, 255, 0.86)`, `backdrop-filter: blur(12px)`, `border: 1px solid rgba(223, 219, 208, 0.9)`, `box-shadow: var(--shadow-float)`), svaka na različitoj dubinskoj ravni sa blagim pointer parallax-om (`translate3d`, max `±10px` samo na desktop fine-pointer uređajima):
1. **Gore-levo:** Zlatna ikonica + **„Besplatan prvi pregled“** / *Konsultacije, RTG i plan terapije*
2. **Sredina-desno:** Petrol ikonica + **„Intervencije bez bola“** / *Smiren pristup bez straha od zubara*
3. **Dole-levo:** Šampanj ikonica + **„DemoLab Partner laboratorija“** / *Vrhunski materijali i precizna protetika*
*(Na mobilnom `< 1024px`: kartice se čisto slažu u kompaktan 1- ili 3-kolonski red ispod 3D vizuala, bez ikakvog preklapanja sa tekstom ili 3D zubom!)*

### 3.3 Taktilne 3D Perspective Kartice (`.card-3d`)
Primenjuju se na karticama 9 usluga, 3 načela rada i 3 iskustva pacijenata:
- `transform: perspective(1000px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)) translateY(var(--lift, 0px))`
- Maksimalan ugao nagiba: **`±5deg`** (suptilno i klinički otmeno, nikad agresivno).
- Specular odsjaj: pseudo-element `::after` sa `radial-gradient(320px circle at var(--mx, 50%) var(--my, 50%), rgba(197, 160, 89, 0.14), transparent 65%)` koji prati kursor po kartici.
- **Stroga zaštita:** Aktivno **isključivo** na `@media (hover: hover) and (pointer: fine)` i isključeno kada je `prefers-reduced-motion: reduce`. Resetuje se glatko (`transition: transform 320ms var(--ease-out-expo)`) na `pointerleave`.

---

## 4. Arhitektura stranica i sekcija (Wireframe redosled)

### `/` — Početna stranica (glavni konverzioni tok)

#### 0. Skip Link + Sticky Header (`<header class="site-header">`)
- **Skip-to-content link:** „Preskoči na sadržaj“ (vidljiv na `:focus-visible`).
- **Levo (Brand):** Vektorski inline SVG monogram `RD` u tankom šampanj-zlatnom okviru + naziv `NovaDent Studio` (podnaslov `dr Milan Kovačević (demo) • Novi Sad`). *Link na vrh stranice, NIKAD `<h1>`!*
- **Sredina (Desktop navigacija `>= 1024px`):** 5 čistih linkova: `Usluge` (`#usluge`), `Cenovnik` (`#cenovnik`), `O ordinaciji` (`#o-ordinaciji`), `Iskustva` (`#iskustva`), `Kontakt` (`#kontakt`).
- **Desno (Desktop):** Klikabilan telefon `060/000-0000` (`tel:+381600000000`) + primarno CTA dugme `Zakažite pregled` (`#zakazivanje`).
- **Mobilni meni (`< 1024px`):** Hamburger dugme (`aria-expanded`, `aria-controls="mobile-drawer"`, `min 44x44px`) koje otvara desni klizni drawer sa linkovima, radnim vremenom, telefonom i CTA dugmetom. Zatvara se na `Escape`, klik na backdrop ili klik na link; zaključava scroll pozadine.
- **Mobilna donja sticky CTA traka (`< 768px`, `.mobile-cta-bar`):** Fiksirana na dnu ekrana (`padding-bottom: env(safe-area-inset-bottom)`), 2 jasna dugmeta visine `>= 48px`:
  1. `Pozovite` (`tel:+381600000000`, bela/outline sa ikonicom slušalice)
  2. `Besplatan pregled` (`#zakazivanje`, tamni petrol `--color-primary`)

#### 1. Hero sekcija iznad pregiba (`#hero`)
- **Layout:** Asimetrični 2-kolonski grid (`1.08fr` tekst levo / `0.92fr` 3D stejdž desno) na desktopu; vertikalno na mobilnom (tekst + CTA-ovi odmah vidljivi na vrhu, 3D vizuel ispod).
- **Pozadina:** Čist `#F7F5F0` sa jednim jedva primetnim toplim studijskim radial oreolom iza 3D zuba (`radial-gradient(circle at 72% 46%, rgba(197, 160, 89, 0.13), transparent 58%)`) — bez šarenih gradijenata.
- **Leva kolona (Konverzioni blok):**
  - Eyebrow bedž: `BULEVAR PRIMERA 12 (DEMO), NOVI SAD • BESPLATAN PRVI PREGLED`
  - **Jedinstveni `<h1>` na stranici** *(direktno rešava audit manu #2 gde je `<h1>` bio `Radno vreme:`)*:
    **`Stomatološka ordinacija u Novom Sadu — intervencije bez bola`**
  - Podnaslov (`max-width: 54ch`, `1.125rem`, `--color-text-muted`):
    *„dr Milan Kovačević (demo) i ordinacija NovaDent Studio spajaju savremenu stomatologiju, najbolje materijale i topao odnos prema svakom pacijentu. Prvi pregled, analiza RTG snimaka i izrada plana terapije su potpuno besplatni.“*
  - **CTA red (2 dugmeta):**
    1. Primarni CTA: `Zakažite besplatan pregled` (`#zakazivanje`, solid `#0C2329`, hover `#0F5C58`)
    2. Sekundarni CTA: `Pozovite 060/000-0000` (`tel:+381600000000`, čist outline + ikonica telefona)
  - **Brza traka poverenja (3 mikro-činjenice ispod CTA):**
    - `Pon / Sre / Pet: 11–19h` • `Uto / Čet: 10–18h`
    - `Mogućnost zakazivanja i van radnog vremena na poziv`
    - `Bulevar Primera 12 (demo), Novi Sad` (link ka `#kontakt`)
- **Desna kolona (3D Stage):**
  - Centralni 3D porcelanski zub (`hero-tooth.webm` + `hero-tooth-poster.webp`) + suptilni zlatni kružni kompas/halo u pozadini + 3 plutajuće slojevite kartice + diskretno dugme `Interaktivni 3D pregled`.

#### 2. Besplatan prvi pregled, 3 načela rada & O ordinaciji (`#o-ordinaciji`)
- **Gornji istaknuti blok (Tamni Petrol `#0C2329` arhitektonski baner sa šampanj-zlatnim detaljima `#C5A059`):**
  - Naslov: **„Šta uključuje vaš besplatan prvi pregled?“**
  - 3 jasno numerisana koraka u redu:
    - `01` **Detaljne konsultacije** — razgovor o vašim željama, eventualnom strahu i stanju zuba, bez žurbe.
    - `02` **Analiza RTG snimaka** — precizna dijagnostika stanja zuba i potpornog tkiva.
    - `03` **Jasan plan terapije** — transparentan predlog rešenja, rokova i tačne cene pre početka rada.
- **Srednji deo — 3 verifikovana načela rada (3-kolonski `.card-3d` grid):**
  - `01` **Pacijenti kao bliski prijatelji** — *Naše pacijente tretiramo kao bliske prijatelje, u opuštenoj atmosferi u kojoj nestaje strah od stomatologa.*
  - `02` **Najnoviji tehnološki trendovi** — *Stalno praćenje i primena savremenih tehnoloških trendova u stomatologiji za brže i bezbolne zahvate.*
  - `03` **Najbolji materijali na tržištu** — *Koristimo proverene, vrhunske materijale za dugotrajnu estetiku i funkcionalnost svakog rada.*
- **Donji editorial blok — dr Milan Kovačević (demo) & Partnerstvo sa laboratorijom DemoLab Partner:**
  - 2 skladne kartice na `#FFFFFF`:
    - **dr Milan Kovačević (demo):** posvećen individualnom, bezbolnom pristupu i fleksibilnosti termina za pacijente iz Novog Sada, regiona i dijaspore. *(Napomena: bez lažne stock slike; čist monogram bedž dr NN dok klijent ne dostavi autentičan portret `MISSING_FROM_CLIENT`.)*
    - **Saradnja sa zubotehničkom laboratorijom DemoLab Partner:** uska svakodnevna saradnja omogućava preciznu izradu fiksnih i mobilnih protetskih radova i kratke rokove završetka terapije.

#### 3. Usluge (`#usluge`)
- **Zaglavlje sekcije:** Eyebrow `STOMATOLOŠKE USLUGE` + `<h2>Sveobuhvatna briga o zdravlju i estetici vaših zuba</h2>`.
- **Interaktivni filter čipovi (opciono brzo filtriranje bez gubitka SEO sadržaja u DOM-u):**
  - `Sve usluge (9)` | `Protetika i tehnika (3)` | `Estetika i ortodoncija (2)` | `Lečenje i preventiva (4)`
- **3-kolonski grid (`.card-3d`) svih 9 verifikovanih usluga:**
  1. **Fiksna protetika** — *Keramičke i cirkonijum krunice i mostovi za prirodan izgled i čvrstoću zagrižaja.* (`Protetika i tehnika`)
  2. **Mobilna protetika** — *Totalne, parcijalne akrilatne i savitljive vironit/Thermosense proteze.* (`Protetika i tehnika`)
  3. **Zubna tehnika** — *Precizna izrada protetskih radova u uskoj saradnji sa laboratorijom DemoLab Partner.* (`Protetika i tehnika`)
  4. **Oralna hirurgija** — *Bezbolni oralnohirurški zahvati uz savremenu anesteziju i brigu o brzom oporavku.* (`Lečenje i preventiva`)
  5. **Ortodoncija** — *Mobilni i fiksni ortodontski aparati za pravilan položaj zuba kod dece i odraslih.* (`Estetika i ortodoncija`)
  6. **Parodontologija** — *Lečenje desni, uklanjanje kamenca i obrada parodontalnih džepova za očuvanje zuba.* (`Lečenje i preventiva`)
  7. **Dečja stomatologija** — *Strpljiv, nežan pristup najmlađima za stvaranje zdravih navika bez straha.* (`Lečenje i preventiva`)
  8. **Izbeljivanje zuba** — *Lasersko, ordinacijsko i kućno beljenje splintovima za blistav, prirodno beo osmeh.* (`Estetika i ortodoncija`)
  9. **Endodoncija** — *Temeljno i bezbolno lečenje zubnih kanala radi očuvanja prirodnog zuba.* (`Lečenje i preventiva`)
- **Konverzioni detalj:** Svaka kartica ima suptilan link `Zakažite konsultaciju →` sa atributom `data-select-service="<Naziv usluge>"` koji skroluje do `#zakazivanje` i automatski bira tu uslugu u formi!

#### 4. Interaktivni Cenovnik (`#cenovnik`)
- **Zaglavlje:** Eyebrow `TRANSPARENTNE CENE` + `<h2>Cenovnik stomatoloških usluga</h2>` + istaknut bedž: `Prvi pregled je besplatan`.
- **Tab navigacija (`role="tablist"`, `aria-label="Kategorije cenovnika"`):**
  - 5 verifikovanih kategorija + opcija `Sve kategorije`:
    1. `Plombe i lečenje` *(aktivna po defaultu ili `Beljenje zuba`? Preporuka: `Plombe i lečenje` kao prvi tab, plus brza oznaka `Akcija` na tabu `Beljenje zuba` i `Fasete i krunice`!)*
    2. `Higijena i dijagnostika`
    3. `Beljenje zuba` *(sa suptilnim `Akcija` indikatorom)*
    4. `Fasete i krunice` *(sa suptilnim `Akcija` indikatorom)*
    5. `Proteze`
- **Prikaz stavki u panelu (`role="tabpanel"`):**
  - Čista, vazdušasta tabela/lista na `#FFFFFF` kartici sa `1px` `--color-border` linijama.
  - Levo: tačan naziv usluge. Desno: cena u evrima (`tabular-nums`, `font-weight: 700`, `--color-text`); gde postoji promotivna cena, pored nje je precrtana redovna cena (`<s>240 €</s>`, `--color-text-muted`) i WCAG-bezbedna oznaka `Akcijska cena` (`--color-accent-text` na `--color-accent-soft`).
  - **Svih 19 verifikovanih stavki** iz `brief.md`:
    - *Plombe i lečenje:* Kompozitni ispun (bela plomba) `od 30 €`, Kompozitni ispun MOD `35 €`, Kompozitna nadogradnja `38 €`, Aplikacija leka `17 €`.
    - *Higijena i dijagnostika:* Uklanjanje zubnog kamenca i poliranje `25 €`, Peskiranje zuba `13 €`, Obrada parodontalnog džepa `13 €`, RTG snimak jednog zuba `8 €`.
    - *Beljenje zuba:* Lasersko beljenje `125 €` *(redovna 240 €)*, Ordinacijsko beljenje `125 €` *(redovna 240 €)*, Kućno beljenje splintovima `125 €` *(redovna 240 €)*.
    - *Fasete i krunice:* Kompozitne fasete `52 €`, Metalokeramička kruna `od 115 €` *(redovna 125 €)*, Cirkonijum (bezmetalna) keramička kruna `od 220 €` *(redovna 240 €)*, Livena nadogradnja `25 €`, Fiberglas nadogradnja `50 €` *(redovna 60 €)*.
    - *Proteze:* Totalna proteza `300 €`, Parcijalna akrilatna proteza `330 €`, Beli vironit / Thermosense savitljiva proteza `425 €`.
- **Obavezna napomena ispod tabele:**
  *„Cene su izražene u evrima (€); plaćanje se vrši isključivo u dinarskoj protivvrednosti. Za tačan plan terapije i ponudu zakažite besplatan prvi pregled.“*

#### 5. Iskustva pacijenata (`#iskustva`)
- **Zaglavlje:** Eyebrow `REČI NAŠIH PACIJENATA` + `<h2>Poverenje pacijenata iz Novog Sada, regiona i dijaspore</h2>`.
- **3-kolonski `.card-3d` grid (isključivo 3 verifikovane recenzije iz `brief.md`, bez izmišljenih zvezdica ili dodatnih komentara):**
  1. **Anita** — `Osijek • Menadžer` — tačan verifikovan citat.
  2. **Jovan** — `Novi Sad • Programer` — tačan verifikovan citat.
  3. **Aleksandar** — `Minhen • Prodavac` — tačan verifikovan citat.
- Vizuelni detalj: veliki diskretni serif navodnik (`“`) u šampanj-zlatnoj boji (`--color-accent`), monogram avatar sa inicijalom (`A`, `J`, `A`) na `--color-surface-alt` podlozi.

#### 6. Online zakazivanje, Kontakt i Lokacija (`#zakazivanje` / `#kontakt`)
- **2-kolonski split (`1.15fr` forma levo / `0.85fr` lokacija i kontakt desno):**
- **Leva kolona — Kartica sa 2 taba (povezana na FastAPI backend iz `architecture.md`):**
  - **Tab 1 (Podrazumevani): `Zakažite besplatan pregled`** → `POST /api/appointments`
    - Polja (tačni `name` / JSON ključevi po `architecture.md`):
      - `full_name` (Ime i prezime *, `text`, autocomplete `name`)
      - `phone` (Broj telefona *, `tel`, autocomplete `tel`, placeholder `npr. 063 123 456`)
      - `email` (Email adresa — opciono, `email`, autocomplete `email`)
      - `service` (Željena usluga *, `<select>`: `Besplatan prvi pregled` kao default + svih 9 usluga + `Drugo / Konsultacija`)
      - `preferred_day` (Željeni dan — opciono, `<select>`: `Bilo koji radni dan`, `Ponedeljak`, `Utorak`, `Sreda`, `Četvrtak`, `Petak`, `Van radnog vremena (na poziv)`)
      - `preferred_time` (Željeno vreme — opciono, `<select>`: `Bilo koje vreme`, `Pre podne (10:00–14:00)`, `Posle podne (14:00–19:00)`)
      - `message` (Napomena ili pitanje — opciono, `<textarea>`, rows 3)
      - `consent` (Checkbox *, „Saglasan/na sam da ordinacija NovaDent Studio obradi unete podatke radi zakazivanja termina u skladu sa [Politikom privatnosti](/politika-privatnosti).“)
      - `website` (Honeypot polje: vizuelno skriveno van ekrana `position: absolute; left: -9999px`, `tabindex="-1"`, `autocomplete="off"`, `aria-hidden="true"`).
    - Submit dugme: `Pošaljite zahtev za termin`
  - **Tab 2: `Pošaljite opšte pitanje`** → `POST /api/contact`
    - Polja: `full_name` (*), `email` (*), `phone` (opciono), `message` (*), `consent` (*), skriveni honeypot `website`.
    - Submit dugme: `Pošaljite poruku`
- **Desna kolona — Kontakt kartica, Radno vreme i Google Mapa (`#kontakt`):**
  - **Adresa:** `Bulevar Primera 12 (demo), 21000 Novi Sad`
  - **Brzi kontakt dugmići (tap target `>= 44px`):**
    - Telefon: `060/000-0000` (`tel:+381600000000`)
    - WhatsApp: `WhatsApp poruka` (`https://wa.me/381600000000`, `target="_blank" rel="noopener noreferrer"`)
    - Viber: `Viber poruka` (`viber://chat?number=%2B381600000000`)
    - Email: `kontakt@novadent-demo.example` (`mailto:kontakt@novadent-demo.example`)
  - **Radno vreme (čista tabela sa `tabular-nums`):**
    - Ponedeljak, Sreda, Petak: `11:00 – 19:00`
    - Utorak, Četvrtak: `10:00 – 18:00`
    - Subota i Nedelja: `Ne radimo`
    - Istaknuta napomena: *„Mogućnost zakazivanja i van radnog vremena na poziv.“*
  - **Google Mapa:** Zaobljeni okvir (`border-radius: var(--radius-md)`, `overflow: hidden`, `aspect-ratio: 16 / 10`) sa `iframe` (`loading="lazy"`, `referrerpolicy="no-referrer-when-downgrade"`, `src="https://www.google.com/maps?q=Novi+Sad,+Serbia&output=embed"`, `title="Mapa lokacije: Stomatološka ordinacija NovaDent Studio, Bulevar Primera 12 (demo), Novi Sad"`) + direktan link `Prikaži rutu u Google Mapama →`.

#### 7. Moderan Footer (`<footer class="site-footer">`)
- **Pozadina:** `--color-surface-dark` (`#0C2329`), tekst `--color-text-on-dark` (`#F7F5F0`), akcenti `--color-accent` (`#C5A059`).
- **3 kolone na desktopu (1 na mobilnom):**
  1. Monogram `RD` + **Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo)**, kratak opis (bezbolna stomatologija i saradnja sa DemoLab Partner laboratorijom u Novom Sadu).
  2. **Brzi linkovi:** Usluge, Cenovnik, O ordinaciji, Iskustva, Zakazivanje, [Politika privatnosti](/politika-privatnosti).
  3. **Kontakt i radno vreme:** Bulevar Primera 12 (demo), 21000 Novi Sad, `060/000-0000`, `kontakt@novadent-demo.example`, radno vreme.
- **Donja linija (rešava audit manu #3 — zastareli `© 2012-2022`):**
  `© <span data-current-year>2026</span> Stomatološka ordinacija NovaDent Studio — dr Milan Kovačević (demo). Sva prava zadržana.` *(JS ažurira sa `new Date().getFullYear()`).* Bez lažnih linkova na društvene mreže (`MISSING_FROM_CLIENT`).

---

### `/politika-privatnosti` — Politika privatnosti (`static/politika-privatnosti.html`)
- Deli identičan `tokens.css`, `styles.css`, Header i Footer.
- Sadržaj centriran u čitljivoj koloni (`max-width: 760px`), jasni podnaslovi (`h1` „Politika privatnosti“, `h2` „Koje podatke prikupljamo“, „Svrha obrade“, „Čuvanje i bezbednost podataka“, „Vaša prava i kontakt za brisanje“ sa klikabilnim `kontakt@novadent-demo.example` i `+381 60 000 0000`), uz diskretno naznačenu napomenu gde se po potvrdi klijenta dodaju puni matični podaci ordinacije (PIB/MB).
- Dugme za povratak: `← Nazad na početnu stranicu`.

---

## 5. Komponente i stanja (States)

| Komponenta | Default | Hover | Active | Focus-Visible | Disabled / Loading / Error / Success |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Button** | `#0C2329` bg, `#FFFFFF` text, `radius-pill`, `min-height: 48px` | `#0F5C58` bg, `translateY(-1px)`, `--shadow-md` | `translateY(0)` | `outline: none; box-shadow: var(--focus-ring)` | `opacity: 0.65; cursor: not-allowed`; u `loading` prikazuje čist CSS spinner + tekst `Šaljemo...` |
| **Secondary Button** | Transparent bg, `1.5px solid #0C2329`, `#0C2329` text | `#EFECE4` bg, `#0F5C58` border & text | `scale(0.99)` | `var(--focus-ring)` | `opacity: 0.55` |
| **Nav / Text Link** | `#0C2329` (nav) / `#0F5C58` (inline) | `#0F5C58` + suptilna šampanj donja linija (`scaleX(0->1)`) | `#0C2329` | `var(--focus-ring)`, `border-radius: 6px` | — |
| **Tabs (Cenovnik / Forma)** | `#EFECE4` track, `#485E63` text | `#0C2329` text | — | `var(--focus-ring)` | Aktivni tab: `#0C2329` bg + `#FFFFFF` text (`aria-selected="true"`) |
| **Input / Select / Textarea** | `#FFFFFF` bg, `1px solid #C7C1B2`, `min-height: 48px`, `16px` font (bez iOS zooma!) | `#0C2329` border | — | `border-color: #0F5C58; box-shadow: var(--focus-ring)` | **Error:** `border-color: #B42318`, crvena poruka ispod polja povezana sa `aria-describedby` i `aria-invalid="true"`. |
| **Form Status Banner** | Skriven dok nema odgovora | — | — | `role="status"` / `aria-live="polite"` | **Success:** `#ECFDF3` bg, `#116530` tekst/border + prikaz `booking_id` / `inquiry_id`. **Error:** `#FEF3F2` bg, `#B42318` tekst/border + direktan telefon za pomoć. |
| **Mobile Drawer** | `translateX(100%)`, `visibility: hidden` | — | Otvoren: `translateX(0)`, `visibility: visible` | Focus trap / vraća fokus na dugme pri zatvaranju | Zatvara se na `Escape`, klik na backdrop, klik na link; zaključava `overflow: hidden` na `body`. |

---

## 6. Motion Spec (Funkcionalni pokret i budžet)

> **Zlatno pravilo:** Animiramo isključivo `transform` i `opacity`. Nikada ne blokiramo LCP (Hero `<h1>`, CTA i `hero-tooth-poster.webp` su vidljivi odmah na prvom iscrtavanju bez `opacity: 0` inicijalnog stanja!). Obavezno ugraditi globalno `@media (prefers-reduced-motion: reduce)` pravilo.

| Element | Trigger | Efekat (`transform`/`opacity`) | Trajanje / Easing | Reduced Motion pravilo |
| :--- | :--- | :--- | :--- | :--- |
| **Hero tekst & poster** | Initial Paint | **Odmah vidljiv** (`opacity: 1` po defaultu — nula LCP blokade); samo blag CSS micro-lift (`translateY(8px -> 0)`) na sekundarnim bedževima | `380ms var(--ease-out-expo)` | Bez animacije |
| **3D Blender Zub (`hero-tooth.webm`)** | Load / Loop | Kontinualna 360° rotacija + suprotna orbita 2 zlatna prstena (`3.0s` petlja) | `3000ms linear infinite` | Video skriven/pauziran; prikazuje se statičan `hero-tooth-poster.webp` |
| **Interaktivni 3D Orbit** | Toggle + Pointer Drag / Arrow keys | Scrubbing `video.currentTime` (360° rotacija) + blag 3D tilt stejdža (`±6deg`) | Direktno praćenje (`rAF`) | Isključen / statičan prikaz |
| **Hero plutajuće 3D kartice** | Desktop Pointer Move (`>= 1024px`) | Blagi slojeviti depth parallax (`translate3d` max `±6px / ±10px`) | `rAF` lerp (`0.08`) | Statična pozicija (`transform: none`) |
| **3D Perspective kartice (`.card-3d`)** | Hover / Pointer Move (samo desktop fine pointer) | `perspective(1000px) rotateX/Y` max `±5deg` + pomeranje šampanj specular odsjaja | `160ms ease-out` ulaz, `320ms` reset | Isključeno (`transform: none`) |
| **Sekcije ispod pregiba** | Scroll (`IntersectionObserver`, threshold `0.12`) | Suptilan fade + `translateY(16px -> 0)` (`once: true`); progresivno preko `.js-reveal` klase koju JS dodaje tek ako je dostupan | `520ms var(--ease-out-expo)` | Odmah vidljivo (`opacity: 1; transform: none`) |
| **Cenovnik & Forma tabovi** | Click / Arrow Keys | Glatka zamena panela (`opacity 0.6 -> 1`, `translateY(6px -> 0)`) | `220ms var(--ease-out-expo)` | Trenutna promena bez pokreta |
| **Header na skrolu** | Scroll `> 24px` | Pojava suptilne donje linije i `--shadow-sm` | `200ms ease` | Trenutno |
| **Mobile Drawer** | Click | `translateX(100% -> 0)` + backdrop fade | `260ms var(--ease-out-expo)` | Trenutno otvaranje |

---

## 7. Medijski zahtevi i Asset Checklist (Verifikovani fajlovi)

### 3D Blender & Web Mediji (`static/media/`)
| Fajl | Putanja za frontend | Dimenzije / Format / Verifikovana veličina | Namena |
| :--- | :--- | :--- | :--- |
| `hero-tooth.webm` | `/static/media/hero-tooth.webm` | `768x768`, `30fps`, `3.0s`, `VP9` (`yuva420p`, `alpha_mode=1`), **`304.19 KB`** (`311,488 B`) | Glavni transparentni 3D loop u Hero sekciji |
| `hero-tooth-poster.webp` | `/static/media/hero-tooth-poster.webp` | `768x768`, `WebP` (RGBA alpha), **`28.75 KB`** (`29,444 B`) | Instant LCP poster + `prefers-reduced-motion` fallback (`loading="eager" fetchpriority="high"`) |
| `hero-tooth.glb` | `/static/media/hero-tooth.glb` | Draco-kompresovani `GLB`, **`127.07 KB`** (`130,120 B`) | Optimizovani 3D model (arhiva / progresivno WebGL unapređenje) |
| `favicon.svg` | `/static/favicon.svg` | Vektorski `SVG` (`32x32` viewBox) | Monogram `RD` u `#0C2329` i `#C5A059` |
| `og-image.svg` / `og-image.webp` | `/static/media/og-image.webp` | `1200x630` | Open Graph društvena kartica za deljenje linka |

*(Svi radni Blender fajlovi, `.blend` i PNG sekvenca nalaze se isključivo na `D:\BlenderWebProjects\royal-dental-novi-sad\` radi odvajanja velikih radnih fajlova od web repozitorijuma.)*

### Pravila pristupačnosti i performansi za slike/ikonice
- Svi `<img>` i `<video>` elementi imaju eksplicitne `width` i `height` atribute radi `CLS = 0`.
- Sve UI ikonice (usluge, telefon, WhatsApp, Viber, sat, lokacija, strelice) realizovati kao čiste inline monoline SVG ikonice (`stroke="currentColor"`, `stroke-width="1.6"`, `aria-hidden="true"`).
- Nema eksternih JS biblioteka ni neproverenih third-party slika; jedine eksterne veze su Google Fonts (`fonts.googleapis.com` / `fonts.gstatic.com`) i lazy-loaded Google Maps iframe (`www.google.com/maps`).
- Obavezan SEO paket u `<head>`:
  - `<title>Stomatološka ordinacija NovaDent Studio Novi Sad — dr Milan Kovačević (demo) | Besplatan prvi pregled</title>`
  - `<meta name="description" content="Stomatološka ordinacija NovaDent Studio u Novom Sadu (Bulevar Primera 12 (demo)) — dr Milan Kovačević (demo). Bezbolne intervencije, transparentan cenovnik i besplatan prvi pregled. Pozovite 060/000-0000.">` *(188 znakova — skratiti na 154 znaka u HTML-u: „Stomatološka ordinacija NovaDent Studio Novi Sad — dr Milan Kovačević (demo). Bezbolne intervencije, jasan cenovnik i besplatan prvi pregled. Zakažite: 060/000-0000.“)*
  - Open Graph tagovi (`og:title`, `og:description`, `og:type`, `og:url`, `og:locale="sr_RS"`), canonical link, i kompletan `Schema.org` `Dentist` JSON-LD (naziv, adresa `Bulevar Primera 12 (demo), 21000 Novi Sad`, telefon `+381 60 000 0000`, email, tačno radno vreme).
