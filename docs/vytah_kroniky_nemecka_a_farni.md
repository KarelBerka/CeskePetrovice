# Výtah a badatelský rozcestník: Německá obecní kronika a Farní kronika České Petrovice

> **Epistemický status:** Veřejné výtahy jsou sloučeny ze dvou revidovaných datových sad:
> 1. **`data/kroniky/nemecka_kronika.json`** (`164` snímků, **`129` vizuálně ověřených snímků `[doc]`**; `4` prázdné snímky `129, 140, 154, 161`): **`23` kapitol** (`13` `[doc]` / `10` `[ocr-draft]`), **`595` domových událostí `[doc]`** napojených na **`162` unikátních čísel popisných (`čp.`)** a **`91` záznamů** duchovních a učitelů (`86` `[doc]`).
> 2. **`data/kroniky/farni_kronika_public.json`** (`<= 1945`, `221` snímků celkem, **`102` vizuálně ověřených snímků `[doc]`**, mj. `005–009, 015–033, 046–053, 071–088, 099–120, 122, 125, 130–133, 136–147, 150, 155–156, 168, 174–188, 221`): **`37` historických kapitol** (`18` `[doc]` / `19` `[ocr-draft]`), **`37` domových událostí** (`35` `[doc]` / `2` `[ocr-draft]`) na **`27` unikátních `čp.`** a řady duchovních (`24`) a učitelů (`14`).
>
> Zbývající pasáže ze strojového přepisu `nemecka_kronika_ocr_draft.md` (`311 214` zn.) a `farni_kronika_ocr_draft.md` (`298 999` zn.) nesou označení **`[ocr-draft]`** / **`[ocr-draft / TužkaOCR]`**. Poválečné a novodobé zápisy farní kroniky (po r. 1945) jsou z důvodu ochrany osobních údajů přísně odděleny mimo veřejnou část v `neverejne/data/farni_kronika_protected.json` (a zpřístupněny pouze v lokální neveřejné verzi webu `neverejne/web/index.html`).
>
> **Pojistka homonym:** Obě kroniky se výlučně týkají obce **České Petrovice** (*Böhmisch Petersdorf*, soudní okres Králíky / Žamberk, ZÚJ `580066`). V textu se opakovaně zmiňují sousední obce *Deutsch Petersdorf* (Petrovičky), *Wöllsdorf* (Vlčkovice), *Zöllnei* (Celné), *Batzdorf* (Bartošovice), *Klösterle* (Klášterec n. O.) a *Tschihak* (Čihák).

---

## 1. Struktura a vznik obou kronik

