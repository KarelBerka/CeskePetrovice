# Inventář nových archivních zdrojů 2026 a TužkaOCR předzpracování (České Petrovice)

> **Epistemický status dokumentu:** `[inv]` (katalogizace a technický přehled), odkazy na přepisy v `pracovni/tuzka_ocr/` mají status **`[ocr-draft / TužkaOCR]`** (hrubý strojový přepis) nebo **`[ed]`** (opravená textová vrstva tištěných edic). Žádný strojový výstup nesmí být zapsán do veřejných dat webu jako `[doc]` bez vizuálního ověření originálního snímku!

---

## 1. Souhrnný inventář složky `zdroje/Historie Petrovice 2026`

Inventarizace spuštěná skriptem [tuzka_ocr_pipeline.py](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/tools/tuzka_ocr_pipeline.py) (`manifest_inventory.json`) zaznamenala celkem **6 045 souborů (12,307 GB)**:
- Přípony: `.jpg`/`.JPG` (`5 964`), `.heic` (`65`), `.pdf` (`14`), `.docx` (`1`), `.tif` (`1`).

| Složka / soubor v `Historie Petrovice 2026` | Soubory | Velikost | Charakter & stav v repozitáři | Priorita / Zpracování |
|---|---:|---:|---|---|
| `České Petrovice - originál Německá kronika` | 164 JPG | 343,74 MB | Německá obecní pamětní kniha (`001–006` tisk/fraktura, `007–164` kurent) | **Tier 1 — HOTOVO** (`nemecka-kronika`) |
| `České Petrovice - Farní konika` *(překlep v názvu)* | 221 JPG | 422,86 MB | Farní kronika České Petrovice (německý kurent, od 18. stol.) | **Tier 1 — HOTOVO** (`farni-kronika`) |
| `Národní archív` | 86 JPG, 1 TIF, 4 PDF, 1 DOCX | 601,29 MB | Desky zemské (`DZV`), odhad škod Žampach 1540, rejstříky `DOCX`; 4 PDF = moderní průvodní dopisy (GDPR přeskočeny) | **Tier 1 — HOTOVO** (`docs_extracted` + `narodni-archiv`) |
| `Archiv Kutná Hora- Mincmistr Jan z Potštejna na Žampachu` | 65 HEIC, 8 JPG | 202,93 MB | SOkA Kutná Hora — žaloby horníků 1513, odpověď krále Vladislava II., regesta | **Tier 1 — HOTOVO** (`kutna-hora`) |
| `Německé recepty České Petrovice` | 108 JPG | 70,85 MB | Rukopisná sbírka německých receptů (kurent) | **Tier 1 — HOTOVO** (`recepty`) |
| `Freie Schul-Zeitung.pdf` | 1 PDF (17 str.) | 12,54 MB | Sken tisku NDK (`p. 1` textová vrstva, `p. 2–17` sken) | **Tier 1 — HOTOVO** (`docs_extracted`) |
| `AP_VS_Kysperk_23-11-2026` (`0531_1..4*.pdf`) | 4 PDF (1 279 str.) | 143,45 MB | Inventář velkostatku Kyšperk NAD 352; **jen zápatí v textové vrstvě**, kompletně převedeno v 220 DPI (`1 063 815` zn.) | **Tier 3 — HOTOVO** (`velkostatek-kysperk`) |
| `Sčítací operát - České Petrovice` (PDF tisky) | 4 PDF (2 179 str.) | — | Palacký 1848 (614 str. text), Soupis 1651 (1 541 str., Windows-1250 text + sken), Příruční kniha 1850 (16 str.), Schematismus 1893 (8 str.) | **Tier 1 — HOTOVO** (`docs_extracted` + `soupis_1651`) |
| `Sčítací operát - České Petrovice` (snímky `S.O.`) | 1 950 JPG | 3 541,66 MB *(vč. PDF)* | **Hotovo v repo:** `1910` (19 JPG), `1921` (286 JPG). **Nové OCR (`1 645` sn.):** `1869` (`437/437`), `1880` (`424/424`), `1890` (`431/431`), `1900` (`353/353`) | **Tier 2 — HOTOVO** (`scitani-1869..1900`) |
| `Zámrsk archív/Pozemkové knihy` | 509 JPG | 656,48 MB | Pozemkové knihy České Petrovice ze SOkA/SOA Zámrsk (`1594–1736+`); snímky otočené o 90°, vyřešeno přes ASCII staging + `--orientation auto` | **Tier 2 — HOTOVO** (`zamrsk-pozemkove`) |
| `Matriky - České Petrovice` | 2 895 JPG | 6 586,10 MB | **6 složek již v repo** (`950` skenů). **13 složek nových (`1 945` skenů):** všech `13/13` svazků kompletně indexováno (`6,58 mil.` znaků, `1 175` stran s výskytem *Petrovice/Petersdorf*) pod `matriky-nove/<svazek>` | **Tier 3 — HOTOVO** (`matriky-nove`, `13/13` svazků) |
| `Fotky České Petrovice a okolí - první polovina 20 století` | 22 JPG | 17,58 MB | Dobové fotografie (vč. hasičů 1914); pro přímý vizuální popis multimodálním modelem | **Nevhodné pro OCR** (vizuální) |
| `Doleček - mapa České Petrovice 1931.pdf` + `.jpg` | 1 PDF + 1 JPG | 2,57 MB | Mapové podklady a čísla popisná | **Kartografie** (QGIS / vizuální inspekce) |

