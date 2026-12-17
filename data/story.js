// ==========================================================================
// PŘÍBĚH OBCE ČESKÉ PETROVICE (BÖHMISCH PETERSDORF)
// Kapitoly I.–X., archivní zajímavosti a hloubkové badatelské sondy
// Epistemické zakotvení dle docs/*.md, data/archival_sources.json a Soudni pre/
// ==========================================================================

const storyData = {
  title: "Příběh Českých Petrovic (1511–2026)",
  subtitle: "Hraniční ves na česko-moravsko-kladském pomezí od nejstarších zemských sporů a bartošovických matrik přes éru tkalců a meziválečných menšin až po osudy roku 1945.",
  stats: [
    { label: "První matriční & pozemkový doklad", value: "1589 / 1594", detail: "Zámrsk od 1589 [doc] • Matrika 2-8336 od 1594/1597 (153+37)" },
    { label: "Kompletní matriční korpus (18 sv.)", value: "11 638 zápisů", detail: "5 předfarních (2 659) + 13 nově indexovaných (8 929 [doc] / 50 sporných / 0 [ocr-draft])" },
    { label: "Maximum obyvatel (1880)", value: "882 obyv.", detail: "1869: 868 přít. (1 021 celk.) • 1880: 869 přít./882 ČSÚ • 1890: 876 • 1900: 657 [doc]" },
    { label: "Plně přepsané sčítání 1910 & 1921", value: "531 / 467 os.", detail: "1910 PO/PZ (531 + 92 nepř.) • 1921 (143 archů: 392 DE / 70 CS / 5 ciz.) [doc]" },
    { label: "Kroniky & Pozemkové knihy", value: "632 + 577 ud.", detail: "Kroniky: 595+37 ud. (162 čp. <=1945) • Zámrsk: 350 [doc] + 227 [ocr-draft]" },
    { label: "Katastrální výměra & RÚIAN", value: "629,83 ha", detail: "105 stávajících + 55 zaniklých čp. ≤ 160 (1 777 parcel)" }
  ],
  chapters: [
    {
      id: "kap1_trojmezi",
      number: "I.",
      era: "1511–1633",
      category: "Hranice & prameny",
      badge: "Trojmezí Čech, Moravy a Kladska",
      title: "Horské pomezí na mapách 16. století a zemské desky",
      image: "assets/maps/mapa_1561_helwig.jpg",
      imageCaption: "Helwigova mapa Slezska (1561, vyd. Ortelius [1579]) v Mollově sbírce MZK zachycující pomezí Kladska, Čech a Moravy.",
      secondaryImage: "assets/archives/mzd2_1531_silperk_prodej_p346.jpg",
      secondaryImageCaption: "Zemské desky olomoucké II (prodej Šilperka r. 1531, ZDO XXIII fol. 7; ed. MZD II, s. 268 č. 40).",
      summary: "Nejstarší kontext území tvoří vrchnostenské a hraniční spory na pomezí Kladska (Mittelwalde), východních Čech (Králíky) a severní Moravy v 16. století [doc][ed].",
      paragraphs: [
        "Území budoucích Českých Petrovic leží na rozvodní a pohraniční ose mezi Orlickými horami, údolím Divoké Orlice (Zemská brána) a Kladskem (Kamieńczyk / Mittelwalde). Právě poloha na styku Kladského hrabství (Mittelwalde – rod von Tschirnhaus), východočeského králického výběžku (páni ze Žampachu, od r. 1577 Zdeněk z Valdštejna) a severomoravských panství Šilperk, Šumperk, Kolštejn a Ruda nad Moravou vyvolala v 16. století řadu hraničních a poddanských sporů.",
        "Kritické edice Moravských zemských desek olomouckých (MZD II: r. 1511 č. 79 Jan ze Zvole a z Goldštejna; r. 1531 ZDO XXIII fol. 7, ed. s. 268 č. 40 prodej Šilperka) i fondy MZA Brno (A 3 Stavovské rukopisy, B 10 kt. 79 Tschirnhaus, G 154 inv. č. 76 Mittelwalde) dokládají správu a spory v pohraničí [ed][inv]. Kartografický obraz horského sedla pak postupně zpřesnily tisky Martina Helwiga (1561 / [1579]), Pavla Fabricia (1569/1573) a Jana Amose Komenského ([1633]) [doc]."
      ],
      links: [
        { label: "Mapa 1561–1633 v Atlasu", action: "openMapSection" },
        { label: "Studie trojmezí (.md)", action: "openReferencesSection" }
      ]
    },
    {
      id: "kap2_bartosovice_1591",
      number: "II.",
      era: "1591–1705",
      category: "Nejstarší rody",
      badge: "Bartošovice & Lukavice",
      title: "Nejstarší matriční doklady Petersdorfu (1591–1702) a Berní rula 1654",
      image: "assets/archives/matrika_2_8336_1596.jpg",
      imageCaption: "Matrika farnosti Bartošovice v Orlických horách, sign. 2-8336 (1591–1624): 153 ověřených zápisů 'p./P.' (od r. 1594) + 37 sporných vč. r. 1591 'Pitzßdorff'.",
      secondaryImage: "assets/archives/matrika_83_2_petersdorf.jpg",
      secondaryImageCaption: "Lukavická matrika sign. 83-2 (sn. 6, 7. 2. 1672): německý sňatek dcery Eliase Khitnera 'Von Bihnisch pettirsdorff' pod nekořským kostelem i oddavky v petrovickém chrámu (1673).",
      summary: "Kompletní přepis bartošovické matriky 2-8336 (190 záznamů) a obou lukavických knih 83-1 (334 záznamů) a 83-2 (839 záznamů) přináší celkem 1 363 nejstarších zápisů před r. 1705 a přes 150 dokladů místního chrámu i školy dávno před r. 1734 [doc][lit].",
      paragraphs: [
        "Nejstarší dochované matriční zápisy pocházejí z bartošovické matriky sign. 2-8336 (1591–1624): kompletní přepis všech 97 snímků přinesl 153 ověřených zápisů [doc] (86 Z, 58 N, 9 O) a 37 sporných (vč. 27 úmrtí 1591–1593 pod hlavičkou 'Pitzßdorff'). Již roku 1594 v pohřbech (sn. 7) a roku 1597 ve křtech (sn. 28 hned před zápisem B. 1. Batzdorf) se spolehlivě odděluje značka p./P. (Petersdorf), později výslovně psaná 'Vom Behmischen Pittersdorff' (1616, 1620) a 'zum Behmisch Pettersdorff' (1621) s předbělohorským ženatým farářem Tobiasem Egenhofferem (1621–1622) [doc].",
        "Navazující lukavické matriky sign. 83-1 (1646–1671, 114 snímků -> 334 zápisů: 216 N, 71 O, 47 Z) a sign. 83-2 (1672–1702, komplet 281 snímků -> 839 zápisů: 454 N, 129 O, 256 Z) přidaly celkem 1 173 česky i latinsky psaných záznamů ('Zpetrowicz / de Petrowicz / Von Bihnisch pettirsdorff') a přinesly zásadní objev: v nepřetržitém sledu více než 150 zápisů z let 1655–1702 stál v obci starší chrám (83-1: 18 O od 5. 4. 1655 + 34 Z od 12. 1. 1663; 83-2: 34 O + 64 Z 'w Kostele Petrowskym / Wchramů paně Petrowskem') téměř 80 let před stavbou r. 1734! Současně potvrzují kantory (Johannes Preceptor 1653, rektor Matis Langer 1657–†1669, kantor Joannes Georgius Wagner přebírající zápis 11. 3. 1702), rychtáře Adama Wagnera (†3. 4. 1672), hrobaře Michala Eßlera (†23. 2. 1672), mlynáře (Hanyk, Šolc, Hendrych 1686) i demografické vlny 1669–1672, 1685–1687 a 1692–1696 v epoše po Berní rule (1654, cca 56–57 usedlíků [lit])."
      ],
      links: [
        { label: "Matriční rejstřík 1591–1784", action: "openParishTab" },
        { label: "Katalog 18 matrik", action: "openGuideTab" }
      ]
    },
    {
      id: "kap3_kostel_lokalie",
      number: "III.",
      era: "1705–1857",
      category: "Sakrální správa",
      badge: "Kostel sv. Petra a Pavla",
      title: "Barokní kostel (1734), samostatná lokálie (5/1784) a Repertorium 23-1",
      image: "assets/archives/matrika_109_1_1734_petersdorf.jpg",
      imageCaption: "Matrika Nekoř sign. 109-1 (1705–1753, sn. 121 z března–dubna 1735): celkem 899 ověřených křtů, zápisy celníků, kantorů i kostelníka po r. 1734 [doc].",
      secondaryImage: "assets/archives/matrika_109_2_petersdorf.jpg",
      secondaryImageCaption: "Závěrečná dvoustrana Českých Petrovic v nekořské matrice 109-2 (sn. 134, 28. 12. 1769 vs. leden 1770) – přechod pod vlastní křestní knihu 23-1.",
      summary: "V letech 1705–1784 byla ves přifařena pod Nekoř (109-1 přinesla 899 křtů 1705–1753, navazující 109-2 pak 397 křtů 1753–1769); barokní kostel sv. Petra a Pavla byl dostavěn r. 1734 a od května 1784 vznikla lokálie [doc][ed].",
      paragraphs: [
        "Od října 1705 do dubna 1784 patřily České Petrovice pod farnost Nekoř (sign. 109-1 až 109-15); již titulní list matriky 109-1 z roku 1705 výslovně uvádí filiální chrám ‚Sanctorum Aplorum Petri, & Pauli Petersdorffii‘ a dne 10. 12. 1705 začínají české zápisy ‚wsse z czeských Petrowicz‘ [doc]. Kompletní vytěžení obou nekořských křestních matrik přineslo celkem 1 296 ověřených křtů: 899 dětí v knize 109-1 (1705–1753; od srpna 1716 latinsky; doloženi celníci J. Scholtz †1734, A. Seiffert 1736–38 a F. Schoker 1743–52, kostelník J. Schroller 1735, kantoři A. Ruprecht 1728–41, F. Katzer 1742 a J. Wagner 1736–52, rychtáři i dolní mlynář ‚in büsenmühl‘) a 397 dětí v knize 109-2 (12. 10. 1753 – 28. 12. 1769 na sn. 134), odkud od ledna 1770 plynule navazuje samostatná petrovická křestní kniha sign. 23-1 za účasti kaplana P. Andreae Güntnera [doc]. Nynější barokní kostel sv. Petra a Pavla (ÚSKP rejstř. č. 34598/6-4044, kat. č. 1000146326_0001) byl podle Sommerovy topografie (1836) dostavěn obyvateli r. 1734 na místě staršího chrámu doloženého od r. 1655 [ed].",
        "V rámci josefínských reforem byla v květnu 1784 zřízena samostatná lokálie České Petrovice pod patronátem velkostatku Kyšperk (povýšená roku 1857 na samostatnou farnost). Zdejší duchovní správce P. Franz Leo Kožischek(?) doplnil v matrice 23-1 klíčové abecední Repertorium převádějící stará domovní čísla na nová po přečíslování 1805/1806, které na sn. 28 matriky zemřelých 23-5 přesně datoval lokalista P. Joseph Ullrich [doc]."
      ],
      links: [
        { label: "Matriční rejstřík 1591–1784", action: "openParishTab" },
        { label: "Kostel na mapě (st. p. 57)", action: "openHouse_kostel_sv_petra_a_pavla" },
        { label: "Profily duchovních", action: "openPeopleSection" }
      ]
    },
    {
      id: "kap4_precislovani_1805",
      number: "IV.",
      era: "1805–2026",
      category: "Domovní čísla & Katastr",
      badge: "Konkordance čp. & Katastr",
      title: "Přečíslování domů (1805/1806) a půdní fond k. ú. 622702 (629,83 ha)",
      image: "assets/archives/matrika_23_5_1806_umrti.jpg",
      imageCaption: "Matrika zemřelých sign. 23-5 (sn. 28, r. 1806) – explicitní poznámka lokalisty Josepha Ullricha o přechodu ze staré na novou konskripci.",
      secondaryImage: "assets/archives/matrika_23_1_1771_cp.jpg",
      secondaryImageCaption: "Matrika sign. 23-1 (1771) – zavedení nejstarších popisných čísel v údolí Petrovic.",
      summary: "Pozdně osvícenské přečíslování 1805/1806 změnilo adresy většiny stavení; dnešní katastr 622702 v RÚIAN 2026 zahrnuje 629,83 ha a 1 777 parcel [doc][inv].",
      paragraphs: [
        "Kritické srovnání matriky 23-1 (1771–1784) a úmrtní knihy 23-5 (sn. 28, r. 1806) dokazuje, že zatímco jádrový statek čp. 1 (Schroller/Umlauf) si číslo ponechal, desítky domů ve středu a východní části změnily číslo — například staré čp. 25 přešlo na nové čp. 40 [doc]. Bez této konkordance by badatelé zaměnili odlišné usedlosti.",
        "Podle přesných vektorových dat ČÚZK RÚIAN 2026 zaujímá k. ú. České Petrovice (622702) rozlohu 629,83 ha v 1 777 parcelách [inv] (v letech 1921 a 1949 činila úřední výměra 627 ha; barevné císařské otisky Stabilního katastru z r. 1840 v ÚAZK čekají na badatelské stažení). Dnešní půdní skladbě vévodí trvalé travní porosty (237,48 ha, 37,71 %), lesy (175,87 ha, 27,92 %) a orná půda (154,69 ha, 24,56 %)."
      ],
      links: [
        { label: "Konkordance čp. 1–160", action: "openMapSection" },
        { label: "Graf struktury půdy RÚIAN", action: "openDemographySection" }
      ]
    },
    {
      id: "kap5_tkalci_1869_1900",
      number: "V.",
      era: "1836–1900",
      category: "Hospodářský rozkvět",
      badge: "Sčítání 1869–1900",
      title: "Éra domáckých tkalců a demografický vrchol (882 obyvatel v r. 1880)",
      image: "assets/archives/scitani_1869_cp152_mlyn.jpg",
      imageCaption: "Sčítání lidu 1869 – čp. 152 (mlýn Alexander Lux, sn. 342): prázdný v okamžiku sčítání.",
      secondaryImage: "assets/archives/scitani_1869_cp27_skola.jpg",
      secondaryImageCaption: "Obecná škola čp. 27 ve sčítání 1869 (sn. 75–76) – učitel Andreas Faltus a česká chovanka Marie Chaloupková.",
      summary: "V 2. polovině 19. století dosáhly České Petrovice vrcholu zalidnění (882 osob r. 1880); kompletní [doc] přepis operátů 1869–1900 (3 768 záznamů) zachycuje tkalcovskou éru i zlom na přelomu století [doc][ed].",
      paragraphs: [
        "Od Sommerova stavu 153 domů a 842 obyvatel (1836) stoupalo zalidnění přes 869 obyvatel (1869) až k historickému maximu 882 obyvatel roku 1880 (v dochovaných arších [doc] 869 přítomných a 246 nepřítomných) a 876 obyvatel roku 1890 [doc][ed]. Kompletní 100% [doc] přepis všech 1 645 snímků sčítání 1869–1900 (3 768 zapsaných osob v 156–143 domech vč. fary čp. 25, školy čp. 27 a mlýna čp. 152) odhaluje výraznou převahu povolání Lohnweber (námezdní tkadlec) i stovky dočasně či trvale nepřítomných sezonních dělníků [doc].",
        "Na přelomu století však nastal v důsledku krize ručního tkalcovství a odchodu mladých sil za prací do vnitrozemí či Pruska prudký úbytek: roku 1900 měla obec již jen 657 přítomných obyvatel (+ 57 nepřítomných) ve 143 obydlených domech (151 domů dle Seznamu míst, -219 osob za desetiletí), roku 1910 pak 531 přítomných [doc][ed]."
      ],
      links: [
        { label: "Dlouhodobý graf 1654–2026", action: "openDemographySection" }
      ]
    },
    {
      id: "kap6_revize_1910",
      number: "VI.",
      era: "1910",
      category: "Jazyková politika",
      badge: "3 vrstvy inkoustu 1910",
      title: "Sčítání lidu 1910 (PO/PZ): třívrstvá korekce jazyka a hospodářská zvířata",
      image: "assets/archives/scitani_1910_po_s10.jpg",
      imageCaption: "Sumární arch PO 1910 (snímek 10, čp. 142–160 a součty) se zřetelným přepisem jazykových rubrik černým a fialovým inkoustem.",
      secondaryImage: "assets/archives/scitani_1910_pz_s02.jpg",
      secondaryImageCaption: "Přehled zvířectva 1910 (PZ, sn. 2) – podrobná evidence skotu (272 ks), koz (127), prasat (167 úř. / 170 skut.) a drůbeže (797 úř. / 803 skut.).",
      summary: "Kompletní přepis archů PO/PZ 1910 odhalil 531 přítomných obyvatel, 92 nepřítomných a 3 barevné revizní vrstvy obcovací řeči [doc].",
      paragraphs: [
        "Zvláštností dochovaného sumáře Přehledu obyvatelstva z 31. 12. 1910 jsou dochované tři vrstvy revizního zápisu obcovací řeči (Umgangssprache): původní náčrt vykazoval 491 německé a 37 české řeči, mezikorekce 492 DE / 36 CS a finální inkoustová revize stvrdila poměr 487 německé, 41 české a 3 cizozemci (celkem 531 přítomných + 92 nepřítomných) [doc].",
        "Vedle demografie podává Přehled zvířectva (PZ, vč. podčísel 1a–74a) přesný obraz horského samozásobitelského hospodářství: chovalo se zde 272 kusů skotu (z toho 153 krav), 25 koní pro potah a polní práce, 127 koz (‚kráva chudých‘ v tkalcovských chalupách), 167 úředně vykázaných (skutečně sečteno 170) prasat a 797 úředně vykázaných (skutečně 803) kusů drůbeže [doc]."
      ],
      links: [
        { label: "Analýza 3 vrstev 1910", action: "openDemographySection" },
        { label: "Přehled dobytka podle čp.", action: "openMapSection" }
      ]
    },
    {
      id: "kap7_tisk_turistika",
      number: "VII.",
      era: "1898–1937",
      category: "Tisk & Turistika",
      badge: "MUDr. Moravec & Kašparova chata",
      title: "Horský spolek, pašeráci, MUDr. Moravec (85 let) a Kašparova chata na Adamu",
      image: "assets/archives/tisk_1935_nase_mensiny_moravec_p114.jpg",
      imageCaption: "Rozhovor k 85. narozeninám českopetrovického rodáka MUDr. Josefa Moravce (*15. 8. 1850) v Našich menšinách (červenec 1935, s. 114).",
      secondaryImage: "assets/archives/tisk_1936_turisticky_hradecek_kasparova_chata.jpg",
      secondaryImageCaption: "Turistický Hrádeček (červen 1936) – otevření Kašparovy chaty KČST na Adamově vrchu.",
      summary: "Turistický průvodce z r. 1898 uvádí spolek B. D. O. a tři hostince; v červenci 1935 vzpomínal 85letý rodák MUDr. Josef Moravec a 21. 6. 1936 byla na Adamu otevřena Kašparova chata KČST [ed].",
      paragraphs: [
        "Německý průvodce Führer durch das Adler-Gebirge (1898, s. 21) popisuje ‚B.-Petersdorf‘ (876 obyv., 632 m n. m.) se sekcí horského spolku B. D. O. (předseda kameník Josef Pischel) a třemi hostinci: Josef Kroboth, J. Henseli (čp. 67) a K. Kalous (předchůdce u čp. 160), odkud cesta pokračovala ke kladskému Steinscholze [ed]. Dobové Národní listy (1890–1905) zároveň zachycují pašerácké přepady a srážky finanční stráže na hranici. Vzpomínkový rozhovor k 85. narozeninám slavného místního rodáka, lékaře a zemského poslance MUDr. Josefa Moravce (*15. 8. 1850) v Našich menšinách (1935) osvětluje česko-německou školu za učitele Ondřeje Faltuse [ed].",
        "Ve 30. letech se hřeben nad obcí stal významným turistickým i obranným cílem. Dne 21. června 1936 byla na svahu vrchu Adam (762 m n. m.) otevřena klubová Kašparova chata hradeckého odboru KČST (nákladem 91 211,20 Kč), zatímco od srpna 1936 v bezprostředním sousedství vyrůstala dělostřelecká tvrz Adam [ed][lit]."
      ],
      links: [
        { label: "Profil MUDr. J. Moravce", action: "openPeopleSection" },
        { label: "Dobový tisk v Referencích", action: "openReferencesSection" }
      ]
    },
    {
      id: "kap8_scitani_1921",
      number: "VIII.",
      era: "1921–1938",
      category: "První republika",
      badge: "143 archů & Menšinová škola",
      title: "První republika, pohraniční stráž a česká menšina (sčítání 1921)",
      image: "assets/archives/scitani_1921_cp160_straz.jpg",
      imageCaption: "Sčítací arch čp. 160 z 15. 2. 1921 (sn. 285): vrchní strážmistr František Šlesinger, tři podřízení strážci, Marie Pavlová a učitel Josef Gruber.",
      secondaryImage: "assets/archives/tisk_1923_nase_mensiny_p84.jpg",
      secondaryImageCaption: "Naše menšiny (30. 5. 1923, s. 84) – reportáž o přeložení strážmistra Šlesingra a sporu o českou menšinovou školu.",
      summary: "V únoru 1921 napočítal učitel a komisař Josef Gruber na 143 arších 467 obyvatel (392 DE, 70 CS, 5 ciz.), z nichž 6 Čechů bydlelo společně v čp. 160 [doc].",
      paragraphs: [
        "První československé sčítání lidu z 15. února 1921 (plně přepsaných všech 286 snímků / 143 archů pro čp. 1–160) zachycuje 467 přítomných obyvatel ve 130 obydlených a 13 neobydlených domech [doc]. Národnostní složení tvořilo 392 osob německé (83,9 %), 70 osob československé (15,0 %) a 5 osob cizí státní příslušnosti (Lexikon 1924 potvrzuje úhrn 467 obyvatel: 70 čs., 391 něm., 1 jiná, 5 ciz.) [doc][ed].",
        "Významným ohniskem nové státní správy se stal dům čp. 160 (u Kalousových): vedle majitelky Emilie Kalousové zde bydleli 4 příslušníci Pohraniční finanční stráže v čele s vrchním strážmistrem Františkem Šlesingerem (legionářem od Bachmače), Marie Pavlová a učitel I. třídy Josef Gruber, jenž celé petrovické sčítání v terénu zapsal. Tisk Naše menšiny (30. 5. 1923) i civilní matriky OÚ Žamberk (sign. 6376, 8272) zachycují každodenní život i spory pohraniční obce [doc][ed]."
      ],
      links: [
        { label: "Rejstřík všech 467 obyvatel", action: "openPeopleSection" },
        { label: "Laboratoř clusterů", action: "openClusterLink" }
      ]
    },
    {
      id: "kap9_barinka_1938_1945",
      number: "IX.",
      era: "1938–1945",
      category: "Okupace & Odboj",
      badge: "Mnichov & Osud Františka Bařinky",
      title: "Zábor pohraničí (1938) a osud Františka Bařinky († 3. 5. 1945 na lodi Thielbek)",
      image: "assets/maps/mapa_1938_pomezi_detail.jpg",
      imageCaption: "Výřez z vojenské speciální mapy Žamberk (reambulace VZÚ 1938) s průběhem hranice a opevněného pásma u Českých Petrovic.",
      secondaryImage: "assets/archives/scitani_1921_cp7_koth.jpg",
      secondaryImageCaption: "Sčítací arch čp. 7 (1921, sn. 13) – usedlost Josefa a Emilie Kothových, k níž se v l. 1938–1939 vázal osud F. Bařinky.",
      summary: "V říjnu 1938 připadly České Petrovice k Německé říši; s čp. 7 byl v l. 1938–1939 spjat osud Františka Bařinky (*1911 Valašské Klobouky – †3. 5. 1945 loď Thielbek) [doc].",
      paragraphs: [
        "Po Mnichovské dohodě v říjnu 1938 byla obec připojena k Německé říši (Landkreis Grulich / Reichsgau Sudetenland) a čerstvě budovaná dělostřelecká tvrz Adam na jižním hřebeni padla bez boje do rukou wehrmachtu [ed][lit]. České pohraniční obyvatelstvo a státní zaměstnanci obec opustili.",
        "Hlubokým lidským dokladem válečné tragédie je archivně ověřený osud Františka Bařinky (*5. 1. 1911 ve Valašských Kloboukách čp. 476), obchodního příručího a vojína v záloze pěšího pluku 5 (SOkA Zlín, inv. č. 63) [doc]. Po pobytu u staveb opevnění (trasa Vrchlabí → Mladkov 10/1936, Dobrošov → Zlín 10/1937 [doc][lit]) žil a pracoval v letech 1938–1939 v Českých Petrovicích, kde měl vztah s Marthou Kothovou z čp. 7. Později při práci u firmy MIAG v Braunschweigu byl 25. 3. 1940 zatčen gestapem za protinacistické výroky (Heimtückegesetz), prošel koncentračními tábory Dachau (č. 21743) a Neuengamme (č. 4230) a 3. května 1945 zahynul při náletu na vězeňskou loď Thielbek v Lübecké zátoce (dosvědčeno třemi spoluvězni v soudním spisu M 2/45). Je pohřben v dánském Sandby na ostrově Lolland; r. 1946 obdržel Československý válečný kříž 1939 in memoriam [doc][ed]."
      ],
      links: [
        { label: "Profil Františka Bařinky", action: "openPeopleSection" },
        { label: "Dům čp. 7 na mapě", action: "openHouse_cp7" }
      ]
    },
    {
      id: "kap10_dosidleni_2026",
      number: "X.",
      era: "1945–2026",
      category: "Poválečný vývoj",
      badge: "Dosídlení & Současnost",
      title: "Poválečné dosídlení, zánik třetiny chalup a horské středisko Orlických hor",
      image: "assets/archives/tisk_1946_sokol_zpravy_p4.jpg",
      imageCaption: "Sokolské zprávy (4. 5. 1946, s. 4) – založení 104. jednoty Sokola dne 31. 3. 1946 na návrh předsedy správní komise J. Voksy, J. Kadiče a V. Flanderky.",
      secondaryImage: "assets/maps/mapa_2026_katastr_celek.jpg",
      secondaryImageCaption: "Katastrální celek k.ú. 622702 České Petrovice v r. 2026 se srovnáním původní osídlené osy a moderní rekreace.",
      summary: "Po odsunu klesl počet obyvatel ze 443 (1930) na 196 (1949) a 179 (1950); dnes má obec 157 stálých obyvatel (2026) a na mapě uchovává paměť 170 objektů [ed][inv].",
      paragraphs: [
        "Po květnu 1945 a následném vysídlení německého obyvatelstva klesl počet stálých obyvatel ze 443 osob (1930) na 196 v roce 1949 a 179 při sčítání roku 1950 (poválečné maximum 208 obyv. v r. 1961; moderní minimum 145 v r. 2011; k 1. 1. 2026 pak 157 obyvatel) [ed]. Nově příchozí osídlenci spolu se starousedlíkem Josefem Voksou z čp. 145 založili 31. 3. 1946 sokolskou jednotu [ed].",
        "Demografická proměna 2. poloviny 20. století se zřetelně otiskla do domovního fondu: z historické řady čp. 1–160 dnes v RÚIAN fyzicky stojí 105 stavení, zatímco 55 domů (zejména v okrajových a hřebenových polohách) zaniklo [inv]. Doplněna o 3 novější čp. (161–163), 6 rekreačních objektů č. ev. a kostel sv. Petra a Pavla tak mapa webu dokumentuje plných 170 objektů."
      ],
      links: [
        { label: "Interaktivní mapa 170 objektů", action: "openMapSection" },
        { label: "Ortofoto 1953–2022 na mapě", action: "openMapSection" }
      ]
    }
  ],
  funFacts: [
    {
      id: "fact_1591_2_8336",
      icon: "📜",
      tag: "Matrika 2-8336 (1591–1624)",
      title: "Předbělohorský farář v Petrovicích a rozlišení p. vs. B. již od r. 1594/1597",
      text: "Kompletní přepis všech 97 snímků bartošovické matriky 2-8336 přinesl 153 ověřených a 37 sporných petrovických zápisů: od r. 1594 (Z) a 1597 (N, hned před B. 1. Batzdorf) jsou důsledně odlišovány České Petrovice ('p./P.') i výslovným 'Vom Behmischen Pittersdorff' (1616, 1620), a v letech 1621–1622 zde působil ženatý farář Tobias Egenhoffer ('Pfarher zum Behmisch Pettersdorff').",
      action: "openParishTab",
      actionLabel: "Otevřít matriční rejstřík"
    },
    {
      id: "fact_1655_83_1_kostel",
      icon: "⛪",
      tag: "Matriky 83-1 & 83-2 (1646–1702)",
      title: "Kostel i rektor v Petrovicích doloženi ve více než 150 zápisech již před r. 1734",
      text: "Obě kompletně vytěžené lukavické matriky 83-1 (334 záznamů) a 83-2 (839 záznamů) přinesly 52 sňatků 'w kosteli petrowskym / Wchramů paně Petrowskem' (již od 5. 4. 1655, vč. 5 párů v lednu 1658 a 19 přespolních svateb v 83-2) a 98 pohřbů 'prži Chramie Pani petrowskim' (1663–1702), i rané dětské úmrtí faráře Thomase Prauseho v r. 1602 (2-8336 sn. 11).",
      action: "openParishTab",
      actionLabel: "Prohlédnout 2 659 zápisů"
    },
    {
      id: "fact_vojaci_pluky_1666_1769",
      icon: "⚔️",
      tag: "Vojáci & pluky (1666–1769)",
      title: "Od brněnského vysloužilce po pluky Esterházyho a Colloreda",
      text: "Voják Rupert Feralii(?) oženil r. 1666 v petrovickém kostele a r. 1678 již křtí dítě jako Rupert Oferal (83-1 sn. 93 → 83-2 sn. 85). Dne 30. 3. 1672 zemřel náhle brněnský 'Soldat Odankowany' Jan Antonín (83-2 sn. 221) a v l. 1764 a 1769 přibývají v 109-2 křty rodin od pluků Esterházyho (poručík bez dopsaného jména dcery, sn. 88) a Josefa Colloreda (sn. 133).",
      action: "openParishQuery_pluk",
      actionLabel: "Zápisy pluků v rejstříku"
    },
    {
      id: "fact_celnici_tri_solcove",
      icon: "🛂",
      tag: "Celníci & 3 Josefové Šolcové",
      title: "Linie královských celníků (1728–1771) a tři jmenovci na jedné vsi",
      text: "Matrika 109-1 odhalila celníky J. Scholtze (1728–†1734, sn. 121), A. Seifferta (1736–38) a D. F. Schokera (1743–54) ještě před Wellerem z čp. 21 (1771), kantory vč. J. G. Wagnera (11. 3. 1702 převzal zápis 83-2) i hrobaře M. Eßlera (†1672). Tři současníky jménem Josephus Scholtz farář důsledně rozlišoval jako celníka (Teloniarius), pekaře (Pistor) a dolního mlynáře (in büsenmühl).",
      action: "openParishQuery_Teloniar",
      actionLabel: "Zápisy celníků (30×)"
    },
    {
      id: "fact_knez_svedkem_krt_na_cestach",
      icon: "🕯️",
      tag: "Lidské kuriozity (1662–1769)",
      title: "Kněz sám sobě svědkem, nouzové křty bábou i 'per oblivionem'",
      text: "Dne 20. 2. 1760 (109-2 sn. 52) zapsal kaplan P. Ondřej Güntner sám sebe za 1. svědka u křtu, jenž sám konal. Jiné děti křtili františkán na kolektě (1733), kaplan z kladského Rosenthalu (1739), farář v Králíkách (1662) i porodní bába (1671, 1696 Lybuczka). Korpus obsahuje též 52 zápisů dvojčat, 19 nemanželských dětí ('z Nepoctiwého Lůze') či omluvu 'per oblivionem tardius inscriptus' (1750).",
      action: "openParishQuery_baby",
      actionLabel: "Nouzové křty v rejstříku"
    },
    {
      id: "fact_lit_dat_1939_1944",
      icon: "✏️",
      tag: "Tužkové přípisy 1939–1944",
      title: "Stín 2. světové války na barokních listech: 21 stop po Ahnenpassu",
      text: "Na okrajích křtů v matrikách 109-1 a 109-2 (1743–1766) se dochovalo 21 poznámek typu 'lit. dat 3/3 941', 'lit dat 27/9 942', 'dupl 24/2 943' či 'T 6/1944'. Potomci ze Sudet tehdy hromadně vyřizovali opisy křestních listů 6–7 generací zpět pro úřední doklad původu.",
      action: "openParishQuery_lit. dat",
      actionLabel: "Ukázat přípisy lit. dat"
    },
    {
      id: "fact_pretekla_83_2_listek_168",
      icon: "🔎",
      tag: "Archivní detektivky",
      title: "Přeteklá kniha 83-2 a ztracený lístek s168 datovaný podle 281 dnů",
      text: "V matrice 83-2 se křty 9. 10. 1699 zaplnily a přetekly až za pohřby ('vide pag. 527.'), takže úmrtí z února–prosince 1702 v ní chybí. V 109-1 se zase mezi 26. 12. 1744 a 1. 1. 1745 našel nepaginovaný lístek (sn. 168) bez roku a měsíce — datum 27. 12. 1744 potvrdil i odstup 281 dnů k dalšímu dítěti téhož páru (4. 10. 1745).",
      action: "openParishQuery_lístek",
      actionLabel: "Otevřít lístek s168"
    },
    {
      id: "fact_jazyky_a_kytner_rytner",
      icon: "🔤",
      tag: "Tři jazyky & záhada K/R",
      title: "Němčina, čeština, latina a kurzivní K maskované za 'Rittner'",
      text: "Matriky střídají němčinu ('Zum Behmisch Pettersdorff' 1621; 'Von Bihnisch pettirsdorff' 1672 na sn. 6 knihy 83-2), češtinu (vč. 8letého návratu češtiny v 109-2 v l. 1755–1763) i latinu. Makro-výřezy 83-2 (s061, s118) navíc prokázaly, že zdánliví 'Rittnerové' v kurzivě jsou ve skutečnosti linií Kittner / Küttner ('Kytner').",
      action: "openParishQuery_Kytner",
      actionLabel: "Rod Kittner / Kytner (28×)"
    },
    {
      id: "fact_1805_renum",
      icon: "🔢",
      tag: "Přečíslování 1805/1806",
      title: "Matriční dvojčíslí v úmrtní knize 23-5 odhaluje záměnu adres",
      text: "V matrice zemřelých sign. 23-5 (sn. 28, r. 1806) lokalista Joseph Ullrich výslovně poznamenal přechod ze starých na nová čísla popisná (např. staré čp. 25 přešlo na nové čp. 40), čímž umožnil zpětně rozlišit rodiny před rokem 1805.",
      action: "openHouse_cp40",
      actionLabel: "Otevřít čp. 40"
    },
    {
      id: "fact_1910_ink",
      icon: "🖋️",
      tag: "3 vrstvy inkoustu 1910",
      title: "Jak úřední tužka a fialový inkoust změnily jazykovou statistiku r. 1910",
      text: "Na součtovém listu PO z r. 1910 lze pod lupou vyčíst tři po sobě jdoucí korekce: původní náčrt 491 DE / 37 CS byl přepsán na 492 / 36 a definitivně korigován na 487 německých, 41 českých a 3 cizince.",
      action: "openDemographySection",
      actionLabel: "Graf revize 1910"
    },
    {
      id: "fact_1910_kozy",
      icon: "🐐",
      tag: "Hospodářství 1910",
      title: "127 koz v chalupách tkalců oproti 25 koňům na statcích",
      text: "Přehled zvířectva z 31. 12. 1910 dokládá ostrý sociální rozdíl: zatímco koně (25 ks) chovaly velké grunty, v chalupách drobných tkalců se soustředilo 127 koz (‚kráva chudých‘), 167 úředně vykázaných (skutečně 170) prasat a 797 úř. / 803 skut. kusů drůbeže.",
      action: "openDemographySection",
      actionLabel: "Ekonomika 1910"
    },
    {
      id: "fact_1924_ocr",
      icon: "📖",
      tag: "Opravená chyba OCR Lexikonu",
      title: "Přímý archivní součet 1921 (467 osob) ladí s Lexikonem 1924 a opravuje OCR",
      text: "Statistický lexikon obcí 1924 (s. 92) správně tiskne 467 obyvatel ve 143 domech (70 čs., 391 něm., 1 jiná, 5 ciz.), avšak automatické OCR v digitální knihovně jej zkreslilo na 142 domů a 10 Čechoslováků. Kompletní přepis 143 archů (392 DE / 70 CS / 5 ciz.) tento údaj do osoby potvrzuje.",
      action: "openPeopleSection",
      actionLabel: "Prohlédnout rejstřík"
    },
    {
      id: "fact_cp160_gruber",
      icon: "🏫",
      tag: "Čp. 160 & Finanční stráž",
      title: "Jeden dům, 6 Čechů, 4 finanční strážníci i český sčítací komisař (1921)",
      text: "V domě čp. 160 bydlelo r. 1921 vedle majitelky Emilie Kalousové 6 Čechů: 4 příslušníci Pohraniční finanční stráže v čele s vrchním strážmistrem Františkem Šlesingerem, manželka Marie Pavlová a učitel I. tř. Josef Gruber z Luže, který současně sčítal celou vesnici.",
      action: "openHouse_cp160",
      actionLabel: "Detail čp. 160"
    },
    {
      id: "fact_1921_rub",
      icon: "👶",
      tag: "Novorozeně na rubu archu 61",
      title: "Jediná popsaná rubová strana v úseku 73–144 (čp. 61, Marie Elsnerová)",
      text: "Celý archivní blok 72 snímků sčítání 1921 má prázdné rubové strany s jedinou výjimkou snímku 114 u čp. 61, kde musela být na řádek 9 připsána novorozená Marie Elsnerová (*11. 2. 1921, pouhé 4 dny před sčítáním!).",
      action: "openHouse_cp61",
      actionLabel: "Otevřít čp. 61"
    },
    {
      id: "fact_wwi_porodnost_vdovy",
      icon: "⚔️",
      tag: "Jizvy 1. sv. války (1921)",
      title: "Válečný propad porodnosti o polovinu (−49,4 %) a 41 vdov proti 14 vdovcům",
      text: "V letech 1915–1918 klesl počet dochovaných ročníků narození na 4,25 dětí ročně oproti 8,4 před válkou (r. 1916 jen 2 děti!). V bojové generaci 30–44 let zbylo pouze 67,4 mužů na 100 žen (u Němců jen 61,5) a ženu v čele domácnosti mělo 36 ze 130 obydlených domů.",
      action: "openDemographySonda",
      actionLabel: "Demografická sonda"
    },
    {
      id: "fact_vek_cs_de_migrace",
      icon: "🧭",
      tag: "Generační & migrační zlom",
      title: "O 11 let mladší česká menšina (26 vs. 37 let) a 66,3 % nepřítomných za hranicemi",
      text: "V r. 1921 dělil obě národnosti 11letý věkový medián (Češi 26 vs. Němci 37 let) a čeština se mezi roky 1910 a 1921 rozšířila z 11 na 26 domů. V r. 1910 zase mířilo 61 z 92 nepřítomných domovských příslušníků (66,3 %) až mimo Předlitavsko.",
      action: "openDemographySonda",
      actionLabel: "Migrace & generace"
    },
    {
      id: "fact_barinka_sandby",
      icon: "⚓",
      tag: "Lübecká zátoka 1945",
      title: "František Bařinka (*1911 Valašské Klobouky, vazba k čp. 7) pohřben v Dánsku",
      text: "Po zatčení v Braunschweigu a věznění v Dachau a Neuengamme zahynul F. Bařinka 3. 5. 1945 na lodi Thielbek. Moře vyplavilo těla k ostrovu Lolland v Dánsku, kde je společně pohřben na hřbitově v Sandby.",
      action: "openHouse_cp7",
      actionLabel: "Otevřít čp. 7"
    },
    {
      id: "fact_homonyma_7",
      icon: "⚠️",
      tag: "Pojistka proti homonymům",
      title: "Pozor na 7 různých Petrovic! Není Petrovice jako Petrovice",
      text: "V archivech se neustále pletou České Petrovice (okr. Ústí n. O., dříve Žamberk/Králíky) se sousedními Petrovičkami (Německé Petrovice u Mladkova), Vernéřovicemi, Petrovicemi u Dolní Čermné či Petříkovicemi u Trutnova.",
      action: "openGuideTab",
      actionLabel: "Tabulka homonym"
    },
    {
      id: "fact_matriky_nove_13_svazku",
      icon: "📚",
      tag: "Matriky 1703–1942 (13 svazků)",
      title: "Všech 13 nově indexovaných matrik vizuálně ověřeno [doc]: 8 929 [doc] a 0 [ocr-draft] zápisů",
      text: "Přímým čtením hit stran v Lukavici 83-3 (84 [doc]) a Nekoři 109-8..15 (1 585 [doc] + 49 sporných) a 100% vizuálním přepisem farních matrik 23-2 až 23-8990 (1783–1942; 23-6333: 876 [doc], 23-6334: 446 [doc], 23-8990: 1 698 [doc] + 1 sporný) přibylo 8 979 veřejných záznamů (8 929 [doc], 50 sporných [doc_disputed], 0 [ocr-draft]); celkem tak 18 matrik čítá 11 638 záznamů (189 chráněných marginálií N > 1925 z 23-6333 odděleno v neverejne/).",
      action: "openParishTab",
      actionLabel: "Otevřít všech 18 matrik"
    },
    {
      id: "fact_scitani_1869_1900_komplet",
      icon: "🏠",
      tag: "Sčítání 1869–1900 [doc]",
      title: "Všech 1 645 snímků sčítání 1869–1900 kompletně přepsáno ze skenů (3 768 zápisů)",
      text: "Vizuální kontrola [doc] všech 4 operátů (1869: 156 domů / 868 přít. + 153 nepř.; 1880: 158 domů / 869 přít. + 246 nepř.; 1890: 154 archů / 876 přít. + 42 nepř.; 1900: 143 domů / 657 přít. + 57 nepř.) umožnila napojit vícegenerační domácnosti napříč lety 1869–1921 na mapu i do clusterů.",
      action: "openPeopleSection",
      actionLabel: "Rejstřík 1869–1921"
    },
    {
      id: "fact_zamrsk_mlýny_a_luks",
      icon: "⚙️",
      tag: "Zámrsk 1589–1881 [doc]",
      title: "Oprava Adam Luks (1618), Mühle No. 152 (1720) a konkurz Schroller/Urban (1731)",
      text: "Vizuální kontrola 291 snímků pozemkových knih Zámrsk (350 [doc] + 227 [ocr-draft] transakcí) opravila čtení Adam Luks (1618, sn. 151) oproti 'Adam Ruth', odhalila záložku 'Mühle No. 152' (Horní mlýn 1720), Dolní mlýn Georga Heinricha (1698), konkurz 1731 s výhradou pískovcového lomu i 203letou řadu statku čp. 69/155.",
      action: "openHouse_cp152",
      actionLabel: "Otevřít mlýn čp. 152"
    }
  ],
  deepDives: [
    {
      id: "probe_sonda_kuriozity_1591_1784",
      title: "Archivní zajímavosti, vojáci, celníci a stopy Ahnenpassu (1591–1944)",
      era: "1591–1944",
      summary: "Šest mikrohistorických kapitol z 2 659 záznamů: předbělohorský farář Egenhoffer, kostel od r. 1655, vojenské pluky, 3 Josefové Šolcové, 21 tužkových přípisů lit. dat (1939–1944) i záhada K/R.",
      href: "docs/sonda_predfarni_matriky_1591_1784.md",
      linkLabel: "🔬 Otevřít celou sondu (.md)"
    },
    {
      id: "probe_sonda_demografie_scitani",
      title: "Demografická sonda ze sčítání lidu (1869–1921)",
      era: "1869–1921",
      summary: "Válečný propad porodnosti (−49,4 %), kráter bojové generace 30–44 let, 11letý rozdíl Čechů a Němců (26 vs. 37 let), Hilfsausweis 1910, majetková pyramida 137 domů i 330letá kontinuita rodů.",
      href: "demografie.html#sonda",
      linkLabel: "📊 Otevřít demografickou sondu"
    },
    {
      id: "probe_matriky_1591_1784",
      title: "Kompletní rejstřík 5 předfarních matrik (2 659 zápisů & 114 rodů)",
      era: "1591–1784",
      summary: "Plně prohledatelná databáze všech 910 skenů matrik Bartošovice (2-8336), Lukavice (83-1, 83-2) a Nekoř (109-1, 109-2) s přímými odkazy na ARON a náhledy.",
      href: "obyvatele.html#parish",
      linkLabel: "📜 Otevřít matriční rejstřík"
    },
    {
      id: "probe_rody_kontinuita",
      title: "Kontinuita rodů, epidemie a církevní správa (1591–1942)",
      era: "1591–1942",
      summary: "Analýza nejstarších selsko-tkalcovských linií napříč 5 předfarními knihami, knihou 23-1 a sčítáním 1921 vč. epidemií 1806 a 1918 i civilních matrik.",
      href: "docs/rody_demografie_a_civilni_matriky.md",
      linkLabel: "📄 Otevřít rodovou studii (.md)"
    },
    {
      id: "probe_trojmezi",
      title: "Trojmezí Čech, Moravy a Kladska v 16. století (MZA Brno)",
      era: "1511–1633",
      summary: "Proč o lese a hranicích rozhodovaly olomoucké Zemské desky, Mittelwalde (Tschirnhaus), Králíky, Šilperk (Žalkovský), Kolštejn a kartografové Helwig, Fabricius a Komenský.",
      href: "Soudni pre/README_Soudni_pre_o_hranice_16_stoleti_MZA.md"
    },
    {
      id: "probe_demografie_1910_1921",
      title: "Demografická mikroskopie přelomu říší: 1910 PO/PZ vs. 1921",
      era: "1910–1921",
      summary: "Detailní rozbor úbytku 64 obyvatel mezi roky 1910 a 1921, třívrstvé revize jazyka r. 1910 a nárůstu české menšiny z 7,7 % na 15,0 %.",
      href: "docs/demografie_a_scitani_1654_2026.md"
    },
    {
      id: "probe_barinka",
      title: "Životní dráha Františka Bařinky (1911–1945) a vazba na čp. 7",
      era: "1911–1945",
      summary: "Z Valašských Klobouk přes Prahu a stavby čs. opevnění (Adam, Dobrošov) do Českých Petrovic a přes Braunschweig po vězeňská čísla Dachau 21743 a Neuengamme 4230.",
      href: "obyvatele.html#person=p_frantisek_barinka_1911"
    },
    {
      id: "probe_soupis_1651",
      title: "Soupis poddaných podle víry 1651: 212 poddaných v 86 domácnostech",
      era: "1651",
      summary: "Vizuálně ověřená edice [ed] předbíhá Berní rulu o 3 roky: rychtář Adam Wagner, 6 konšelů, 22 sedláků, 22 podruhů a 23 vdov, 100 % katolíků (věk 11–75 let) a kontinuita 45 příjmení od r. 1591 do r. 1921.",
      href: "docs/sonda_soupis_1651.md",
      linkLabel: "📜 Otevřít sondu 1651 (.md)"
    },
    {
      id: "probe_matriky_komplet_18",
      title: "Kompletní rejstřík všech 18 matrik (1591–1942): 11 638 zápisů",
      era: "1591–1942",
      summary: "Sloučení 5 předfarních knih (2 659 [doc]/[doc_disputed]) a 13 nově zpracovaných svazků Lukavice 83-3, Nekoř 109-8..15 a České Petrovice 23-2..23-8990 (8 979 veřejných zápisů: 8 929 [doc], 50 sporných, 0 [ocr-draft]; 189 marginálií po ochranné lhůtě v neverejne/); v clusterové laboratoři propojeno 16 053 [doc] záznamů do 10 925 identit.",
      href: "obyvatele.html#parish",
      linkLabel: "📜 Otevřít všech 18 matrik"
    },
    {
      id: "probe_kroniky_nemecka_farni",
      title: "Obecní německá a farní kronika: 23 + 37 kapitol, 632 domových událostí a adresář 1931",
      era: "1706–1946",
      summary: "Německá obecní kronika (23 kapitol [13 doc / 10 ocr-draft], 595 [doc] událostí na 162 čp., 32 obětí 1. sv. v., adresář čp. 1–162 z r. 1931 se 454 obyv.) a historická část Farní kroniky <= 1945 (37 kapitol, 37 událostí, duchovní 1778–1946 a učitelé 1706–1936).",
      href: "docs/vytah_kroniky_nemecka_a_farni.md",
      linkLabel: "📖 Otevřít výtah kronik (.md)"
    },
    {
      id: "probe_pozemkove_knihy_zamrsk",
      title: "Pozemkové knihy SOA Zámrsk (1589–1881): 577 převodů (350 [doc] / 227 [ocr-draft])",
      era: "1589–1881",
      summary: "Zpracování všech 509 stran ve 3 dávkách (291 vizuálně ověřených [doc] snímků): oprava Adam Luks (1618), záložka Mühle No. 152 (1720), Dolní mlýn (1690–1735), konkurz Schroller/Urban (1731), obnova knih r. 1738 i 203letý řetězec čp. 69/155 a čp. 83.",
      href: "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md",
      linkLabel: "🏡 Otevřít sondu pozemkových knih (.md)"
    },
    {
      id: "probe_desky_zemske_kutna_hora",
      title: "Desky zemské (1357–1601) a Kutná Hora (1513): od Žampachů po „wes Petrowicze czeske“",
      era: "1357–1601",
      summary: "Královské mandáty Vladislava II. ke sporu o mincmistra Jana z Potštejna (1513), mezní pře 1557 u Bartošovic a přímý vklad prodeje panství Kyšperk s vsí „wes Petrowicze czeske“ r. 1601 (DZV 130 G 31) [doc].",
      href: "docs/sonda_desky_zemske_a_kutna_hora_1357_1601.md",
      linkLabel: "⚖️ Otevřít listinnou sondu (.md)"
    },
    {
      id: "probe_recepty_fotky_dolecek",
      title: "Německé recepty (108 str.), dobové snímky (1914/1938) a Dolečkovy mapy 1930/1945",
      era: "1902–1946",
      summary: "Katalog lidové kuchyně orlického pohraničí, triptych hasičů z r. 1914, fotografie z října 1938 a podrobný plán čp. 1–162 se seznamem majitelů k květnu 1945 [doc].",
      href: "docs/sonda_recepty_a_vsedni_den.md",
      linkLabel: "🍽️ Otevřít sondu všedního dne (.md)"
    },
    {
      id: "probe_scitani_1869_1900_ocr",
      title: "Kompletní přepis sčítání 1869, 1880, 1890 a 1900 (1 645 snímků, 3 768 osob [doc])",
      era: "1869–1900",
      summary: "100% [doc] vizuální extrakce všech 4 operátů (1869: 156 domů / 1 021 os.; 1880: 158 domů / 1 115 os.; 1890: 154 archů / 918 os.; 1900: 143 domů / 714 os.) plně integrovaná do domů na mapě, rejstříku obyvatel i clusterové laboratoře.",
      href: "docs/sonda_scitani_1869_1900_tuzkaocr.md",
      linkLabel: "📋 Otevřít sondu 1869–1900 (.md)"
    },
    {
      id: "probe_velkostatek_kysperk_nad352",
      title: "Velkostatek Kyšperk NAD 352 (1568–1946): inventář 1 279 stran pro České Petrovice",
      era: "1601–1927",
      summary: "Vytěžení 4 svazků inventáře AP 531 (1 063 815 zn. TužkaOCR + vizuální ověření [doc]): přímé signatury gruntovních knih 1606–1883 (inv. 15133, 15146, 1711–1712), svatební smlouvy 1818–1846 (inv. 1727), kostelní účty 1728–1920 vč. „kostelních krav“ (inv. 14270), cholerový hraniční kordon 1831 (inv. 5673) a rychtářské spory rodů Barvínek, Lux, Seifert.",
      href: "docs/sonda_velkostatek_kysperk_nad352.md",
      linkLabel: "🗄️ Otevřít průvodce NAD 352 (.md)"
    }
  ]
};