### A) Obecní německá pamětní kniha (`nemecka-kronika`, `164` skenů, `23` kapitol, `595` `[doc]` domových událostí na `162` `čp.`)
- **Rozsah a ověření:** Kronikář **Josef Schubert** (`čp. 34`) a historická komise (F. Pacha `čp. 156`, J. Wanka `čp. 25`, J. Bittner `čp. 27`, K. Lux `čp. 80`, A. Schmock `čp. 118`). Ze `164` snímků bylo **`129` snímků vizuálně ověřeno `[doc]`** (`4` prázdné snímky `129, 140, 154, 161`); strukturovaný dataset `data/kroniky/nemecka_kronika.json` obsahuje **`23` kapitol** (`13` `[doc]` / `10` `[ocr-draft]`), **`595` domových událostí `[doc]`** napojených na **`162` unikátních `čp.`** a **`91` záznamů** duchovních a učitelů (`86` `[doc]`).
- **`N.kr. 001–006`** `[doc]`: Obálka a tištěný úřední výklad k zákonu č. 80/1920 Sb. (*Gemeinde-Gedenkbücher*, výnos zemské správy v Praze ze 17. 10. 1921).
- **`N.kr. 007–018`** `[doc]` / `[ocr-draft]`: Zřízení kroniky na schůzi obecního zastupitelstva `15. 2. 1929`, zeměpisná poloha (`sn. 009–010` `[doc]`, pouze moderní poznámková datace přepisu), dějiny panství Kyšperk (*Geiersberg*) od r. 1581 (trh císaře Rudolfa II., Jan a Adam z Valdštejna, 1601 Jiří ze Stubenberga za 46 000 kop míš., 1628 Losensteinové, 1650 Vitanovští z Vlčkovic, Bredové, Cavriani, Marcolini, Nimptschové, Stubenbergové).
- **`N.kr. 023–051`** `[doc]` / `[ocr-draft]`: Nejstarší zprávy o obci (`1568–1794`, `sn. 023–025` `[doc]`) a roční zápisy `1795–1914` (`1865–1914` na `sn. 034–051` `[doc]`; mj. 1792 varhany, 1832 „polský sedlák“ Franz Kalzer v čp. 138, 1840 vyměřování stabilního katastru 8. 5.–4. 6., 1846–1847 neúroda a hlad, 1850 zřízení c. k. celního úřadu a první starosta **Josef Küllner čp. 100**, 1866 prusko-rakouská válka, vznik hasičů, 1902 blesk v kostelní věži, 1906 hřbitov a silnice).
- **`N.kr. 052–075`** `[ocr-draft]` / `[doc]`: První světová válka `1914–1918`, mobilizace, příděly a válečná nouze (`sn. 052–067`), podrobný jmenný soupis narukovaných občanů podle ročníků a odvodů (`sn. 068–075` `[doc]`).
- **`N.kr. 076–123`** `[doc]` / `[ocr-draft]`: Převrat `1918` (Králíky obsazeny čsl. vojskem `18. 12. 1918`), poválečná léta `1919–1935` a závěrečný rozlučkový zápis z `23. 9. 1938` (včetně vojenské posádky v lednu 1919, pašování přes hranici, postavení pomníku padlým `sn. 096` `[doc]`, úplného soupisu domů a obyvatel k `30. 9. 1931` se `454` obyvateli na `sn. 105–107` `[doc]`).
- **`N.kr. 124–164`** `[doc]` / `[ocr-draft]`: Dějiny školy (`1706–1931`), posloupnost učitelů (`sn. 132–139` `[doc]`), posloupnost lokalistů a farářů (`sn. 141–143` `[doc]`), dějiny kostela sv. Petra a Pavla (`sn. 144–160`) a přehled křížů, soch a kaple na Adamu (`sn. 162–164` `[doc]`).

### B) Farní pamětní kniha (`farni-kronika`, 221 skenů, založena před vizitací r. 1838)
- **Obsah (`Petr.far.kron. 005` `[doc]`):**
  - *I. Abtheilung (str. 3–15):* Topografie Českých Petrovic, charakteristika obyvatel, řada držitelů panství Kyšperk.
  - *II. Abtheilung (str. 55–123+):* Lokální okrsek (oddělen 1706 z Kyšperka/Lukavice k Nekoři; vlastní dřevěná lokálie a fundace `1 000 zl.` v r. 1778), budova lokálie, zahrada, hospodářské budovy, reality, příjmy (spory o dovoz deputátního dříví `1829`), posloupnost lokalistů a farářů (`str. 123–134`).
  - *III. Abtheilung (str. 135–151+):* Kostel sv. Petra a Pavla (stavba `1734`), sochy a kříže.
  - *IV. Abtheilung (str. 201–259):* Škola lokálie, příjmy učitele, posloupnost učitelů (`str. 209–212`).
  - *V. Abtheilung (str. 259+):* Chudinské zaopatření.
  - *VI. Abtheilung (str. 283–342):* *Manigfaltiges* (špatný rok 1805, vizitace 1838, dějiny kostela/školy/hřbitova do r. 1945; poválečné zápisy odděleny do `neverejne/`) a souhrnná tabulka duchovních (`str. 341–342`, `sn. 187–188`).
  - *VII. Abtheilung (str. 343–385+):* Abecední věcný rejstřík.

---

## 2. Oběti 1. světové války podle pomníku (`N.kr. 096.JPG`, str. 90 `[doc]`)

Přepis ze snímku `N.kr. 096.JPG` (**vizuálně ověřeno `[doc]`**; oproti TužkaOCR opraveny detaily *Franz Küllner*, *Adolf Umlauf*, *Josef Matiasch*, *Josef Beier Hptm.*). V závorce u některých osob doplňující údaje z odvodního soupisu (`N.kr. 068–075` `[ocr-draft]` / `[doc]`):