---

## 2. TužkaOCR `v1.14.0` — Technické poznatky a naměřený výkon

Instalace provedena přes `uv tool` (Python 3.13, ONNX CPU inference na 8 jádrech; vestavěné domény `default` [= `print`], `kramarky`, `handwritten`).

### Kritická technická zjištění na Windows
1. **Bug diakritiky u `--orientation auto` (`cv2.imread`):** Volání `tuzkaocr ... --orientation auto` na souborech v cestách obsahujících českou diakritiku (např. `Zámrsk archív\Pozemkové knihy\IMG_0159.JPG`) selhává v `decode_gray_image_path()` na C++ chybě `cv::findDecoder imread_`. Skript `tools/tuzka_ocr_pipeline.py` tento problém obchází dočasným kopírováním/konverzí do čistě ASCII cesty `pracovni/tuzka_ocr/_staging/`.
2. **Rotace 90° u `Zámrsk Pozemkové knihy`:** Ruční kontrola `IMG_0158.JPG` a `IMG_0159.JPG` ukázala snímky otočené o 90° proti směru hodinových ručiček. Bez `--orientation auto` OCR dalo pouze zlomky znaků; se stagingem do ASCII cesty a `--orientation auto` přečetl skript `IMG_0159.JPG` za `4,1 s` (`1 845` znaků čisté češtiny z let 1594–1615: *„Wes Petrowicze Czeske / Jira wopnar / Valentin Pögl“*).
3. **Klíčové rozlišení PDF textové vrstvy (`0531_1–4`, `Freie Schul-Zeitung`, `Soupis 1651`):**
   - `0531_1..4_Velkostatek Kyšperk.pdf` (`1 279` str.) obsahují ve strojovém textu **pouze zápatí** (`SOA v Zámrsku... X/Y`, průměr `121,7–169,7` zn./str.), samotné inventární tabulky jsou skenované obrazy.
   - `Freie Schul-Zeitung.pdf`, `Příruční kniha 1850.pdf` a `Schematismus 1893.pdf` mají v textové vrstvě pouze stranu 1 (metadatovou doložku NDK); strany `2..N` převedl pipeline v 300 DPI přes TužkaOCR (`--domain default`).
   - `Soupis poddaných podle víry 1651.pdf` (`1 541` str.) má textovou vrstvu zakódovanou jako Windows-1250 interpretované coby Latin-1 (`Jiøík Èapek` -> opraveno přes `fix_cp1250_mojibake()` na `Jiřík Čapek`).

### Souhrn benchmarku a dávkového zpracování Tier 1

