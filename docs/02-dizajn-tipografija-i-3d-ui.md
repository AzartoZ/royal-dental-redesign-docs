# 02 — Dizajn Sistem, Srpska Tipografija i Blender 3D UI

Ovaj dokument opisuje vizuelnu arhitekturu novog sajta **NovaDent Studio — dr Milan Kovačević (demo)**, definisanu u [`02-dizajn-sistem.md`](./specs/02-dizajn-sistem.md) i implementiranu u `static/css/tokens.css`, `static/css/styles.css` i `static/js/motion-3d.js`.

---

## 1. Estetski pravac: Evropski klinički atelje

Većina lokalnih medicinskih sajtova pada u jednu od dve zamke: zastareli hladni bolnički izgled iz 2010-ih ili generički šablon sa ljubičasto-cijan gradijentima i neautentičnim stock fotografijama.

Za **NovaDent Studio** postavljena su **3 ključna prideva**:
- **Klinički besprekoran** — visoka čitljivost, hirurški čist grid i jasna hijerarhija informacija.
- **Topao** — pozadina boje toplog alabastera/porcelana (`#F7F5F0`) umesto sterilne bolničke plave, u skladu sa prvim načelom ordinacije (*„Naše pacijente tretiramo kao bliske prijatelje“*).
- **Diskretno luksuzan** — suptilni šampanj-zlatni detalji (`Royal Champagne Gold`) koji opravdavaju samo ime *NovaDent Studio* bez vizuelnog kiča.

---

## 2. Paleta boja i WCAG 2.1 AA/AAA verifikacija kontrasta

Svaki par boje teksta i pozadine matematički je proveren na kontrast (minimum `4.5:1` za običan tekst):

| CSS Token | Hex vrednost | Uloga u sistemu | Izmereni kontrast | WCAG Nivo |
| :--- | :---: | :--- | :---: | :---: |
| `--color-bg` | `#F7F5F0` | Glavna topla porcelan/alabaster pozadina | — | — |
| `--color-surface` | `#FFFFFF` | Čisto bele kartice usluga, cenovnika i formi | — | — |
| `--color-surface-subtle` | `#EFECE4` | Sekundarne površine, tab trake i blagi paneli | — | — |
| `--color-text` | `#0C2329` | Primarni duboki petrol ink tekst i naslovi | **`14.96 : 1`** (na `#F7F5F0`) | **AAA** |
| `--color-text-muted` | `#485E63` | Opisi, meta podaci i sekundarni tekst | **`6.31 : 1`** (na `#F7F5F0`) | **AA** |
| `--color-primary` | `#0F5C58` | Glavna CTA dugmad, aktivni linkovi i fokus | **`7.16 : 1`** (sa `#FFFFFF`) | **AAA** |
| `--color-accent-gold` | `#C5A059` | **Samo dekorativno** na svetlom (ivice, ikone, 3D prstenovi) ili tekst na tamnom `#0C2329` | **`6.63 : 1`** (na `#0C2329`) | **AA** |
| `--color-accent-text` | `#7D5E20` | Tamna zlatno-bronzana za eyebrow natpise i bedževe na svetloj pozadini | **`5.52 : 1`** (na `#F7F5F0`) | **AA** |
| `--color-error` / `--color-success` | `#B42318` / `#136C3E` | Poruke validacije forme i potvrde zakazivanja | **`>= 5.8 : 1`** | **AA** |

> [!TIP]
> Razdvajanjem dekorativne zlatne (`#C5A059`) od tekstualne tamne bronze (`#7D5E20`) izbegnuta je najčešća greška luksuznih sajtova — nečitljiv žuto-zlatni tekst na beloj podlozi.

---

## 3. Srpska `latin-ext` tipografija

Za srpsko tržište (`<html lang="sr">`) kritično je da izabrani fontovi imaju nativno nacrtana sva dijakritička slova (**`č ć ž š đ Č Ć Ž Š Đ`**), kako pregledač ne bi pojedinačna slova zamenjivao sistemskim fallback fontom.

- **Display / Editorial naslovi (`--font-heading`):** **`Fraunces`** (`400..600`, uključen i `italic 400` za tople naglaske u naslovima). Daje prepoznatljiv karakter evropske privatne klinike.
- **UI, telo teksta i cenovnik (`--font-body`):** **`Plus Jakarta Sans`** (`400, 500, 600, 700`). Izuzetno čitljiv na malim mobilnim ekranima, uz aktiviran `font-variant-numeric: tabular-nums` u cenovniku i radnom vremenu kako bi sve cifre i cene u evrima stajale u savršenoj vertikali.
- **Fluidna skala (`clamp`):**
  - `H1`: `clamp(2.15rem, 4.4vw, 3.65rem)` (`line-height: 1.12`)
  - `H2`: `clamp(1.65rem, 3.1vw, 2.55rem)` (`line-height: 1.18`)
  - `H3`: `clamp(1.18rem, 1.9vw, 1.45rem)` (`line-height: 1.28`)
  - `Body`: `1rem` (`16px` minimum na svim ekranima, `line-height: 1.65`)

