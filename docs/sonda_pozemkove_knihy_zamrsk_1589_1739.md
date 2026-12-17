# Sonda: Pozemkové knihy České Petrovice (`SOA Zámrsk`, `1589–1881`)

> **Epistemický status:** Celý fond `Zámrsk archív/Pozemkové knihy` (`509` stran, `466 308` znaků TužkaOCR v1.14.0 `--domain handwritten --orientation auto`) byl ve 3 dávkách (`data/pozemkove/zamrsk_p1.json`, `zamrsk_p2.json`, `zamrsk_p3.json`) rozvrstven na přímá vizuální čtení originálních otočených skenů **`[doc]`** (`291` vizuálně ověřených snímků) a zbývající strojové výpisy **`[ocr-draft / TužkaOCR]`** (`218` snímků).
>
> **Celková bilance strukturovaných výstupů (`zamrsk_p1..p3.json`):**
> - **Dávka 1 (`zamrsk_p1.json`, sn. `1–170`, `1594–1686`):** `59` vizuálně ověřených snímků `[doc]` (`111` `[ocr-draft]`), `170` folií (`59` `[doc]` / `111` `[ocr-draft]`), `212` transakcí (`88` `[doc]` / `124` `[ocr-draft]`).
> - **Dávka 2 (`zamrsk_p2.json`, sn. `171–340`, `1589–1737`; kniha `12032` / inv. `15133` a kniha `12045` / inv. `15146`):** `156` vizuálně ověřených snímků `[doc]` (+ `14` pokračovacích stran), `60` folií (`60` `[doc]`), `198` transakcí (`198` `[doc]`). *(Ze sn. `225`, průvodního dopisu z r. `2021`, byly převzaty výhradně archivní signatury bez jakýchkoli osobních údajů.)*
> - **Dávka 3 (`zamrsk_p3.json`, sn. `341–509`, `1673–1881`; konec starší knihy & obnovené knihy z r. `1738`):** `76` vizuálně ověřených snímků `[doc]`, `47` folií (`21` `[doc]` / `26` `[ocr-draft]`), `167` transakcí (`64` `[doc]` / `103` `[ocr-draft]`).
> - **Celkem napříč korpusem:** **`291` vizuálně ověřených snímků `[doc]`**, **`277` foliových celků (`140` `[doc]` / `137` `[ocr-draft]`)** a **`577` majetkových transakcí (`350` `[doc]` / `227` `[ocr-draft]`)**.
>
> **Technická poznámka:** Snímky pozemkových knih byly fotografovány naležato (otočené o 90° proti směru hodinových ručiček). Automatická orientace `--orientation auto` v kombinaci s ASCII stagingem v `tools/tuzka_ocr_pipeline.py` přečetla všech `509` stran za `14 min 20 s`, přičemž pro vizuální kontrolu `[doc]` v `Stage 2` byly klíčové snímky dočasně otočeny o 90° vpravo.

---

## 1. Časové rozložení a hlavní zjištění

Celý korpus `Zámrsk archív/Pozemkové knihy` (`509` snímků, knihy velkostatku Kyšperk pro obec České Petrovice / *Wes Petrowicze Czeske*) zachycuje **předkatastrální a raně novověké převody selských gruntů, rychty, tří vodních mlýnů, zahrad a chalup** od sklonku `16.` až do druhé poloviny `19.` století:

- **Časový rozsah v korpusu:** `1589–1881` (`1589–1738` ve starších knihách; `1738–1881` v obnovených pozemkových knihách *Baurender Theil* a *Gärtner, Challuppner und Häußler* založených za hraběte Johanna Wenzla z Bredy).
- **Těžiště zápisů podle dekád v rané vrstvě (`1600–1739` `[ocr-draft]`):**
  - `1580s`: `1` · `1600s`: `26` · **`1610s`: `229`** · **`1620s`: `155`** · `1630s`: `69` · `1640s`: `61` · `1650s`: `80` · `1660s`: `50` · **`1670s`: `127`** · **`1680s`: `202`** · **`1690s`: `289`** · **`1700s`: `268`** · **`1710s`: `221`** · **`1720s`: `188`** · **`1730s`: `219`**.