Dávkové parametry: `--workers 3 --ocr-threads 2 --line-workers 2`.

| Kolekce / úloha | Počet stran | Doména / metoda | Celkový čas OCR | Rychlost | Znaků | Strany `< 50` zn. |
|---|---:|---|---:|---:|---:|---:|
| `nemecka-kronika` | 164 (6+158) | `default` + `handwritten` | `334,5 s` (`16,0 + 318,4 s`) | `2,67` / `2,02 s/str.` | `311 214` | 7 *(vč. `001–004` obálky)* |
| `farni-kronika` | 221 | `handwritten` | `404,6 s` | `1,83 s/str.` | `298 999` | 4 *(vč. `001–004`)* |
| `narodni-archiv` | 87 (86 JPG + 1 TIF) | `handwritten` | `237,2 s` | `2,73 s/str.` | `195 243` | 0 |
| `kutna-hora` | 73 (65 HEIC + 8 JPG) | `magick` + `handwritten` | `71,5 s` | `0,98 s/str.` | `47 211` | 1 |
| `recepty` | 108 | `handwritten` | `103,7 s` | `0,96 s/str.` | `87 679` | 1 |
| `Freie Schul-Zeitung.pdf` (str. 2–17) | 16 | `default` (300 DPI) | `27,5 s` | `1,60 s/str.` | `64 581` | — |
| `Příruční kniha 1850.pdf` (str. 2–16) | 15 | `default` (300 DPI) | `23,4 s` | `1,40 s/str.` | `15 522` | — |
| `Schematismus 1893.pdf` (str. 2–8) | 7 | `default` (300 DPI) | `9,1 s` | `1,10 s/str.` | `6 333` | — |
| `Soupis 1651` (PDF str. `538–544`) | 7 | `[ed]` cp1250 + `default` (300 DPI) | `11,6 s` | `1,40 s/str.` | `7 895` (`[ed]`) / `7 113` (`[ocr]`) | 0 |
| `zamrsk-pozemkove` (Tier 2) | 509 | `handwritten` + `--orientation auto` | `849,3 s` (`6` chunků po `100` str.) | `1,22–2,42 s/str.` | `466 308` | 5 |
| `scitani-1869` (Tier 2) | 437 | `handwritten` | `679,6 s` (`5` chunků) | `1,56 s/str.` | `457 307` | 0 |
| `scitani-1880` (Tier 2) | 424 | `handwritten` | `522,5 s` (`5` chunků) | `1,23 s/str.` | `581 850` | 0 |
| `scitani-1890` (Tier 2) | 431 | `handwritten` | `491,5 s` (`5` chunků) | `1,14 s/str.` | `478 322` | 0 |
| `scitani-1900` (Tier 2) | 353 | `handwritten` | `409,3 s` (`4` chunky) | `1,16 s/str.` | `383 420` | 0 |
| `velkostatek-kysperk` (`0531_1–4`, Tier 3) | 1 279 | `default` (220 DPI) | `1 304,9 s` (`4` svazky) | `1,02 s/str.` | `1 063 815` | 0 |
| `matriky-nove / N 1784–1816` (Tier 3) | 96 | `handwritten` | `348,0 s` (`1` chunk) | `3,63 s/str.` | `298 161` | 2 |
| `matriky-nove / N 1817–1838` (Tier 3) | 100 | `handwritten` | `316,7 s` (`1` chunk) | `3,17 s/str.` | `302 142` | 2 |
| `matriky-nove / N 1839–1871` (Tier 3) | 243 | `handwritten` | `800,5 s` (`3` chunky) | `3,29 s/str.` | `745 669` | 2 |
| `matriky-nove / N 1872–1909` (Tier 3) | 187 | `handwritten` | `648,2 s` (`2` chunky) | `3,47 s/str.` | `719 307` | 2 |
| `matriky-nove / O 1783–1844` (Tier 3) | 84 | `handwritten` | `247,4 s` (`1` chunk) | `2,95 s/str.` | `205 464` | 2 |
| `matriky-nove / O 1845–1919` (Tier 3) | 140 | `handwritten` | `444,7 s` (`2` chunky) | `3,18 s/str.` | `475 664` | 2 |
| `matriky-nove / Z 1783–1844` (Tier 3) | 108 | `handwritten` | `302,2 s` (`2` chunky) | `2,80 s/str.` | `259 789` | 1 |
| `matriky-nove / Z 1845–1942` (Tier 3) | 184 | `handwritten` | `531,9 s` (`2` chunky) | `2,89 s/str.` | `580 652` | 1 |
| `matriky-nove / Lukavice NOZ 1703–1705` | 442 | `handwritten` | `1 424,5 s` (`5` chunků) | `3,22 s/str.` | `1 606 927` | 1 |
| `matriky-nove / Nekoř O 1705–1783` | 131 | `handwritten` | `523,6 s` (`2` chunky) | `4,00 s/str.` | `563 265` | 1 |
| `matriky-nove / Nekoř Z 1705–1754` | 74 | `handwritten` | `270,1 s` (`1` chunk) | `3,65 s/str.` | `301 880` | 1 |
| `matriky-nove / Nekoř Z 1754–1772` | 93 | `handwritten` | `326,9 s` (`1` chunk) | `3,51 s/str.` | `382 356` | 1 |
| `matriky-nove / Nekoř Z 1772–1783` | 63 | `handwritten` | `139,0 s` (`1` chunk) | `2,21 s/str.` | `139 844` | 1 |