### Padlí (*Gefallen* — 9 jmen)
| Jméno | Čp. | Datum úmrtí | Poznámka |
|---|---:|---|---|
| **Albin Adler** | 115 | 30. 5. 1918 | nar. 1880, západní fronta Francie (`N.kr. 070` `[ocr-draft]`) |
| **Franz Adler** | 115 | 5. 6. 1918 | |
| **Pius Adler** | 65 | 1914 | |
| **Josef Fischer** | — | — | |
| **Franz Küllner** | 96 | 1. 11. 1916 | nar. 1884, italská fronta (`N.kr. 072` `[ocr-draft]`) |
| **Julius Pacha** | 133 | 2. 7. 1915 | |
| **Anton Schmock** | 29 | 5. 10. 1918 | |
| **Emil Schubert** | 66 | 30. 10. 1916 | |
| **Ferdinand Urban** | 35 | 19. 6. 1915 | nar. 1894, Krasnik v Rusku (`N.kr. 072` uvádí 3. 7. `[ocr-draft]`) |

### Zemřelí na zranění a nemoci (*Gestorben* — 15 jmen)
| Jméno | Čp. | Datum úmrtí | Poznámka |
|---|---:|---|---|
| **Anton Adler** | 33 *(dříve 75)* | 28. 3. 1919 | nar. 1884, pěší pluk 98, Rusko, zraněn na ruce a paži (`N.kr. 068` `[doc]`) |
| **Wenzel Bittner** | 37 | 5. 12. 1918 | nar. 1897, telefonista, Rusko (`N.kr. 073` `[ocr-draft]`) |
| **Kamil Kalous** | 156 | 24. 4. 1918 | nar. 1889, polní myslivec, zemřel ve Vídni (`N.kr. 070` `[ocr-draft]`) |
| **Adolf Lux** | 85 | 1914 | cholera, † 30. 10. 1914 Kosnice, Halič (`N.kr. 070` `[ocr-draft]`) |
| **Anton Lux** | 123 | 12. 1. 1916 | |
| **Anton Lux** | 143 | 22. 9. 1914 | nar. 1887, úplavice, zemřel ve Vídni (`N.kr. 068` `[doc]`) |
| **Karl Nitsche** | 64 | 9. 12. 1914 | |
| **Josef Pacha** | 133 | 23. 7. 1919 | |
| **Karl Partsch** | 23 | 8. 3. 1921 | zajat 6 let v Rusku, zemřel po návratu ve Vídni (`N.kr. 070` udává r. 1920 `[ocr-draft]`) |
| **Anton Scholz** | 89 | 13. 11. 1918 | |
| **Ernst Schroller** | 19 | 16. 9. 1916 | |
| **Josef Toman Dr.** | 57 | 16. 5. 1915 | nar. 1884, zajat při pádu Přemyšlu, zemřel na tyfus (`N.kr. 070` `[ocr-draft]`) |
| **Adolf Umlauf** | 1 | 10. 1. 1920 | |
| **Josef Lux** (*Tschihak* / Čihák) | 13 | 23. 2. 1915 | |
| **Josef Matiasch** (*Tschihak* / Čihák) | 7 | 8. 3. 1915 | |

### Nezvěstní (*Vermisst* — 8 jmen)
`Franz Adler` · `Josef Černoch` (čp. 13, od r. 1914 `[doc]`) · `Franz Lux` (čp. 143) · `Pius Lux` · `August Scholz` · `Josef Schreiber` (čp. 86) · `Josef Vogel` · `Josef Beier Hptm.` (24. 8. 1914) *(Poznámka kroniky: poslední dvě jména vytesána dodatečně v roce `1933` `[doc]`.)*

---

## 3. Posloupnost duchovních správců a učitelů