- **Nejstarší přímé zápisy v knihách:**
  - **`1589`** (`zamrsk_p2.json`, kniha č. `12032` `[doc]`): zahrada a nejstarší předkatastrální vrstva od r. `1589` (`Martin Fagner / Wagner` kupuje zahradu od `Šimona Fogta`, srov. též `IMG_0336.JPG`).
  - **`1594`** (`IMG_0159.JPG` / sn. `2` v `p1`, **Wes Petrowicze Czeske — Jíra Wopnar** `[doc]`): koupě gruntu od Matyáše Valentina ještě před spolehlivým nástupem bartošovických matrik (`1594`/`1597`, sign. `2-8336`).
- **Řečový charakter pramene:** Záznamy z konce 16., celého 17. a první třetiny 18. století jsou vedeny **výhradně česky** (navzdory převážně německým příjmením hospodářů — *Adler, Wagner, Schroller, Hoffman, Weber, Lux, Pacha, Pögl, Exler, Rapuda*); v mladších zápisech po r. `1720` a zejména v obnovených knihách od r. **`1738`** převládá němčina.

---

## 2. Klíčové `[doc]` objevy a paleografické opravy (`Stage 2`)

Přímá vizuální kontrola `291` snímků odstranila zásadní chyby předběžného OCR a propojila řadu folii s konkrétními čísly popisnými (`čp.`):

### 2.1 Paleografická oprava `Adam Luks` vs. `Adam Ruth` (`1618`) a další `[doc]` korekce
- **`IMG_0309.JPG` / sn. `151` (`zamrsk_p1`, `1618–1623` `[doc]`):** Vizuální revize v plném rozlišení prokázala, že předběžně čtený *„Adam Ruth“* od *„Šimona Šolce“* (`1618`) zní ve skutečnosti **`Adam Luks`** od **`Symona Göble`** (`87` kop míš.). Ihned následující zápis (`1619`, závdavek `36` kop, splátky `1620–1623`) potvrzuje nákup **`Michela Rapudy`** (shoda se vzácným rodem *Rapuda* v Soupisu poddaných `1651`).
- **Opravy letopočtů a jmen v `p1` (`[doc]`):**
  - sn. `111`: OCR `Corenes Beiman` (`1660`) → **`Lorencz Reiman`** (`1668`, po nebožtíku Jiřím Luxovi).
  - sn. `147`: OCR `sbog` → **`1669`** (`Tomass Ssin` po Janovi Epplovi).
  - sn. `156`: OCR `Lihiegy` → **`na wsy ležiczy`** (mlýn `čp. 9`).
  - sn. `169`: OCR `1603` → **`1602`** (`Walentin Heuwer` kupuje zahradu od `Rapudy` za `9` kop míš. hotových).
- **Opravy letopočtů, jmen a `čp.` v `p3` (`[doc]`):**
  - sn. `385`: Celá strana přeškrtnuta křížem a označena písařem jako omyl (*„Ale wona zasýse žiadna gest omyl“*).
  - sn. `445`: OCR `1741` → **`1737`** (`Jozeff Schmok`).
  - sn. `456–467`: Horní papírová záložka `N 116 / N 118` byla v OCR omylem vtažena do průběžného textu.
  - sn. `469`: OCR `1796` → **`1736`** (`Joseff Szoltz` kupuje mlýn od otce `Gottfrieda Szolcze`, pravděpodobně `čp. 143`).
  - sn. `495`: OCR `1842` → **`1847`** (`Josef Wagner` kupuje `čp. 69` za `3 080` fl. C.M.).
  - sn. `506`: OCR podruhé chybně četlo `No Cons. 33`, na originálu jsou oba zápisy jednoznačně **`No Cons. 83`** (`1817`, `Franz Pacha`).