---

## 3. Přehled hotových výstupů v `pracovni/tuzka_ocr/` a předběžné nálezy

Všechny níže uvedené soubory leží mimo verzovaný repozitář pod `C:\Users\krapn\Dropbox\Antigravity\Ceske_Petrovice\pracovni\tuzka_ocr\`:

- **`docs_extracted/` (`desky_zemske_rejstriky.md`, `petrovice_region_hits_index.md`, `freie_schul_zeitung.md`, `Prirucni_kniha...1850.md`, `Schematismus...1893.md`, `Frantisek_Palacky...txt`)**
  - `[inv]` **Desky zemské (`desky_zemske_rejstriky.md`, 4 975 zn.):** Výpisky Antlova a Burdové rejstříků ke sporům bratří Žampachů z Potštejna s Mikulášem z Bubna o Kyšperk a Mladkov (`1539`) a seznam vkladů `DZV` k Žampachu (`1514–1551`, `DZV 2 B 25`, `DZV 2 J 28`, `DZV 45 A 3'`, `DZV 84` aj.).
  - `[ed]` **Palacký 1848 (`PDF str. 162` = knižní str. 155):** Panství *Supí hora / Kyšperk (Geiersberg)* uvádí `20. Celné (Zöllney) 86: 625`, `21. Wlčkowice (Wöllsdorf) 64: 341`, `22. Petrowice české (Böhmisch-Petersdorf) 154: 910` (pozor na homonyma ve stejném rejstříku: `Teutsch-Petersdorf` 49:293, `Petřikowice/Petersdorf` 77:550 aj.).
  - `[ocr-draft]` **Freie Schul-Zeitung (`PDF str. 17`):** Konkurz na místo nadučitele (*Oberlehrerstelle 3. Gehaltsklasse*) na dvojtřídní obecné škole v **Böhmisch-Petersdorf** (vedle zmínek o *Batzdorf* a *Zöllnei*).
  - `[ocr-draft]` **Příruční kniha 1850 (`PDF str. 16`):** K. k. okresní soud Králíky zahrnuje katastrální obce *Petrovice německé*, *Králiky*, *Mladkov*, *Celné*, *Vlčkovice*, *Supí hora*.
  - `[ocr-draft]` **Schematismus 1893 (`PDF str. 7–8`, knižní str. `719–720`):** Detailní popis velkostatku **Kyšperk (*Geiersberg*) s Orličkou** majitelky **Anny hraběnky Stubenbergové, roz. hraběnky Nimptschové** (okresy Králíky a Žamberk, výměra v ha/jitrech, dvory Orlička, Žampach, Lukavice, Šedovice, Nový dvůr, lesní úředníci).