### A) Duchovní správci Českých Petrovic (`1778–1945` `[doc]` dle `Petr.far.kron. 076–087, 182–188`)
- `ca 1778–1783`: **Johann Thomas** (exjezuita a biskupský misionář) `[doc]`
- `1787–1801`: **Joseph Hanus** (1. lokalista, † 20. 4. 1801 dle `sn. 076` / 20. 11. 1801 dle `sn. 187` v Českých Petrovicích) `[doc]`
- `1801` (3 měs.): **Casimir Spalek** (administrátor, původem z *Wöllsdorf* / Vlčkovic?) `[doc]`
- `1801–1807`: **Joseph Ullrich** (2. lokalista, pak farář v Nekoři) `[doc]`
- `1807–1813`: **Joseph Ježek** (3. lokalista, pak farář v Kyšperku) `[doc]`
- `1813–1833`: **Franz Woržischek** (4. lokalista, pak farář v Nekoři) `[doc]`
- `1833–1843`: **Franz Prokopetz** (5. lokalista, pak farář v Nekoři) `[doc]`
- `1843–1866`: **Franz Keprta** (6. lokalista, od 1855/1857 **1. samostatný farář** / *Proto-Parochus*, † 27. 5. 1866 v Č. Petrovicích) `[doc]`
- `1866` (2 měs.): **Franz Štěpánek** (kooperátor z Klášterce n. O.) `[doc]`
- `1866–1876`: **Wenzel Sabota** (**2. farář**, † 6. 5. 1876 v Č. Petrovicích) `[doc]`
- `1876` (4 měs.): **Franz Krčmář** (administrátor) `[doc]`
- `1876–1879`: **Franz Jiroud** (**3. farář**, † 31. 12. 1879 v Kyšperku) `[doc]`
- `1879–1882`: **Anton Višo** (**4. farář**, pak farář v Těchoníně/*Linsdorf*) `[doc]`
- `1882–1883`: **Josef Buben** (administrátor, odešel jako vojenský duchovní) `[doc]`
- `1883–1905`: **Johann Hermann** (**5. farář**, † 21. 2. 1905 v Č. Petrovicích) `[doc]`
- `1905–1916`: **Josef Smíšek** (**6. farář**, vysv. 1901 dle `sn. 082`, pak do Mříčné/*Wemřitz*) `[doc]`
- `1916–1920`: **Johann Medek** (**7. farář**, pak do Říček) `[doc]`
- `1920–1924`: **Franz Chládek** (administrátor, `sn. 083–084, 187`) `[doc]`
- `1924–1925`: **Franz Morávek** (excurrendo z Klášterce n. O.) & **Josef Klug** (`sn. 084, 187`) `[doc]`
- `1925–1932`: **Josef Wanka** (od 1. 10. 1927 **8. farář**, `sn. 084–086, 187`) `[doc]`
- `1932–1939`: excurrendo administrátoři **Johann Urner** (1932–1936, z Bartošovic), **Johann Pachl** (1936–1938, z Mladkova), **Franz Demuth** (1938–1939, z Mladkova) (`sn. 086–087, 187`) `[doc]`
- `1939–1945`: **Rudolf Kluge** (od 1. 11. 1940 **9. farář**, vlastní životopis na `Petr.far.kron. 186`, záznam končící r. 1945) `[doc]`

### B) Místní učitelé a řídící školy (`1706–1945`, `Petr.far.kron. 130–133, 175`)
- `ca 1706`: **Katzer** (učil ve vlastní chalupě, pro dluhy uprchl do Pruska) `[doc]` (`Petr.far.kron. 130`)
- `1732–1786`: **Joseph Wagner** (místní rodák, † 1791; nová školní budova 1732) `[doc]` (`Petr.far.kron. 130`)
- `1786–1807`: **Anton Wagner** (syn Josepha, † 1807 ve věku 42 let; 1789 škola systemizována komisařem Rößlerem) `[doc]` (`Petr.far.kron. 130`)
- `1807–1827`: **Anton Wiesner** (z Heroltic / *Herautz* v panství Ruda n. Mor. / *Eisenberg* dle `Petr.far.kron. 130` `[doc]`, v `N.kr. 132` uváděno Jamné; † 9. 10. 1827 v 50 letech) `[doc]`
- `1827–1871`: **Andreas Faltus** (z Vlčkovic, dříve podučitel v Nekoři, 44 let v obci) `[doc]` (`Petr.far.kron. 130`)
- `1871–1873`: **Albin Schreiber** (mlynář a provizorní učitel, pak ve Vlčkovicích) `[doc]` (`Petr.far.kron. 131`)
- `1873–1877`: **Florian Effenberger** (z Těchonína; od 1875 škola dvoutřídní) `[doc]` (`Petr.far.kron. 131`)
- `1877–1879`: **Ferdinand Kleker** (z Rudoltic u Lanškrouna) `[doc]` (`Petr.far.kron. 131`)
- `1879–1892`: **Ignatz Faltus** (z Kyšperka, odešel do Horní Orlice) `[doc]` (`Petr.far.kron. 131`)
- `1892–1919`: **Fridolin Schiel** (z Orličky; od r. 1892 škola **trojtřídní**, † 1919) `[doc]` (`Petr.far.kron. 131`)
- `1919–1921`: **Josef Matiasko** (provizorní správce školy) `[doc]` (`Petr.far.kron. 132`)
- `1922–1927`: **Adolf Schlesinger** (z Vlčkovic; 1925–1926 dočasně jednotřídka) `[doc]` (`Petr.far.kron. 132`)
- `1927–1928`: **Josef Appelt** (provizorní správce školy) `[doc]` (`Petr.far.kron. 132`)
- `1928–1936+`: **Josef Bittner** (řídící z Bartošovic, rodák ze sousední farnosti; další učitelé Prause, Chotek, Priesel, Herbert Stich, Alfred Walter; zimní pobočka v Čiháku; česká menšinová škola: řídící Gruber, Kosnovec, Čejka) `[doc]` (`Petr.far.kron. 133, 175`)

---

## 4. Domovní soupisy a rejstřík čísel popisných (`čp.`) pro napojení na mapu

V napříč revidovanými daty obou kronik je nyní v `data/kroniky/nemecka_kronika.json` zachyceno **`595` `[doc]` domových událostí na `162` unikátních `čp.`** a v `data/kroniky/farni_kronika_public.json` dalších **`37` historických událostí (`35` `[doc]` / `2` `[ocr-draft]`) na `27` `čp.`** (bez poválečné vrstvy). Nejcennější ucelený blok představuje **plně vizuálně ověřený (`[doc]`) úplný domovní adresář obce k `30. 9. 1931` (`N.kr. 105–107`, str. `99–101`)** převedený do strojového datasetu [data/adresni_soupis_1931.json](file:///C:/Users/krapn/.gemini/antigravity/worktrees/Ceske_Petrovice/tuzkaocr_document_processing/data/adresni_soupis_1931.json):

- **Celková bilance (`162` čísel popisných, `454` obyvatel `[doc]`):**
  - Součet zapsaných obyvatel napříč všemi řádky snímků `N.kr. 105–107` dává přesně **`454` obyvatel** (oproti `467` obyv. při sčítání r. `1921`).
  - Podle přímého výčtu ze skenů: **`131`** obydlených domů, **`8`** neobydlených (`čp. 16` výměnek, `čp. 35, 36` stará kasárna, `čp. 64, 74, 75, 110, 135`) a **`23`** zbořených (`abgetragen` — `čp. 8, 26, 30 [pouze Schein], 32 [ruina], 50, 79, 82, 84, 95, 97, 106, 108, 117, 120, 123 [pouze Schein], 126, 127, 132, 134, 137, 141, 148, 150`; souhrnná tabulka na Dolečkově mapě zaokrouhluje na `133 / 7 / 22`).
- **Vybrané ověřené body k `30. 9. 1931` (`[doc]`) a kontext z kroniky:**
  - `čp. 1`: Jaroslav Toman (`Landwirt`, `5` obyv. `1931`), dříve Adolf Umlauf († 1920) `[doc]`
  - `čp. 9`: Mlýn — Josef Schreiber (`Feldgärtner (Mühle)`, `2` obyv. `1931`), čistíval obecní potok `[doc]`
  - `čp. 12`: Johann Urner (`Weber`, `2` obyv. `1931`, † Johann Urner `1860–1931`) `[doc]`
  - `čp. 13`: Josef Krčmář jun. (`3` obyv. `1931`; `1919` prázdné po nezvěstném Josefu Černochovi — vojenská ubikace, `1920` prodáno) `[doc]`
  - `čp. 25`: Fara (*Pfarrer Josef Wanka*, `3` obyv. `1931`) `[doc]`
  - `čp. 27`: Škola (*Oberlehrer Josef Bittner*, `4` obyv. `1931`) `[doc]`
  - `čp. 33`: Hostinec — Klemens Adler (`Landwirt`, `2` obyv. `1931`; `1919` sál pro ulany) `[doc]`
  - `čp. 34`: Dům kronikáře Josefa Schuberta (`Schuhmacher`, `4` obyv. `1931`; `1918` dar věžních hodin od Josefa Krobatha) `[doc]`
  - `čp. 36`: Bývalá kasárna finanční stráže (`unbewohnt (alte Kaserne)`, maj. Anton Doleček `čp. 121`) `[doc]`
  - `čp. 100`: Pius Lux (`Landwirt`, `3` obyv. `1931`; `1850` první starosta Josef Küllner) `[doc]` / `[ocr-draft]`
  - `čp. 112`: Franz Wewerka (`Landwirt`, `4` obyv. `1931`; dle kroniky první hostinec uváděn r. `1668`) `[doc]` / `[ocr-draft]`
  - `čp. 138`: Anton Lux (`Landwirt`, `6` obyv. `1931`, předseda místní školní rady `1926`; `1832` Franz Kalzer) `[doc]` / `[ocr-draft]`
  - `čp. 158`: Chudobinec (`Armenhaus` — Anna Lux, Johann Baier, `3` obyv. `1931`) `[doc]`
  - `čp. 162`: Finanční stráž (`Finanzwache` — *Lüstlinc, Isok / Košťál, Růžička*, `14` obyv. `1931`) `[doc]`

---

## 5. Strukturovaný přehled Farní kroniky (`<= 1945`, `data/kroniky/farni_kronika_public.json`)

Veřejný datový výtah `data/kroniky/farni_kronika_public.json` obsahuje **`37` historických kapitol** (`1706–1945`), **`37` domových událostí** navázaných na konkrétní **`čp.`** a řady duchovních (`24`) a učitelů (`14`). Veškeré poválečné zápisy, seznam obyvatel po domech a jména duchovních z období po r. 1945 jsou přísně odděleny do neveřejného souboru `neverejne/data/farni_kronika_protected.json`.

### A) Hlavní oddíly a tematické kapitoly (`<= 1945`)
- **I. Oddíl — Topografie a dějiny panství (`sn. 006–018`, `[doc]`):** Poloha a příroda Českých Petrovic (*Böhmisch Petersdorf*), řemesla (tkalcovství, přadláctví, obchod s plátnem), povaha obyvatel, řada držitelů panství Kyšperk (*Geiersberg*) od r. 1421/1458 po rod Bredů a Stubenberků (`sn. 015–016`) a nadace pro lokálii (`sn. 018`).
- **II. Oddíl — Farní beneficium, kostel a dějiny fary (`sn. 020–025, 046, 051–053, 071–088`, `[doc]`/`[ocr-draft]`):** Založení fary/lokálie (`1778`–`1787`), dřevěná a kamenná fara (`čp. 104`), spory o deputátní dříví (`1829`), smlouva o kostelních stolicích a farních příjmech (`10. 12. 1852`, `sn. 071`), povýšení lokálie na samostatnou faru (`1855`, `sn. 073–075`), podrobná posloupnost duchovních (`sn. 076–087`) a školní/farní zápisy do r. `1945` (`sn. 088, 174–187`).
- **III. Oddíl — Kostel sv. Petra a Pavla, zvony, sochy a kříže (`sn. 099–125`, `[doc]`):** Stavba kostela `1734` (`sn. 099–100`), rekvírace zvonů 1916 a nové zvony `1922` (`sn. 101–103`), oltáře a varhany (`sn. 106–108`), kříže, kapličky a sochy v obci (`sn. 109–120, 122, 125`), včetně opravy chyb OCR (např. *Bittners Kreuz* u `čp. 99`, nikoli *Kitterrs Kreuz*; nápis bílého kříže u `čp. 57` jako `J. H. M. 1801`).
- **IV.–V. Oddíl — Škola a chudinské zaopatření (`sn. 130–133, 150–156`, `[doc]`/`[ocr-draft]`):** Vývoj školy od r. `1706` (`sn. 130–133`), posloupnost učitelů, chudinský ústav (`sn. 150`), nadace a spolky.
- **VI. Oddíl — *Manigfaltiges* a soudobé dějiny do r. 1945 (`sn. 168, 174–187`, `[doc]`):** Požáry a neúrody, obecní volby `1925` (`sn. 174` — křesťansko-sociální strana získala `3` mandáty, opraveno z OCR `13`), česká menšinová škola (`sn. 175`), pronájmy a prodeje farních pozemků `1923` a spor o cestu s Hugem Beierem `čp. 24` (`sn. 177–180`), vlastenecký a válečný souhrn před r. `1945` a životopis Rudolfa Klugeho (`sn. 186`), souhrnná tabulka duchovních `1778–1945` (`sn. 187–188`).

### B) Rejstřík domů (`čp.`) doložených ve Farní kronice (`<= 1945`, `[doc]`)
- **`čp. 13`** (`sn. 071`): obecní deputát **Emanuel Schroller** (`10. 12. 1852`).
- **`čp. 22`** (`sn. 177`): kupkyně farního pozemku **Marie Scholz** (`1923`).
- **`čp. 23`** (`sn. 177`): kupci farního pozemku **Emilie & Karl Wagner** (`1923`).
- **`čp. 24`** (`sn. 177, 179, 180`): **Hugo & Marie Beier** — koupě farního pozemku (`1923`), spor o průjezd/rušení držby (*Besitzstörungsklage*, opraveno z chybného čp. `37` v OCR) a hřbitovní cesta (`1921–1924`).
- **`čp. 25`** (`sn. 112`): statek rodu **Schroller** — kříž u cesty.
- **`čp. 27`** (`sn. 116`): usedlost **Faltus** — sakrální památka v blízkosti usedlosti.
- **`čp. 28`** (`sn. 177`): kupkyně farního pozemku **Marie Procházka** (`1923`).
- **`čp. 40`** (`sn. 177`): kupec farního pozemku **Gustav Heuseli** (`1923`).
- **`čp. 44`** (`sn. 114`): usedlost **Kramer / Hüttl** — socha/kříž u usedlosti (historická část do 1945).
- **`čp. 47`** (`sn. 117`): usedlost **Lux** — kříž u cesty.
- **`čp. 57`** (`sn. 111`): tzv. **Bílý kříž** (*Das weiße Kreuz*) s nápisem `J. H. M. 1801`.
- **`čp. 69`** (`sn. 102, 118`): donace na zvony (`1922`) a drobná památka.
- **`čp. 74`** (`sn. 102`): donátoři zvonu `1922` **Karl & Anna Lux** (opraveno z OCR `Nr. Jy`).
- **`čp. 76`** (`sn. 115`): kaple/kříž u usedlosti **Püschner / Lux**.
- **`čp. 84`** (`sn. 103`): dům rodiny **Süß** — dar pro zvony `1922`.
- **`čp. 94`** (`sn. 102`): donace na zvony `1922`.
- **`čp. 99`** (`sn. 113`): **Bittnerův kříž** (*Bittners Kreuz* — **Anton Bittner**, opraveno z OCR *Kitterrs Kreuz*).
- **`čp. 100`** (`sn. 071`): obecní deputát **Josef Küllner** (`10. 12. 1852`).
- **`čp. 104`** (`sn. 020–025, 046, 051–053`): **Fara / lokálie** (stavby, pozemky, hospodářská stavení a zahrada).
- **`čp. 122`** (`sn. 122`): dům rodiny **Schiel** (dědeček Emila Schiela — opraveno z OCR `Satiel`).
- **`čp. 130`** (`sn. 102, 119`): dům v obci spojený se sbírkou na zvony / památkou.
- **`čp. 132`** (`sn. 118`): dům v horní části obce — památka/kříž.
- **`čp. 145`** (`sn. 071`): obecní deputát **Johann Pesenberger** (`10. 12. 1852`, opraveno z OCR `175`).
- **`čp. 149`** (`sn. 071`): obecní deputát **Emanuel Beier** (`10. 12. 1852`).
- **`čp. 150`** (`sn. 102`): sbírka na zvony `1922`.
- **`čp. 152`** (`sn. 118`): kříž u usedlosti v obci.
- **`čp. 162`** (`sn. 115`): usedlost v obci — kříž.
- *Pojistka proti homonymům / cizím čp.:* V pramenných záznamech jsou výslovně oddělena čp. okolních vsí a osad, aby nebyla zaměněna s Českými Petrovicemi: **Adlerdörfel / Orličky čp. 3** (`Rudolf Schroller`, `sn. 018`), **Jedlina čp. 1** (`sn. 150`) a **Čihák čp. 11, 17, 22** (`Vinzenz Schreiber` v `čp. 11`, opraveno z OCR `N. 91`, `sn. 120, 123, 124`).

---

## 6. Kontrolní checklist před zápisem do hlavní databáze webu

1. **Ověřit snímky `N.kr. 105–107` (`1931` adresář domů)** proti `data/houses.js` a `data/domy_1771_1921.json` — doplnit roky zániku `abgetragen` do mapových karet.
2. **Doplnit oběti 1. sv. války z `N.kr. 096.JPG` (`[doc]`)** a upřesnit údaje k vojákům z `N.kr. 068–075` do `pribeh.html` / `obyvatele.html`.
3. **Ověřit nejstarší letopisy `N.kr. 018–048` (`1668–1913`)** a využít strukturovaný JSON `data/kroniky/farni_kronika_public.json` pro doplnění dějin kostela, školy, křížů a jednotlivých `čp.` na webu (přísně bez přesahu do `neverejne/`).