### 2.2 Tři obecní vodní mlýny (`Horní`, `Prostřední`, `Dolní`) & `Mühle No. 152` `[doc]`
Pozemkové knihy poprvé systematicky dokládají existenci a posloupnost obecních mlýnů před r. `1771`:
1. **`čp. 9` (mlýn na vsi, sn. `156–158`, `1609–1630` `[doc]`):** *Symon Hendrych* (dříve *Michal Ludwík*) → `1609` *Jan Neymon z Těšína* (`74` kop míš.) → `1610` *Martin Appel* (`63` kop) → `1620` *Jakub Krčmář* (od *Jakuba Langera*, `96` kop míš.) → `1630` *Tobias Haßler*.
2. **`Mühle No. 152` — Horní mlýn (`čp. 152`, sn. `364–365`, `1720` `[doc]`):** Dne `1. 1. 1720` koupil **`Joseph Scholtz`** od svého otce **`Sallomona Scholtze`** zahradu s nově vystavěným mlýnem (povoleno vrchností na vlastní supliku; stavební náklady `238` fl. `39` kr., prodej dekretem za `200` fl.). Jednoznačnou identifikaci s **`čp. 152`** potvrzuje dochovaná papírová záložka **`Mühle No. 152`** na sn. `365`! *(Pravděpodobným raným předchůdcem druhého obecního mlýna je i koupě mlýna **Jiříkem Bartošem** od Lorencze Klímy r. `1606` na sn. `162` `[doc]` a mlynář **Michal Krejčí** z Brašdorfu r. `1625` na sn. `163` `[doc]`, doložený v Soupisu `1651`.)*
3. **Přední / Dolní mlýn (*Vordere Mühl / Mleyn dolnj*, sn. `470–474`, `1690–1735` `[doc]`):** `1690` *Hanss Henrich Müller* od vrchnosti (`70` kop míš.) → `1691` *Hannss Leeder* → `1698` **`Georg Heinrich`** *(„ein freyer Mensch“ — přijat jako svobodný mlynář s 3letou lhůtou na rozmyšlenou před poddáním se vrchnosti)* → `1735` syn *Francz Heinrich* (`Mleyn dolnj` za `110` kop).
4. **Mlýnec (kandidát `čp. 143`, sn. `468–469`, `1685–1736` `[doc]`):** `1685` *Gottfried Szolcz* (`50` kop) → `14. 3. 1736` syn *Joseff Szoltz* (`90` kop se srážkou `40` kop za sešlé stavení; v Repertoriu `23-1` je *Franciscus Scholtz, molitor* na starém č. `110` → novém `143`).
5. **Souhrnný stav všech tří mlýnů v rejstříku r. `1738` (`sn. 499`, fol. `288–302` `[doc]`):** *Die Mahl-Mühlen* — **`Caspar Scholtz`** (*ober mühler*, fol. `288`), **`Nicolaus Prauß`** (*mitler mühler*, fol. `296`), **`Anton Scholz`** (*unterer*, fol. `302`).

### 2.3 Konkurzní prodej `Schroller → Urban` (`1731`) a panské výhrady `[doc]`
- **Konkurz gruntu po Janu Schrollerovi (`2. 12. 1731`, sn. `254–259` `[doc]`):** **`Hanns Urban`** koupil zadlužený selský grunt č. `5` po *Hanßu Schrollerovi* (vdova *Susanna Peschkin*) v konkurzní dražbě za `190` fl. rh. + `32` fl. `37` kr. `1½` d. za movitosti. Zápis obsahuje detailní seznam věřitelů z Českých Petrovic i okolních vsí a na sn. `259` výslovnou **vrchnostenskou výhradu bílého pískovcového lomu**.
- **Rychta a úleva hraběte Kolowrata (`1682–1713`, sn. `244–251` `[doc]`):** Bývalá rychta (*Lorencz Kytner* `1682` po rychtáři *Adamu Wagnerovi* za `162` kop → *Sallomon / Petter Ssolcz* `1696`) s červenou poznámkou `N= 19 / 33` a listinou oddlužení / propuštění od hraběte Leopolda Kolowrata z r. `1713` (`sn. 249`). Srovnáním se sn. `16` (`p1`) navazuje nejstarší rychta a krčma i na `čp. 112` (staré č. `19/83`, v r. `1771` šenk *Caupo Ezzel*).

### 2.4 Obnova pozemkových knih z r. `1738` a dlouhé linie `čp. 69 / 155` a `čp. 83` `[doc]`
V roce **`1738`** nechal kyšperský majitel **Johann Wentzl hrabě z Bredy** založit dvojici nových německy psaných pozemkových knih (*Verneuertes Grundt-Buch der Gemeinde Pettersdorf*):
1. ***Baurender Theil* (sedláci a pololáníci, sn. `477–497`, `1738–1881` `[doc]`):**
   - Přehledový rejstřík sedláků z r. `1738` (`sn. 479–481`) s pozdějšími dopisy čísel popisných (`čp. 28, 48, 69, 90, 99, 103, 113, 119, 121, 128`).
   - **203letý souvislý řetězec statku `čp. 69` (staré č. `50`, sn. `482–496`, `1678–1881` `[doc]`):** *Mathes Adler* (`1678/1717`) → *Caspar Adler* (`1738`, `50` kop) → *Petter Adler* (`1753`, `100` fl.) → *Johann Adler* (`1798`, `600` fl., výslovně uvedeno staré `N. 50`) → *Damian Adler* (`1823`, `650` fl. C.M.) → *Theresia & Franz Felzmann* (`1838`, `2 160` fl. C.M.) → *Josef Wagner* (`1847`, `3 080` fl. C.M.) → *Franz & Ludwina Wagner* (`1866`, `3 200` fl. ö.W.). Záznam zmiňuje i oddělení pozemků k chalupám `čp. 63` a `64` (`1823–1826`).
   - **Vznik usedlosti `čp. 155` (`1863–1881`, sn. `497` `[doc]`):** **`Anton Wagner`** získal od *Josefa Wagnera* z `čp. 69` oddělený díl statku pro novou usedlost **`čp. 155`** za `3 000` fl. ö.W. (včetně parcelní aktualizace stabilního katastru k r. `1881`).