- **`soupis_1651/soupis_1651_petrovice_ocr_draft.md` (+ 300 DPI PNG v `soupis_1651/pages/`)**
  - `[ed]` + `[ocr-draft]` **PDF str. `539–543` (knižní str. `538–542`):** Oddíl **PETROVICE ČESKÝ [České Petrovice]** (`21v–26r`, od `[79]` po `[212]` před *CZELLNÝ Ves*), v čele rychtář Adam Wagner (36), konšelé Kryštof Šolc (60), Matouš Hoffman (38), Michal Štaiiner (30), Václav Adler (30), Matouš Adler (36), Jan Hendrych (26) a navazující sedláci, zahradníci, chalupníci, podruzi a vdovy.
- **`nemecka-kronika/nemecka_kronika_ocr_draft.md` (`311 214` zn., `.page.xml` per stránka)**
  - `[ocr-draft]` `005–006`: tištěné prováděcí předpisy k zákonu č. 80/1920 Sb. o pamětních knihách obecních; od `007` (*pag. 1*) kurentní zápis kronikáře Josefa Schuberta (historický úvod panství Kyšperk, topografie, předhistorické zmínky, s. 88 i dvojjazyčný verš a školní volby `Anton Lux N. 138`).
- **`farni-kronika/farni_kronika_ocr_draft.md` (`298 999` zn., `.page.xml` per stránka)**
  - `[ocr-draft]` Obsah (`005`), podrobný popis lokálie (*Lokalie von Böhmisch-Petersdorf*), oddělení od farnosti Kyšperk/Lukavice k Nekoři (`1706`), stavba dřevěné fary a fundace 1 000 zl. (`1778`), posloupnost farářů a administrátorů (`19.–20. stol.`).
- **`narodni-archiv/narodni_archiv_ocr_draft.md` (`195 243` zn.)**
  - `[ocr-draft]` Staročeské zápisy Desk zemských větších (`DZV 45` odhad škod Žampach 1540/1544, `DZV 62` 1574, `DZV 84`, `DZV 249` aj.).
- **`kutna-hora/kutna_hora_ocr_draft.md` (`47 211` zn.)**
  - `[ocr-draft]` Žaloby horníků z roku `1513`, odpověď krále Vladislava II. Jagellonského kutnohorským šechmistrům a konšelům (`1513`), navazující archivní regesta z `.HEIC`.
- **`recepty/recepty_ocr_draft.md` (`87 679` zn.)**
  - `[ocr-draft]` Kulturně-historický doklad všedního dne a sudetoněmecké kuchyně v obci.
- **`zamrsk-pozemkove/zamrsk_pozemkove_ocr_draft.md` (`466 308` zn., `509` str. / `6` chunků)**
  - `[ocr-draft]` Úplný přepis pozemkových knih (`1594–1736+`, mj. *Wes Petrowicze Czeske*, Valentin Pögl, Adam Ruth 1618, Fridrich Schroller 1681). Pouze `5` stran pod `50` znaky.