---

## 4. Blender 5.3.1 → Web 3D Produkcijski Pipeline

Umesto teških WebGL/Three.js biblioteka sa eksternih CDN-ova koje usporavaju mobilne telefone, troše bateriju i komplikuju `Content-Security-Policy`, primenjen je **Web 3D Alpha Video + Pointer-Scrub** pristup.

<p align="center">
  <img src="../assets/hero-tooth-poster.png" alt="Renderovani 3D model porcelanskog zuba u Blenderu 5.3.1" width="300" />
</p>

### Koraci 3D produkcije
1. **Proceduralno modelovanje u Blenderu 5.3.1 (`build_royal_tooth.py`):**
   - Izvršeno headless komandom:  
     `blender.exe --background --python "D:\BlenderWebProjects\royal-dental-novi-sad\build_royal_tooth.py"`
   - Modelovana je anatomska porcelanska krunica sa 4 glatke kvržice i 2 korena (`Subdivision Surface` + `Smooth Shading`), sa finim keramičkim materijalom (visok specular/coat sjaj, topla porcelanska baza).
   - Oko zuba su postavljena **2 koso nagnuta brušena šampanj-zlatna orbitalna prstena** sa mikro-sferama.
   - Postavljeno je studijsko 3-point + rim osvetljenje sa `film_transparent = True` (100% providna `RGBA` pozadina).
2. **Iterativna vizuelna kontrola (3 ciklusa):**
   - Pre finalne animacije renderovan je pojedinačni test frejm, vizuelno pregledan, doterane su proporcije kvržica/korenova i nagib prstenova kako objekat nikad ne bi bio isečen pri 360° rotaciji, pa je tek onda izrenderovano svih **90 frejmova** (`768×768`, `30fps`, trajanje `3.00s`).
3. **Web enkodovanje pomoću `ffmpeg 9.1`:**
   - **Providni 3D video (`hero-tooth.webm` — `304.19 KB`):**
     ```powershell
     ffmpeg -y -framerate 30 -i "frames/frame_%04d.png" -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 30 -auto-alt-ref 0 "hero-tooth.webm"
     ```
     Verifikovano preko `ffprobe`: **`pix_fmt=yuva420p`**, **`alpha_mode=1`**.
   - **Instant LCP Poster & Reduced-Motion fallback (`hero-tooth-poster.webp` — `28.75 KB`):** Očuvan alpha kanal za trenutan prikaz pre učitavanja videa (`< 30 KB`).
   - **3D arhivski/WebGL model (`hero-tooth.glb` — `127.07 KB`):** Eksportovan sa Draco mesh kompresijom.

---

## 5. Interaktivni 3D UI u Frontendu (`motion-3d.js`)

Sajt kombinuje 3 sloja suptilne 3D dubine bez ugrožavanja performansi:

1. **Interaktivni 360° 3D Stage u Hero sekciji:**
   - Po učitavanju prikazuje se instant `WebP` poster (`28.75 KB`), a zatim kreće glatka, tiha 360° petlja (`hero-tooth.webm`).
   - **Progresivna kontrola (`QA-03` verifikovana):** Tek kada video okine `canplay`/`loadedmetadata` sa validnim trajanjem (`duration > 0`), pojavljuje se dugme **„Interaktivni 3D pregled“**.
   - Kada korisnik uključi interaktivni režim, može prevlačenjem miša ili prsta levo-desno (ili strelicama na tastaturi `ArrowLeft` / `ArrowRight`) **ručno da rotira 3D zub za punih `0°–359°`** uz real-time CSS 3D nagib stejdža i prikaz trenutnog ugla.
2. **Plutajuće 3D-slojevite kartice (Floating Badges):**
   - Oko 3D modela lebde 3 informativna klinička bedža (*„Besplatan prvi pregled“*, *„Intervencije bez bola“*, *„DemoLab Partner laboratorija“*) sa blagim prostornim parallax pomakom na desktop ekranima.
3. **Taktilne `.card-3d` kartice usluga i načela:**
   - Na uređajima sa preciznim kursorom (`(hover: hover) and (pointer: fine)`), kartice imaju `perspective(1000px)` sa maksimalnim nagibom od `±5deg` i blagim šampanj-zlatnim odsjajem koji prati kursor.

### Stroga zaštita pristupačnosti (`prefers-reduced-motion: reduce`)
- Nijedan element iznad pregiba nikad nema blokirajući `opacity: 0` (LCP tekst je uvek odmah čitljiv čak i ako je JS isključen).
- Ako korisnik u operativnom sistemu ima uključeno *smanjeno kretanje* (`prefers-reduced-motion: reduce`), automatski se isključuju: autoplay 3D videa (prikazuje se oštar statični `WebP` poster), 3D tilt kartica, parallax i scroll animacije.