2. ***Gärtner, Challuppner und Häußler — der andere Theil* (sn. `498–509`, `1738–1858` `[doc]`):**
   - Kompletní rejstřík všech zahradníků, chalupníků a podruhů z r. `1738` (`sn. 499–503`) s pozdějšími dopisy `N.C.` pro více než `41` zmapovaných domů (`čp. 3–147`).
   - **183letý řetězec chalupy `čp. 83` (sn. `504–509`, `1675–1858` `[doc]`):** *Walltin Exler* (`1675`) → *Johann Kittner* (`1736`) → *Wentzl Vogel* (`1738` obnova, `13` kop) → *Michael Adler* (`1744`, `14` kop) → *Anton Adler* (`1781`, `50` fl.) → *Franz Katzer* (`1806`, `200` fl.) → *Franz Pacha* (`1817`, `200` fl. B.Z.) → *Franz Partsch* (`1819`, `700` fl. W.W.) → pohledávka Franze Ullricha z Celného `1858`.

---

## 3. Další vizuálně ověřené zápisy raných gruntů (`[doc]`)

1. **`IMG_0159.JPG` / sn. `2` (`1594–1615`, *Jíra Wopnar → Valentin Pögl*) `[doc]`:** Koupě gruntu r. `1594` od Matyáše Valentina (`45` kop míš.) a převod r. `1615` na *Valentina Pögla* za `150` kop míš. se soupisem inventáře (ozimé žito, oves, len, sláma, seno, kráva, koza, slepice, hnojné vidle).
2. **`IMG_0211.JPG` (`1628–1640`, *Michel Reinelt* a *Jan Hofman*) `[doc]`:** Přeškrtnutý vklad *Michela Reinelta* (`3. 11. 1628`, `32` kop míš.) a koupě *Jana Hofmana* od Balczara Hoffmana (`1632`, `100` kop míš., splátky do `1640`).
3. **`IMG_0169.JPG` / sn. `11` & sn. `233–243` (`1681–1734`, *Schrollerovi — čp. 1*) `[doc]`:** *Adam Šroller* (`25. 2. 1681` po Frydrychovi Šrollerovi, `79` kop) a paralelní vklad *Krystofa Schrollera* (`25. 2. 1685`, `40` kop) → *Krystyan Schroller* (`1711`) → *Joseff Schroller* (`1734`), navazující na jádrový selský grunt **`čp. 1`**.
4. **Novostavby na obecní půdě (*auf der Gemein*, `1729–1737`, sn. `456–467, 475–476` `[doc]`):** Dvanáct listů zachycujících zástavbu obecní půdy (*Georg Schmok, Gottfriedt Waagner, Brigitta Adlerin, Maria Adlerin, Kristof Essler, Kristian Lux, Jozef Lux, Joseph Essler*) z rozkazu vrchnosti v letech `1729–1737`.

---

## 4. Výběr raných transakcí (`[ocr-draft / TužkaOCR]`)