### Navazující ověřené výstupy a studie přímo v repozitáři
- [data/soupis_1651.json](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/data/soupis_1651.json) — strukturovaný JSON pro `212` osob v `86` domácnostech (`PETROVICE ČESKÝ`, str. `538–542`, vizuálně ověřený na 300 DPI PNG) včetně napojení na kontinuity z `matriky_1591_1784.json` a `1921`.
- [docs/sonda_soupis_1651.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_soupis_1651.md) — kompletní demografická, sociální a rodová analýza *Soupisu poddaných 1651* včetně úplného tabulkového seznamu všech 212 obyvatel.
- [docs/vytah_kroniky_nemecka_a_farni.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/vytah_kroniky_nemecka_a_farni.md) — tematický a chronologický výtah obou kronik (seznam obětí 1. sv. války z `N.kr. 096` `[doc]`, posloupnost duchovních `1778–1946` `[doc]`/`2008` a učitelů `1706–1936`, rejstřík 123 čísel popisných vč. adresáře z `30. 9. 1931` se `454` obyvateli).
- [docs/sonda_desky_zemske_a_kutna_hora_1357_1601.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_desky_zemske_a_kutna_hora_1357_1601.md) — regesta listin Desk zemských a SOkA Kutná Hora `1357–1601` (spory o mincmistrovství Jana z Potštejna r. `1513` `[doc]`, mezní pře `1557` `[doc]`/`[ed]`, prodej panství Kyšperk a vsi **`wes Petrowicze czeske`** r. `1601` v `DZV 130 G 31` `[doc]`).
- [data/adresni_soupis_1931.json](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/data/adresni_soupis_1931.json) — vizuálně ověřený (`[doc]`) úplný adresář všech `162` čísel popisných k `30. 9. 1931` se součtem `454` obyvatel (`131` obydlených, `8` neobydlených, `23` zbořených).
- [docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md) — analytická sonda všech `509` stran pozemkových knih SOA Zámrsk (`1589–1847`, vč. `[doc]` kolacionovaných gruntů *Jíry Wopnara* `1594`, *Valentina Pögla* `1615`, *Adama Rutha* `1618`, *Michela Rapudy* `1619`, *Jana Hofmana* `1632` a *Adama Šrollera* `1681`).
- [docs/sonda_recepty_a_vsedni_den.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_recepty_a_vsedni_den.md) — katalog `108` stran německého receptáře (`242` nadpisových položek), inventář `22` dobových fotografií (`hasiči 1914`, `okupace 1938` `[doc]`) a rozbor Dolečkových map `1930/1945`.
- **`scitani-1869..1900/scitani_YYYY_ocr_draft.md` (`1 645` str., `1 900 899` zn. celkem, `0` stran `<50` zn.)**
  - `[ocr-draft]` Úplné hromadné OCR sčítacích archů `1869` (`437` str., `457 307` zn.), `1880` (`424` str., `581 850` zn.), `1890` (`431` str., `478 322` zn.) a `1900` (`353` str., `383 420` zn.) připravené pro vytěžení a párování osob do `cluster.html`.
- [docs/sonda_scitani_1869_1900_tuzkaocr.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_scitani_1869_1900_tuzkaocr.md) — analytická sonda všech `1 645` snímků sčítacích operátů `1869–1900` (`1,90 mil.` zn. OCR + vizuální ověření archů `1869/1880/1890/1900` `[doc]`).
- **`velkostatek-kysperk/0531_1..4/*_ocr_draft.md` (`1 279` str., `1 063 815` zn., `100 %` HOTOVO)** & [docs/sonda_velkostatek_kysperk_nad352.md](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/docs/sonda_velkostatek_kysperk_nad352.md)
  - `[ocr-draft]` + `[doc]` Kompletní index všech 4 svazků inventáře velkostatku Kyšperk NAD 352 (`AP 531`, 1966) včetně úplného rejstříku pro České Petrovice (`0531_4` s. 332), signatur gruntovních knih `1606–1883` (`inv. č. 15133, 15146, 1711–1712`), svatebních smluv (`1727`), kostelních účtů (`14270–14272`), hraničního kordonu `1831` (`5673`) a rychtářských sporů.
- **`matriky-nove/` (`13/13` svazků = `1 945` snímků, `6 581 120` zn., `1 175` stran s výskytem *Petrovice/Petersdorf*, `100 %` HOTOVO):** Kompletně indexovány všechny zbývající matriky Českých Petrovic (`N 1784–1909`, `O 1783–1919`, `Z 1783–1942` = `1 142` str., `3 586 848` zn.) i přifařené matriky `Farnost Lukavice NOZ 1703–1705` (`442` str., `25` hitů) a `Farnost Nekoř O/Z 1705–1783` (`361` str., `179` hitů). Připraveno k přímému ověření `[doc]` a přepisům osob.
- **Integrace do dat webového portálu:** Doplněno `7` sond do `data/story.js`, časová řada `1651` (`212` osob `[ed]`) a `1931` (`454` obyv. `[doc]`) v `data/demography.js`, `6` archivních/bibliografických karet + `7` studií + `2` JSON soubory v `data/references.js`, trojjazyčná aktualita CZ/EN/DE v `data/news.js` a zápis auditu v `data/research_log.md`.