V nekolacionovaných pasážích `p1` a `p3` (`227` transakcí `[ocr-draft]`) vystupují dále tyto orientační milníky před r. `1771`:
- `IMG_0281.JPG` (`1605`): **Matouš Lux** koupil grunt od **Walenty Ludwíka** za `90` kop míš. `[ocr-draft]`
- `IMG_0338.JPG` a `IMG_0374.JPG` (`1607`): **Jiřík Korboch** a **Lorenc Blümel** koupili zahrady od **Kryštofa Adlera** `[ocr-draft]`
- `IMG_0245.JPG` (`1614`): **Michal Adler** koupil grunt od otce **Jiříka Adlera** za `54` kop míš. `[ocr-draft]`
- `IMG_0296.JPG` (`1630`): **Michl Wagner** koupil grunt od **Jiříka Krčmáře** `[ocr-draft]`
- `IMG_0207.JPG` (`1648`): **Václav Adler** koupil grunt od **Šimona Heřmana** za `36` kop `[ocr-draft]`
- `IMG_0350.JPG` (`1655`): **Jan Wagner** koupil chalupu vystavěnou na gruntě **Jana Adlera** od **Martina Webera** `[ocr-draft]`
- `IMG_0229.JPG` (`1673`): **Jiřík Adler** koupil zpustlý grunt po **Michalu Steinerovi** *(doklad poválečného zpustnutí)* `[ocr-draft]`
- `IMG_0366.JPG` (`1674`): **Jonáš Adler** koupil chalupu od Jiříka Steinera za `83` kop `[ocr-draft]`
- `IMG_0330.JPG` (`1676`): **Matěj Adler** koupil chalupu od **Wácslava Ulrycha** za `163` kop `[ocr-draft]`
- `sn. 392` (`1681–1690`): zaniklá chalupa se zápisem *„Gest Půgta a Cassirowana“* `[ocr-draft]`

---

## 5. Zastoupení rodových příjmení v pozemkových knihách (srovnání se Soupisem `1651` a matrikami `1591–1784`)

| Příjmení | Snímky v Zámrsku (`ocr-draft`) | Časový rozsah v Zámrsku | Výskyt v `Soupis 1651` | Nejstarší matrika (`1591–1784`) |
|---|---:|---|---:|---|
| **Adler** | `80` str. | `1606–1842` | `21` osob | `2-8336` (`1591`) |
| **Wagner** | `77` str. | `1589–1881` *(čp. 69/155 `[doc]`)* | `12` osob | `2-8336` (`1593`) |
| **Pacha** | `47` str. | `1609–1819` *(čp. 83 `[doc]`)* | `4` osoby | `83-1` (`1654`) |
| **Langer** | `29` str. | `1607–1842` | `5` osob | `83-1` (`1657`) |
| **Schroller** | `28` str. | `1633–1734` *(čp. 1 `[doc]`)* | `6` osob | `2-8336` (`1597`) |
| **Hoffman** | `26` str. | `1610–1733` | `8` osob | `2-8336` (`1597`) |
| **Weber** | `25` str. | `1613–1731` | `14` osob | `2-8336` (`1592`) |
| **Schön** | `25` str. | `1613–1835` | `4` osoby | `83-1` (`1656`) |
| **Herrmann** | `21` str. | `1618–1724` | `5` osob | `83-1` (`1654`) |
| **Šolc / Scholz** | `17` str. | `1618–1823` *(mlýny 143/152 `[doc]`)* | `6` osob | `2-8336` (`1601`) |
| **Payer / Beier** | `11` str. | `1680–1819` | `4` osoby | `83-1` (`1666`) |
| **Exler / Esler** | `11` str. | `1645–1709` *(čp. 83 1675 `[doc]`)* | `15` osob | `83-1` (`1654`) |
| **Postler** | `10` str. | `1613–1728` | `2` osoby | `83-1` (`1657`) |
| **Lux / Luks** | `9` str. | `1605–1721` *(+Adam Luks 1618 `[doc]`)* | `13` osob | `2-8336` (`1598`) |
| **Hanik** | `9` str. | `1608–1623` | `3` osoby | `2-8336` (`1598`) |
| **Blümel** | `6` str. | `1607–1727` | `3` osoby | `2-8336` (`1592`) |
| **Rapuda** | `5` str. | `1602–1650` *(1602 & 1619 `[doc]`)* | `5` osob | *(v matrikách zatím nedoloženo)* |
| **Vogel** | `5` str. | `1651–1744` *(čp. 83 1738 `[doc]`)* | `3` osoby | `2-8336` (`1594`) |

> **Integrace do portálu:** Zmapované `[doc]` zápisy z `data/pozemkove/zamrsk_p1..p3.json` jsou napojeny do časových os a dokumentů příslušných usedlostí v `data/houses.js` (včetně `čp. 1, 9, 69, 83, 112, 143, 152, 155` a domů z rejstříku r. `1738`); raně novověké převody bez dat narození však záměrně **nevstupují** do shlukování osob v `cluster_dataset.js`.