---

## 4. Metodika práce pro **Neon**, **Sonnet** a **Hydrogen**

1. **Čtení a orientace pomocí draftů, ověření vždy nad snímkem:**
   - Jako první vstup otevřete příslušný `*_ocr_draft.md` (nebo `petrovice_region_hits_index.md`) pro rychlé vyhledání jmen, letopočtů, čp. a událostí.
   - Každou citaci, číslo domu, jméno nebo částku před zápisem do `data/` ověřte otevřením zdrojového skenu v `zdroje/Historie Petrovice 2026/...` (u `Soupisu 1651` je k dispozici přímo 300 DPI PNG v `pracovni/tuzka_ocr/soupis_1651/pages/`). Souřadnice řádků jsou případně uloženy v `pages/*.page.xml`.
2. **Epistemika, homonyma a GDPR:**
   - `*_ocr_draft.md` má status `[ocr-draft / TužkaOCR]`. Po vizuálním přečtení konkrétního skenu povyšte záznam na `[doc]` (příp. `[ed]` u Palackého/Soupisu 1651), nejistá čtení označte `(?)` / `[…]`.
   - **Pojistka homonym:** Důsledně odlišujte **České Petrovice** (*Böhmisch Petersdorf*, ZÚJ `580066`, k. ú. `622702`) od *Deutsch Petersdorf* (Petrovičky), Vernéřovic, Petrovic u Lanškrouna, Petříkovic (*Petersdorf* u Trutnova), Petrušova a Petrovic u Štoků.
   - **GDPR:** 4 moderní průvodní dopisy NA (`D01_*Prvopis*.pdf`) nebyly a nesmí být extrahovány do pracovních ani veřejných výstupů.
3. **Rozdělení rolí:**
   - **Neon / rychlý průzkum:** Fulltextové vytěžení kronik (`nemecka_kronika_ocr_draft.md`, `farni_kronika_ocr_draft.md`), sestavení rejstříku témat, osob a letopočtů pro jednotlivé domy (`čp.`) a kapitoly webu.
   - **Sonnet / hloubková paleografie:** Přímé multimodální ověření kritických pasáží 16.–19. stol. (`DZV`, Kutná Hora 1513, Zámrsk pozemkové knihy, nejistá místa z kurentu kronik) a příprava strukturovaných záznamů do `data/`.
   - **Hydrogen / datová integrace a rejstřík osob:** Párování osob ze `Soupisu 1651`, sčítání `1869–1900` a pozemkových knih na existující entity (`data/houses.js`, `cluster.html`, `obyvatele.html`) s respektem k přečíslování domů 1805/1806.

---

## 5. Příkazy CLI pro Tier 3 (`ocr-kysperk-inventory` a po svazcích `matriky-nove`)

Všechny dávky podporují `--chunk-size 100` (výchozí hodnota), u `--subdir` ukládají každý svazek zvlášť pod `matriky-nove/<slug>/` a jsou **inkrementální (resumable)**:

```powershell
$py = "C:\Users\krapn\AppData\Local\Programs\Python\Python314\python.exe"

# Tier 3A: Skenované inventáře Velkostatek Kyšperk NAD 352 (0531_1..4, 1 279 str. @ 220 DPI, --domain default)
& $py -X utf8 tools\tuzka_ocr_pipeline.py ocr-kysperk-inventory --dpi 220 --workers 3 --ocr-threads 2 --line-workers 2 --chunk-size 100

# Tier 3B: Nepřepsané matriční svazky po jednotlivých knihách (1 945 str. v 13 složkách)
& $py -X utf8 tools\tuzka_ocr_pipeline.py ocr-collection matriky-nove --subdir "České Petrovice - N - 1784 - 1816" --workers 3 --ocr-threads 2 --line-workers 2 --chunk-size 100
```
