// ==========================================================================
// AKTUALITY PROJEKTU ČESKÉ PETROVICE (CZ / EN / DE)
// ==========================================================================

const newsCategories = [
  { key: "all", label: "Vše", labelEn: "All", labelDe: "Alle", icon: "📰" },
  { key: "feature", label: "Web & Funkce", labelEn: "Portal & Features", labelDe: "Portal & Funktionen", icon: "✨" },
  { key: "census", label: "Sčítání & Matriky", labelEn: "Census & Registers", labelDe: "Zählungen & Matriken", icon: "📋" },
  { key: "analysis", label: "Analýzy & Mapování", labelEn: "Studies & Mapping", labelDe: "Studien & Kartografie", icon: "🔬" }
];

const newsData = [
  {
    id: "news_2026_12_25_helium_13vol_verification",
    date: "2026-12-25",
    category: "analysis",
    badge: "Nezávislá křížová kontrola (13 matrik)",
    badgeEn: "Independent Blind Review (13 Registers)",
    badgeDe: "Unabhängige Zweitlesung (13 Matriken)",
    title: "Kompletní nezávislé slepé čtení všech 13 matrik (1 392 dvoustran) a oprava 474 záznamů vč. 5 doplněných narození v 23-3 a náhrady duplikátu v 23-8990",
    titleEn: "Complete Independent Blind Reading of All 13 Parish Registers (1,392 Spreads): 474 Corrected Entries incl. 5 Recovered Births in 23-3 & Replaced Duplicate in 23-8990",
    titleDe: "Vollständige unabhängige Zweitlesung aller 13 Matrikenbände (1.392 Doppelseiten): 474 korrigierte Einträge inkl. 5 ergänzter Geburten in 23-3 & Duplikat-Korrektur in 23-8990",
    summary: "Byla dokončena druhá, zcela nezávislá kontrola čtení (Gemini Helium Medium/High + vizuální adjudikace na výřezech ve vysokém rozlišení a křížová kontrola mezi svazky) všech 13 zpracovaných matričních svazků (Lukavice 83-3, Nekoř 109-8/13/14/15 a České Petrovice 23-2, 23-3, 23-4, 23-5, 23-3310, 23-6333, 23-6334 a 23-8990 — celkem 1 392 dvoustran). Všechny zjištěné rozpory byly vizuálně ověřeny proti skenům a opraveno bylo 474 unikátních záznamů (vč. 25 oprav dat, 28 oprav čp., 61 oprav věku a 4 oprav jmen/duplikátu s112_Z_01 Anton Lux v 23-8990 — 311 polí bez varování; 5 znovuobjevených zápisů narození v 23-3 na sn. 26 pag. 43; a opravy 23-4/23-5 v návaznosti na revizi pe-pan/matriky-index). Veškeré údaje mimo zákonnou ochranu osobních údajů (marginálie po r. 1925) zůstávají přísně vyčleněny mimo veřejný web.",
    summaryEn: "Completed an independent blind second reading (Gemini Helium Medium/High plus high-resolution visual crop adjudication and cross-register verification) across all 13 processed parish registers (Lukavice 83-3, Nekoř 109-8/13/14/15, and České Petrovice 23-2, 23-3, 23-4, 23-5, 23-3310, 23-6333, 23-6334, and 23-8990 — 1,392 spreads total). All discrepancies were visually verified against scans, yielding 474 corrected entries (including 311 field updates across 112 entries in 23-8990 with 0 warnings—fixing the duplicated s112_Z_01 entry to Anton Lux—5 recovered missing births on 23-3 scan 26 pag. 43, and 23-4/23-5 fixes aligned with pe-pan/matriky-index review). All statutory-protected post-1925 marginalia remain strictly excluded from the public site.",
    summaryDe: "Eine zweite, vollständig unabhängige Blindlesung (Gemini Helium Medium/High inkl. hochauflösender visueller Einzelprüfung und registerübergreifender Gegenprobe) aller 13 bearbeiteten Matrikenbände (1.392 Doppelseiten) ist abgeschlossen. Alle Abweichungen wurden am Scan geprüft und 474 Einträge korrigiert — darunter 311 Feldaktualisierungen in 112 Einträgen von 23-8990 (0 Warnungen, inkl. Korrektur des Duplikats s112_Z_01 zu Anton Lux), 5 wiederhergestellte Geburten in 23-3 (Scan 26, pag. 43) sowie die Korrekturen in 23-4/23-5 nach Prüfung durch pe-pan/matriky-index. Gesetzlich geschützte Nachkriegs-Marginalien (nach 1925) bleiben strikt ausgeschlossen.",
    links: [
      { label: "Rejstřík obyvatel & 18 matrik", labelEn: "Resident Registry & 18 Registers", labelDe: "Einwohnerverzeichnis & 18 Matriken", href: "obyvatele.html" },
      { label: "Laboratoř propojování osob", labelEn: "Identity Linking Lab", labelDe: "Personen-Labor", href: "cluster.html" },
      { label: "Katalog pramenů", labelEn: "Source Catalogue", labelDe: "Quellenkatalog", href: "reference.html" }
    ]
  },
  {
    id: "news_2026_12_17_tuzkaocr_complete",
    date: "2026-12-17",
    category: "analysis",
    badge: "Kompletní integrace (1589–1946)",
    badgeEn: "Full Corpus Integration (1589–1946)",
    badgeDe: "Vollintegration (1589–1946)",
    title: "Dokončeno vizuální ověření a webová integrace všech 4 archivních skupin: 8 979 matričních záznamů [doc] (13 sv.), plná sčítání 1869–1900 (3 768 osob), 632 kronikářských událostí a 577 gruntovních převodů ze Zámrsku",
    titleEn: "Completed Visual Verification & Portal Integration Across All 4 Archival Groups: 8,979 [doc] Register Entries (13 Vols.), Full 1869–1900 Censuses (3,768 Persons), 632 Chronicle Events & 577 Zámrsk Land Transfers",
    titleDe: "Visuelle Prüfung & Portal-Integration aller 4 Archivgruppen abgeschlossen: 8.979 [doc]-Matrikeinträge (13 Bde.), volle Zählungen 1869–1900 (3.768 Pers.), 632 Chronikereignisse & 577 Grundbuch-Einträge",
    summary: "Bylo uzavřeno paralelní vytěžení a integrace všech 4 archivních skupin: (1) všech 13 nově zpracovaných matrik Lukavice 83-3, Nekoř 109-8/13/14/15 a České Petrovice 23-2 až 23-8990 se 100% vizuální kontrolou svazků 23-2..23-8990 (8 979 veřejných zápisů: 8 929 [doc], 50 sporných, 0 [ocr-draft] — celkem 11 638 zápisů napříč 18 knihami); (2) 100% [doc] přepis všech 1 645 snímků sčítání 1869, 1880, 1890 a 1900 (3 768 záznamů propojených s domy na mapě a deterministickými ID v rejstříku), díky čemuž Laboratoř propojování osob (build_clusters.js) spojuje 16 053 [doc] záznamů (11 824 matričních + 4 229 sčítacích) do 10 925 identit (2 034 vícezáznamových, 1 508 meziknižních mostů, 3 163 uzlů / 6 310 hran grafu); (3) revize Německé obecní kroniky (23 kapitol, 595 [doc] událostí na 162 čp.) a historické části Farní kroniky do r. 1945 (37 kapitol, 37 událostí); (4) pozemkové knihy Zámrsk 1589–1881 (577 převodů, z toho 350 [doc] vč. opravy Adam Luks 1618, záložky Mühle No. 152, konkurzu 1731 a obnovy knih 1738). Veškeré záznamy mimo zákonné ochranné lhůty (189 marginálií N > 1925 z 23-6333 a poválečná farní kronika 1946–2008) jsou přísně odděleny mimo veřejný web v neverejne/.",
    summaryEn: "Completed parallel visual verification and portal integration of all 4 archival groups: (1) all 13 newly processed parish registers (Lukavice 83-3, Nekoř 109-8/13/14/15, České Petrovice 23-2 through 23-8990 with 100% visual verification across 23-2..23-8990: 8,979 public entries—8,929 [doc], 50 disputed, 0 [ocr-draft]—bringing the full 18-volume corpus to 11,638 entries); (2) 100% [doc] transcription of all 1,645 scans of the 1869, 1880, 1890, and 1900 censuses (3,768 records with deterministic registry IDs), feeding 16,053 [doc] records (11,824 parish + 4,229 census) into 10,925 identity clusters (2,034 multi-record, 1,508 cross-volume bridges, 3,163 graph nodes / 6,310 edges); (3) revised Municipal German Chronicle (23 chapters, 595 [doc] events across 162 houses) and historical Parish Chronicle up to 1945 (37 chapters, 37 events); and (4) Zámrsk Land Books 1589–1881 (577 transfers, 350 [doc], incl. Adam Luks 1618 correction, Mühle No. 152, 1731 bankruptcy, and 1738 renewals). All statutory-protected entries (189 N > 1925 marginalia from 23-6333 and post-1945 parish chronicle) remain strictly separated in neverejne/.",
    summaryDe: "Die parallele Erschließung und Integration aller 4 Archivgruppen ist abgeschlossen: (1) alle 13 neu bearbeiteten Matrikenbände inkl. 100 % visueller Prüfung von 23-2 bis 23-8990 (8.979 öffentliche Einträge: 8.929 [doc], 50 fraglich, 0 [ocr-draft]; insgesamt 11.638 Einträge in 18 Büchern); (2) vollständige [doc]-Transkription aller 1.645 Scans der Volkszählungen 1869–1900 (3.768 Personen mit deterministischen IDs), wodurch das Personen-Labor 16.053 [doc]-Einträge (11.824 Matrik- + 4.229 Zählungseinträge) zu 10.925 Identitäten (2.034 Mehrfachcluster, 1.508 Buch-Brücken, 3.163 Knoten / 6.310 Kanten) verknüpft; (3) revidierte Gemeinde-Chronik (23 Kapitel, 595 [doc]-Hausereignisse auf 162 Hausnummern) und historische Pfarrchronik bis 1945 (37 Kapitel, 37 Ereignisse); (4) Grundbücher Zámrsk 1589–1881 (577 Übertragungen, 350 [doc], inkl. Adam Luks 1618, Mühle Nr. 152, Konkurs 1731 & Erneuerung 1738). Alle gesetzlich geschützten Nachkriegsdaten (189 Marginalien aus 23-6333 & Pfarrchronik nach 1945) sind strikt in neverejne/ getrennt.",
    links: [
      { label: "Rejstřík 1869–1921 & 18 matrik", labelEn: "1869–1921 Registry & 18 Registers", labelDe: "Register 1869–1921 & 18 Matriken", href: "obyvatele.html" },
      { label: "Laboratoř propojování osob", labelEn: "Identity Linking Lab", labelDe: "Personen-Labor", href: "cluster.html" },
      { label: "Pozemkové knihy Zámrsk", labelEn: "Zámrsk Land Books", labelDe: "Grundbücher Zámrsk", href: "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md" },
      { label: "Výtah kronik (<= 1945)", labelEn: "Chronicles Study (<= 1945)", labelDe: "Chroniken-Auszug (<= 1945)", href: "docs/vytah_kroniky_nemecka_a_farni.md" }
    ]
  },
  {
    id: "news_2026_12_17_komiksova_kronika",
    date: "2026-12-17",
    category: "feature",
    badge: "Komiksová kronika (CZ / EN / DE)",
    badgeEn: "Comic Chronicle (CZ / EN / DE)",
    badgeDe: "Comic-Chronik (CZ / EN / DE)",
    title: "Komiksová kronika Českých Petrovic: 6 stran a 18 obrazů ve stylu ligne claire (1511–2026)",
    titleEn: "Comic Chronicle of České Petrovice: 6 Pages & 18 Ligne Claire Panels (1511–2026)",
    titleDe: "Comic-Chronik von Böhmisch Petersdorf: 6 Seiten & 18 Ligne-Claire-Bilder (1511–2026)",
    summary: "Sekce Příběh i Demografie získaly plně trojjazyčný hybridní komiks (CZ / EN / DE) podle projektu Dlouhomilov: 18 ilustrací bez vypáleného textu s ostrými HTML/CSS bublinami, tiskovou A4 brožurou a prokliky přímo na archivní skeny, mapu stavení a rejstříky. Zahrnuje trojmezí, nejstarší matriky 2-8336 & 83-1/83-2, tři Josefy Šolce (1734), sčítání 1869–1921 (kozy vs. koně, tři vrstvy inkoustu 1910), Kašparovu chatu i poválečný vývoj.",
    summaryEn: "The Story and Demography pages now feature a fully trilingual (CZ / EN / DE) hybrid comic inspired by the Dlouhomilov chronicle: 18 text-free ligne claire illustrations paired with crisp HTML/CSS speech bubbles, A4 PDF booklet print mode, and direct links to archival scans, house map, and person registries—covering the 16th-century tripoint, early registers, the three Josef Scholtzes, 1869–1921 censuses, Kašparova Chalet, and post-war memory.",
    summaryDe: "Die Bereiche Geschichte und Demografie bieten nun eine vollständig dreisprachige (CZ / EN / DE) Hybrid-Comic-Chronik nach Vorbild von Dlouhomilov: 18 textfreie Ligne-Claire-Illustrationen mit gestochen scharfen HTML/CSS-Sprechblasen, A4-Druckmodus und Direktlinks zu Archivscans, Häuserkarte und Einwohnerverzeichnis.",
    links: [
      { label: "🎨 Komiksová kronika (18)", labelEn: "🎨 Comic Chronicle (18)", labelDe: "🎨 Comic-Chronik (18)", href: "pribeh.html#comic" },
      { label: "👷 Obživa ve sčítáních (III.–IV.)", labelEn: "👷 Census Livelihoods (III.–IV.)", labelDe: "👷 Erwerb in Zählungen (III.–IV.)", href: "pribeh.html?page=census#comic" },
      { label: "📊 Demografie: Komiks 1869–1921", labelEn: "📊 Demography: 1869–1921 Comic", labelDe: "📊 Demografie: Comic 1869–1921", href: "demografie.html#komiks" }
    ]
  },
  {
    id: "news_2026_12_17_archivni_balicek_2026_tuzkaocr",
    date: "2026-12-17",
    category: "analysis",
    badge: "Archivní balíček 2026 & TužkaOCR",
    badgeEn: "2026 Archival Batch & TužkaOCR",
    badgeDe: "Archivpaket 2026 & TužkaOCR",
    title: "Vytěžení nových archivních fondů (1357–1946) přes TužkaOCR: Soupis 1651 (212 osob), Zámrsk pozemkové knihy (509 str.), obecní a farní kronika i adresář 1931",
    titleEn: "2026 Archival Collections Processed with TužkaOCR: 1651 Religious Census (212 Subjects), Zámrsk Land Books (509 pp.), Municipal & Parish Chronicles & 1931 Directory",
    titleDe: "Auswertung des Archivpakets 2026 mit TužkaOCR: Untertanenverzeichnis 1651 (212 Personen), Grundbücher Zámrsk (509 S.), Gemeinde- & Pfarrchronik sowie Häuserverzeichnis 1931",
    summary: "Z 6 045 souborů nového přírůstku (12,3 GB) byly pomocí nástroje TužkaOCR v1.14.0 kompletně předzpracovány všechny tři vlny archiválií vč. 13 nepřepsaných matrik (1 945 snímků, 6,58 mil. zn.) a kolacionací originálů publikovány klíčové fondy: Soupis poddaných podle víry 1651 (212 katolíků v 86 domácnostech s provázáním na matriky 1591–1784), pozemkové knihy SOA Zámrsk z let 1589–1847 (509 str.), inventář Velkostatku Kyšperk NAD 352 (1 279 str., gruntovní knihy 1606–1883, svatební smlouvy 1818–1846, hraniční kordon 1831), sčítání lidu 1869–1900 (1 645 snímků, 1,90 mil. znaků), Německá obecní kronika (164 str. vč. 32 válečných obětí 1914–1918 a ověřeného adresáře čp. 1–162 k 30. 9. 1931 se 454 obyvateli), Farní kronika (221 str., duchovní 1778–1946 a učitelé 1706–1936), Desky zemské vč. „wes Petrowicze czeske“ (1601), SOkA Kutná Hora (1513), 108 stran receptů i plán W. Dolečka.",
    summaryEn: "All three archival OCR tiers of the 6,045-file (12.3 GB) 2026 batch—including all 13 untranscribed parish registers (1,945 scans, 6.58M chars)—have been completed with TužkaOCR v1.14.0, paired with direct scan verification and published studies: the 1651 Religious Census (212 subjects in 86 households linked to 1591–1784 registers), Zámrsk Manorial Land Books 1589–1847 (509 pp.), the Kyšperk Estate Inventory NAD 352 (1,279 pp., revealing 1606–1883 land books, 1818–1846 marriage contracts and 1831 cholera border cordon files), complete 1869–1900 census sheets (1,645 scans, 1.90M chars), Municipal & Parish Chronicles (32 WWI victims, Sep 1931 directory of houses No. 1–162 / 454 residents, priests 1778–1946 & teachers 1706–1936), Bohemian Land Tablets (1601 'wes Petrowicze czeske'), Kutná Hora 1513 charters, 108 recipe pages and Doleček's house plans.",
    summaryDe: "Alle drei Stufen des 6.045-Dateien-Pakets (12,3 GB)—einschließlich aller 13 unerschlossenen Matrikenbände (1.945 Aufnahmen, 6,58 Mio. Zeichen)—wurden mit TužkaOCR v1.14.0 vollständig vorverarbeitet und durch Originalprüfungen erschlossen: das Untertanenverzeichnis 1651 (212 Personen in 86 Haushalten), die Grundbücher aus Zámrsk 1589–1847 (509 S.), das 4-bändige Herrschaftsinventar Geiersberg/Kyšperk NAD 352 (1.279 S. inkl. Anschluss-Grundbücher 1606–1883, Eheverträge 1818–1846 & Grenzkordon 1831), sämtliche Volkszählungsbögen 1869–1900 (1.645 Aufnahmen, 1,90 Mio. Zeichen), Gemeinde- & Pfarrchronik (32 Weltkriegsopfer, Häuserverzeichnis 1931 mit 454 Ew., Seelsorger & Lehrer), die Landtafel (1601 ‚wes Petrowicze czeske‘), Kuttenberger Akten (1513), 108 S. Rezeptbuch sowie W. Dolečeks Häuserpläne.",
    links: [
      { label: "Velkostatek Kyšperk NAD 352", labelEn: "Kyšperk Estate NAD 352", labelDe: "Herrschaft Geiersberg NAD 352", href: "docs/sonda_velkostatek_kysperk_nad352.md" },
      { label: "Sčítání 1869–1900 (1 645 sn.)", labelEn: "1869–1900 Censuses", labelDe: "Zählungen 1869–1900", href: "docs/sonda_scitani_1869_1900_tuzkaocr.md" },
      { label: "Soupis 1651 (212 osob)", labelEn: "1651 Census Study", labelDe: "Verzeichnis 1651", href: "docs/sonda_soupis_1651.md" },
      { label: "Kroniky & adresář 1931", labelEn: "Chronicles & 1931 List", labelDe: "Chroniken & Liste 1931", href: "docs/vytah_kroniky_nemecka_a_farni.md" },
      { label: "Pozemkové knihy Zámrsk", labelEn: "Zámrsk Land Books", labelDe: "Grundbücher Zámrsk", href: "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md" }
    ]
  },
  {
    id: "news_2026_11_25_sjednoceni_osob_1591_1921",
    date: "2026-11-25",
    category: "feature",
    badge: "Propojení osob (1591–1921)",
    badgeEn: "Identity Linking (1591–1921)",
    badgeDe: "Personenverknüpfung (1591–1921)",
    title: "Napojení všech 5 předfarních matrik do Laboratoře osob: ze 11 na 476 sjednocených identit a 90 meziknižních mostů!",
    titleEn: "All 5 Pre-Parish Registers Connected to Identity Linking: Jumped from 11 to 476 Linked Identities & 90 Cross-Volume Bridges",
    titleDe: "Alle 5 Vor-Pfarr-Matriken im Verknüpfungs-Labor: Anstieg von 11 auf 476 verknüpfte Identitäten & 90 Buch-Brücken",
    summary: "Propojovací engine (build_clusters.js) nyní integruje všech 2 622 ověřených zápisů předfarních matrik 1591–1784 (2-8336, 83-1, 83-2, 109-1, 109-2), knihu 23-1 (1771–1784) i sčítání 1869 a 1921 (celkem 3 454 záznamů -> 2 323 clusterů, 3 059 uzlů / 3 578 hran grafu). Počet sjednocených identit vzrostl na 476 (465 vícezáznamových clusterů + 11 profilů): včetně 90 meziknižních mostů, 27 rodin napojených z nekořských matrik až na konkrétní čp. v r. 1771–1784, 49 řetězců sňatek -> křty dětí a plného oddělení tří současníků jménem Josef Šolc (celník, pekař, mlynář).",
    summaryEn: "The entity-linking engine (build_clusters.js) now unites 2,622 verified pre-parish register records (1591–1784 across 2-8336, 83-1, 83-2, 109-1, 109-2), register 23-1 (1771–1784) and censuses 1869–1921 (3,454 records -> 2,323 clusters, 3,059 nodes / 3,578 graph edges). Linked identities jumped from 11 to 476 (465 multi-record clusters + 11 profiles), including 90 cross-volume bridges, 27 families linked from Nekoř into exact 1771–1784 house numbers, 49 marriage-to-baptism chains, and strict occupational guards.",
    summaryDe: "Die Verknüpfungs-Engine (build_clusters.js) verbindet nun alle 2.622 gesicherten Vor-Pfarr-Einträge (1591–1784 aus 2-8336, 83-1, 83-2, 109-1, 109-2), Matrik 23-1 (1771–1784) sowie die Zählungen 1869–1921 (3.454 Einträge -> 2.323 Cluster). Die Zahl der verknüpften Identitäten stieg von 11 auf 476 (darunter 90 Übergänge über mehrere Bücher, 27 Hausnummern-Brücken 109-2 -> 23-1, 49 Heirats-Tauf-Ketten sowie saubere Trennung der drei namensgleichen Josef Scholz).",
    links: [
      { label: "Laboratoř propojování osob", labelEn: "Identity Lab", labelDe: "Personen-Labor", href: "cluster.html" },
      { label: "Propojené identity (476)", labelEn: "Linked Identities (476)", labelDe: "Verknüpfte Identitäten (476)", href: "obyvatele.html#linked" },
      { label: "Matriky 1591–1784", labelEn: "Parish Registers", labelDe: "Matriken 1591–1784", href: "obyvatele.html#parish" }
    ]
  },
  {
    id: "news_2026_11_24_sonda_demografie_scitani",
    date: "2026-11-24",
    category: "analysis",
    badge: "Demografická sonda (1869–1921)",
    badgeEn: "Demographic Probe (1869–1921)",
    badgeDe: "Demografische Sonde (1869–1921)",
    title: "Demografická sonda ze sčítání: válečný propad porodnosti (−49,4 %), 11letý rozdíl generací a majetková pyramida 137 domů",
    titleEn: "Census Demographic Probe: −49.4% WWI Birth Drop, 11-Year Generational Gap & 137-House Social Pyramid (1869–1921)",
    titleDe: "Volkszählungs-Sonde: −49,4 % Kriegsgeburtenrückgang, 11 Jahre Altersabstand & 137-Häuser-Pyramide (1869–1921)",
    summary: "Nová 6. záložka v sekci Demografie i studie docs/sonda_demografie_scitani_1869_1921.md těží ze všech 467 archových osob r. 1921, kompletního operátu 1910 (531 + 92 nepřítomných, 137 obydl. domů) a vzorku 1869: odhaluje válečný úbytek porodnosti 1915–1918 na polovinu, deficit mužů 30–44 let (67,4 M/100 Ž), 41 vdov vs. 14 vdovců, o 11 let mladší českou menšinu (26 vs. 37 let) v 26 domech, odchod 66,3 % migrantů mimo Předlitavsko i 330letou kontinuitu 9 z top 10 příjmení.",
    summaryEn: "A new 6th tab in Demography and study docs/sonda_demografie_scitani_1869_1921.md analyze all 467 1921 residents, the complete 1910 census (531 present + 92 absentees, 137 inhabited houses) and the 1869 sample: −49.4% WWI birth collapse (only 2 surviving births from 1916), 30–44 combat-age male deficit (67.4 M/100 F), 41 widows vs. 14 widowers, an 11-year younger Czech median age (26 vs. 37) expanding from 11 to 26 houses, 66.3% cross-border emigration in 1910, and 330-year parish continuity in 9 of the top 10 surnames.",
    summaryDe: "Ein neuer 6. Tab unter Demografie und die Studie docs/sonda_demografie_scitani_1869_1921.md werten alle 467 Personen von 1921, das vollständige Operat 1910 (531 + 92 Abwesende, 137 bewohnte Häuser) und die Stichprobe 1869 aus: −49,4 % Geburtenrückgang 1915–1918, Männerdefizit bei 30–44-Jährigen (67,4 M/100 F), 41 Witwen vs. 14 Witwer, ein um 11 Jahre jüngerer tschechischer Altersmedian (26 vs. 37 Jahre) in nun 26 Häusern sowie 330 Jahre Kontinuität bei 9 der Top-10-Familiennamen.",
    links: [
      { label: "Demografie: Sonda 1869–1921", labelEn: "Demography: 1869–1921 Probe", labelDe: "Demografie: Sonde 1869–1921", href: "demografie.html#sonda" },
      { label: "Studie s tabulkami (.md)", labelEn: "Full Study (.md)", labelDe: "Studie öffnen (.md)", href: "docs/sonda_demografie_scitani_1869_1921.md" },
      { label: "Příběh: Hloubkové sondy", labelEn: "Story: Deep Dives", labelDe: "Chronik: Tiefensonden", href: "pribeh.html#story-probes-container" }
    ]
  },
  {
    id: "news_2026_11_24_sonda_kuriozity_matriky",
    date: "2026-11-24",
    category: "analysis",
    badge: "Badatelská sonda (1591–1944)",
    badgeEn: "Microhistory Probe (1591–1944)",
    badgeDe: "Mikrohistorische Sonde (1591–1944)",
    title: "Archivní zajímavosti na webu: vojáci, celníci, 3 Josefové Šolcové i 21 stop Ahnenpassu (lit. dat 1939–1944)",
    titleEn: "Archival Highlights Added to the Chronicle: Soldiers, Customs Officers & 21 WWII Ahnenpass Pencil Notes (1591–1944)",
    titleDe: "Archiv-Funde online: Soldaten, Zöllner, 3 namensgleiche Josef Scholz & 21 Ahnenpass-Vermerke (1591–1944)",
    summary: "Všech 6 hlavních mikrohistorických objevů z 2 659 zápisů předfarních matrik je nyní zpracováno jako 6 karet s přímými dotazy v Příběhu obce a v nové studii docs/sonda_predfarni_matriky_1591_1784.md: farář Egenhoffer (1621), chrám před r. 1734 (150+ zápisů), pluky Esterházyho a Colloreda, 3 současníci Josefové Šolcové, 21 válečných přípisů lit. dat i záhada kurzivy K/R (Kittner/Kytner).",
    summaryEn: "All 6 microhistorical discoveries from 2,659 pre-parish register entries are now featured on the Story page with direct filtered links to the Parish Registers table and in docs/sonda_predfarni_matriky_1591_1784.md: pre-1622 married pastor Egenhoffer, pre-1734 church mentions (150+), imperial regiments, customs officers, 21 WWII lit. dat Ahnenpass notes, and the cursive K/R (Kittner/Kytner) finding.",
    summaryDe: "Alle 6 mikrohistorischen Entdeckungen aus 2.659 Vor-Pfarr-Matrik-Einträgen sind nun mit Direktfiltern auf der Chronik-Seite und in docs/sonda_predfarni_matriky_1591_1784.md zugänglich: verheirateter Pfarrer Egenhoffer (1621), Vorgängerkirche ab 1655, Regimenter Esterházy/Colloredo, Zöllner, 21 NS-Ahnenpass-Notizen (1939–1944) und die K/R-Auflösung Kittner/Kytner.",
    links: [
      { label: "Příběh: Zajímavosti & Sondy", labelEn: "Story: Curiosities & Probes", labelDe: "Chronik: Kuriosa & Sonden", href: "pribeh.html#story-facts-container" },
      { label: "Studie s citacemi (.md)", labelEn: "Deep-Dive Study (.md)", labelDe: "Sonde lesen (.md)", href: "docs/sonda_predfarni_matriky_1591_1784.md" },
      { label: "Matriky 1591–1784", labelEn: "Parish Registers", labelDe: "Matriken öffnen", href: "obyvatele.html#parish" }
    ]
  },
  {
    id: "news_2026_11_24_matriky_1591_1784_komplet",
    date: "2026-11-24",
    category: "census",
    badge: "Matriky 1591–1784 (5/5 svazků)",
    badgeEn: "Registers 1591–1784 (5/5 Complete)",
    badgeDe: "Matriken 1591–1784 (5/5 Komplett)",
    title: "Kompletní vytěžení všech 5 předfarních matrik (1591–1784): 2 659 záznamů napříč 910 skeny a 114 rody!",
    titleEn: "All 5 Pre-Parish Registers Completed (1591–1784): 2,659 Records Across 910 Scans & 114 Lineages",
    titleDe: "Alle 5 Vor-Pfarr-Matriken abgeschlossen (1591–1784): 2.659 Einträge auf 910 Scans & 114 Familienlinien",
    summary: "Závěrečným přepisem celé druhé lukavické matriky 83-2 (1672–1702, 281 skenů -> 839 záznamů: 454 N, 129 O, 256 Z) je dokončeno všech 910 skenů nejstarších pomezních knih 2-8336, 83-1, 83-2, 109-1 a 109-2. Webový korpus nyní čítá 2 659 záznamů (2 026 N, 211 O, 422 Z; 114 rodových linií v čele s rody Wagner 250×, Lux 232×, Esler 222×, Adler 141×, Schroller 127×, Scholtz 117×) a přes 150 dokladů staršího chrámu před r. 1734.",
    summaryEn: "Finishing the second Lukavice register 83-2 (1672–1702, 281 scans, 839 verified entries: 454 baptisms, 129 marriages, 256 burials) completes all 910 scans across all 5 earliest parish volumes (2-8336, 83-1, 83-2, 109-1, 109-2): 2,659 cumulative records spanning 114 family lineages (Wagner 250, Lux 232, Esler 222, Adler 141) and 150+ pre-1734 church records.",
    summaryDe: "Mit dem Abschluss der zweiten Lukawitzer Matrik 83-2 (1672–1702, 281 Scans -> 839 gesicherte Einträge) sind alle 910 Scans der 5 ältesten Bücher (2-8336, 83-1, 83-2, 109-1, 109-2) komplett erfasst: 2.659 Einträge über 114 Familienlinien sowie über 150 Belege der Vorgängerkirche vor 1734.",
    links: [
      { label: "Otevřít Matriky 1591–1784", labelEn: "Open Parish Registers", labelDe: "Matriken öffnen", href: "obyvatele.html#parish" },
      { label: "Kronika: kap. II.–III.", labelEn: "Chronicle Ch. II–III", labelDe: "Chronik Kap. II–III", href: "pribeh.html" }
    ]
  },
  {
    id: "news_2026_11_24_matrika_109_1",
    date: "2026-11-24",
    category: "census",
    badge: "Matrika 109-1 (1705–1753)",
    badgeEn: "Register 109-1 (1705–1753)",
    badgeDe: "Matrik 109-1 (1705–1753)",
    title: "Kompletní vytěžení nekořské matriky 109-1 (899 křtů 1705–1753): celníci, kostelník, kantoři i rody Lux a Wagner",
    titleEn: "Complete Extraction of Nekoř Register 109-1 (899 Baptisms 1705–1753): Customs Officers, Sacristan & Schoolmasters",
    titleDe: "Volltranskription der Nekoržer Matrik 109-1 (899 Taufen 1705–1753): Zöllner, Küster & Kantoren",
    summary: "Přímým čtením všech 213 snímků nejstarší nekořské matriky 109-1 přibylo 899 ověřených křtů z Českých Petrovic (kumulativně již 1 820 záznamů napříč 92 rodovými liniemi). Pramen dokládá české zápisy od 10. 12. 1705 ('wsse z czeských Petrowicz'), křty přímo 'in Ecclesia SS. Petri et Pauli' (1726), kováře a kostelníka Josepha Schrollera (Aedituus 1735), posloupnost celníků (J. Scholtz, A. Seiffert, F. Schoker), kantory A. Ruprechta a J. Wagnera i nejsilnější rody Lux (99×), Wagner (94×), Esler (61×) a Schroller (46×).",
    summaryEn: "Completed transcription of all 213 scans in the earliest Nekoř baptism register 109-1 (899 verified entries, raising the pre-1784 web corpus to 1,820 records across 92 lineages). Documents Czech entries starting 10 Dec 1705, baptisms in Petersdorf Church (1726), sacristan Josephus Schroller (1735), customs officers (Scholtz, Seiffert, Schoker), and schoolmasters (Ruprecht, Katzer, Wagner).",
    summaryDe: "Alle 213 Scans der ältesten Nekoržer Matrik 109-1 vollständig erfasst (899 verifizierte Taufen; insgesamt nun 1.820 Einträge vor 1784). Belegt tschechische Einträge ab 10. 12. 1705, Taufen in der Petersdorfer Kirche (1726), Zöllner (Scholtz, Seiffert, Schoker), Küster J. Schroller (1735) und Lehrer (Ruprecht, Wagner).",
    links: [
      { label: "Otevřít Matriky 1591–1784", labelEn: "Open Parish Registers", labelDe: "Matriken öffnen", href: "obyvatele.html#parish" },
      { label: "Kronika: kap. III.", labelEn: "Chronicle Ch. III", labelDe: "Chronik Kap. III", href: "pribeh.html" }
    ]
  },
  {
    id: "news_2026_11_24_matrika_109_2",
    date: "2026-11-24",
    category: "census",
    badge: "Matrika 109-2 (1753–1784)",
    badgeEn: "Register 109-2 (1753–1784)",
    badgeDe: "Matrik 109-2 (1753–1784)",
    title: "Kompletní přepis nekořské matriky 109-2 (397 křtů 1753–1769): přesný předěl přechodu do vlastní knihy 23-1",
    titleEn: "Complete Transcription of Nekoř Register 109-2 (397 Baptisms 1753–1769): Exact Cutoff Before Register 23-1",
    titleDe: "Volltranskription der Nekoržer Matrik 109-2 (397 Taufen 1753–1769): Nahtloser Übergang zum Taufbuch 23-1",
    summary: "Přímým čtením všech 130 aktivních snímků nekořské matriky 109-2 přibylo do webového korpusu 397 ověřených křtů (celkem již 921 záznamů). Zápisy pro České Petrovice končí přesně 28. 12. 1769 na sn. 134, kdežto v lednu 1770 již též kaplan P. Andreas Güntner otevírá samostatnou petrovickou knihu 23-1; doloženy rody Wagner (53×), Lux (39×), Esler (36×), Schroller (27×), Esterházyho (1764) i Colloredův pluk (1769).",
    summaryEn: "Completed extraction of all 130 active scans in Nekoř register 109-2, adding 397 verified baptisms (921 cumulative pre-1784 entries). Proves České Petrovice entries end precisely on 28 Dec 1769 (scan 134) as Chaplain P. Andreas Güntner launches standalone register 23-1 in 1770.",
    summaryDe: "Alle 130 aktiven Scans der Nekoržer Matrik 109-2 ausgewertet (397 verifizierte Taufen, insgesamt nun 921 Einträge). Belegt das exakte Ende am 28. 12. 1769 (Scan 134) vor Beginn der eigenen Petersdorfer Matrik 23-1 im Jahr 1770.",
    links: [
      { label: "Otevřít Matriky 1591–1784", labelEn: "Open Parish Registers", labelDe: "Matriken öffnen", href: "obyvatele.html#parish" },
      { label: "Kronika: kap. III.", labelEn: "Chronicle Ch. III", labelDe: "Chronik Kap. III", href: "pribeh.html" }
    ]
  },
  {
    id: "news_2026_11_24_matrika_83_1",
    date: "2026-11-24",
    category: "census",
    badge: "Matrika 83-1 (1646–1671)",
    badgeEn: "Register 83-1 (1646–1671)",
    badgeDe: "Matrik 83-1 (1646–1671)",
    title: "Vytěženo 334 zápisů z lukavické matriky 83-1 (1646–1671): předchůdce kostela již r. 1655 a škola od r. 1653",
    titleEn: "334 Records Extracted from Lukavice Register 83-1 (1646–1671): Pre-1734 Church & School Confirmed from 1653–1655",
    titleDe: "334 Einträge aus der Lukawitzer Matrik 83-1 (1646–1671): Vorgängerkirche 1655 & Schule ab 1653 belegt",
    summary: "Kompletním zpracováním všech 114 snímků nejstarší lukavické matriky 83-1 přibylo do webového rejstříku 334 ověřených záznamů (216 N, 71 O, 47 Z). Pramen překvapivě dokládá 18 sňatků 'w kosteli petrowskym' (od 5. 4. 1655) a 34 pohřbů 'prži Chramie Pani petrowskim' (1663–1671) téměř 80 let před stavbou barokního kostela r. 1734, první učitele/rektory (Johannes Preceptor 1653, Matis Langer 1657–†1669), rychtáře Adama Wagnera i vlnu úmrtí 1669–1671 (37 osob).",
    summaryEn: "Completed extraction of all 114 scans of Lukavice register 83-1 (334 verified records: 216 baptisms, 71 marriages, 47 burials), bringing total pre-1784 entries to 524. Documents 18 marriages (from 1655) and 34 burials (1663–1671) at the older Petersdorf church nearly 80 years before 1734, schoolmasters from 1653–1669, and the 1669–1671 mortality wave.",
    summaryDe: "Vollständige Auswertung der Lukawitzer Matrik 83-1 (114 Scans, 334 gesicherte Einträge: 216 Taufen, 71 Trauungen, 47 Begräbnisse; gesamt nun 524 Einträge vor 1784). Belegt 18 Trauungen 'w kosteli petrowskym' ab 1655, 34 Begräbnisse ab 1663 sowie Schulrektoren ab 1653.",
    links: [
      { label: "Otevřít Matriky 1591–1784", labelEn: "Open Parish Registers", labelDe: "Matriken öffnen", href: "obyvatele.html#parish" },
      { label: "Kronika: kap. III.", labelEn: "Chronicle Ch. III", labelDe: "Chronik Kap. III", href: "pribeh.html" }
    ]
  },
  {
    id: "news_2026_11_24_matrika_2_8336",
    date: "2026-11-24",
    category: "census",
    badge: "Matriky 1591–1624",
    badgeEn: "Registers 1591–1624",
    badgeDe: "Matriken 1591–1624",
    title: "Kompletní přepis nejstarší matriky Bartošovice 2-8336 (1591–1624): 153 ověřených + 37 sporných zápisů a nová záložka Matriky",
    titleEn: "Complete Transcription of the Oldest Parish Register 2-8336 (1591–1624): 153 Verified & 37 Disputed Entries",
    titleDe: "Volltranskription der ältesten Matrik 2-8336 (1591–1624): 153 gesicherte & 37 fragliche Einträge",
    summary: "Byla dokončena T0 mapa všech 5 předfarních matrik (1591–1784, 910 snímků) a kompletně přečten nejstarší svazek sign. 2-8336 (97 snímků). Odhaleno přesné rozlišení p. (Petersdorf) vs. B. (Batzdorf) již od r. 1594/1597, rychtáři, horní i dolní mlynáři (1596–1621), výslovný název 'Behmisch Pettersdorff' (1616–1621) i předbělohorský farář Tobias Egenhoffer přímo v obci.",
    summaryEn: "Completed T0 structural mapping across all 5 pre-1784 registers (910 scans) and full paleographic transcription of Bartošovice sign. 2-8336 (1591–1624: 153 verified + 37 disputed records), establishing the 'p.' vs 'B.' boundary from 1594/1597, mayors, millers (1596–1621), and pastor Tobias Egenhoffer 'zum Behmisch Pettersdorff' (1621–1622).",
    summaryDe: "T0-Strukturkartierung aller 5 älteren Matriken (1591–1784, 910 Scans) abgeschlossen und ältestes Kirchenbuch Sign. 2-8336 (97 Scans) vollständig transkribiert: 153 gesicherte und 37 strittige Einträge inkl. Dorfschulzen, Müllern (1596–1621), 'Behmisch Pettersdorff' (1616–1621) sowie Pfarrer Tobias Egenhoffer (1621–1622).",
    links: [
      { label: "Matriky 1591–1784", labelEn: "Registers 1591–1784", labelDe: "Matriken 1591–1784", href: "obyvatele.html#parish" },
      { label: "Kronika: kap. II.", labelEn: "Chronicle Ch. II", labelDe: "Chronik Kap. II", href: "pribeh.html" },
      { label: "Stáhnout korpus JSON", labelEn: "Download JSON Corpus", labelDe: "JSON-Korpus", href: "reference.html#prace" }
    ]
  },
  {
    id: "news_2026_11_23_audit",
    date: "2026-11-23",
    category: "analysis",
    badge: "Revize pramenů",
    badgeEn: "Source Audit",
    badgeDe: "Quellenrevision",
    title: "Hloubková kontrola pramenů: oprava demografické řady (882 r. 1880), půdy RÚIAN a přímých odkazů ARON/MZK/NPÚ",
    titleEn: "Forensic Source Audit: Corrected Population Peak (882 in 1880), RÚIAN Land Use & Direct Archive Links",
    titleDe: "Tiefenprüfung der Quellen: Korrektur der Zeitreihe (Max. 882 im Jahr 1880), RÚIAN-Flächen & direkte Archivlinks",
    summary: "Provedena křížová kontrola všech údajů proti primárním studiím: sjednocena řada ČSÚ 1654–2026 (max. 882 obyv. r. 1880), doplněna přesná struktura půdy RÚIAN 2026 (629,83 ha), opravena biografie F. Bařinky (*1911 Valašské Klobouky), správní příslušnost k panství Kyšperk, vyvrácena cholera 1866 a opraveny všechny přímé UUID odkazy do ARON, MZK Kramerius a NPÚ.",
    summaryEn: "Cross-checked every portal claim against primary studies: unified the 1654–2026 demographic series (882 peak in 1880), applied exact RÚIAN 2026 land-use breakdown (629.83 ha), corrected František Bařinka's birthplace (*1911 Valašské Klobouky) and Kyšperk estate history, removed unverified 1866 cholera claims, and linked direct verified ARON, MZK and NPÚ URLs.",
    summaryDe: "Alle Portalangaben gegen die Primärstudien geprüft: korrigierte Bevölkerungsreihe 1654–2026 (Max. 882 im Jahr 1880), exakte RÚIAN-Flächenstatistik 2026 (629,83 ha), präzisierte Biografie von F. Bařinka (*1911 Valašské Klobouky) sowie direkte ARON-, MZK- und NPÚ-Permalinks.",
    links: [
      { label: "Demografie 1654–2026", labelEn: "Demography 1654–2026", labelDe: "Demografie 1654–2026", href: "demografie.html" },
      { label: "Katalog pramenů", labelEn: "Source Catalog", labelDe: "Quellenkatalog", href: "reference.html" }
    ]
  },
  {
    id: "news_2026_11_23_launch",
    date: "2026-11-23",
    category: "feature",
    badge: "Spuštění portálu",
    badgeEn: "Portal Launch",
    badgeDe: "Portal-Start",
    title: "Otevření historického webu Českých Petrovic (170 objektů, 467 obyv. 1921 & grafové propojování)",
    titleEn: "Launch of the České Petrovice Historical Portal (170 mapped objects & 467 residents from 1921)",
    titleDe: "Veröffentlichung des Geschichtsportals Böhmisch Petersdorf (170 Objekte & 467 Einwohner 1921)",
    summary: "Byl spuštěn 7stránkový badatelský portál s interaktivní mapou ČÚZK/CENIA 1953, stránkovaným rejstříkem všech 467 obyvatel roku 1921, demografickými grafy (1654–2026) a clustrovací laboratoří osob.",
    summaryEn: "Launched the 7-page research portal featuring Leaflet maps with live CENIA 1953 & ČÚZK orthophotos, all 467 residents from the 1921 census, demographic charts (1654–2026), and entity-linking lab.",
    summaryDe: "Start des 7-seitigen Forschungsportals mit interaktiver Karte (inkl. CENIA 1953 & ČÚZK-Orthofotos), allen 467 Einwohnern 1921, Demografie-Diagrammen (1654–2026) und Verknüpfungslabor.",
    links: [
      { label: "Otevřít interaktivní mapu", labelEn: "Open Interactive Map", labelDe: "Karte öffnen", href: "mapa.html" },
      { label: "Rejstřík obyvatel", labelEn: "Inhabitant Registry", labelDe: "Einwohnerregister", href: "obyvatele.html" }
    ]
  },
  {
    id: "news_2026_11_22_census_467",
    date: "2026-11-22",
    category: "census",
    badge: "100% přepis 1921",
    badgeEn: "100% 1921 Census",
    badgeDe: "100% Zählung 1921",
    title: "Sloučeny všechny 4 úseky sčítání 1921 (143 archů, všech 467 přítomných obyvatel #1–#467)",
    titleEn: "Merged all 4 slices of the 1921 census (143 house sheets, all 467 present inhabitants #1–#467)",
    titleDe: "Alle 4 Teile der Volkszählung 1921 zusammengeführt (143 Bögen, alle 467 Einwohner #1–#467)",
    summary: "Byly sjednoceny úseky snímků 1–286 včetně doplnění chybějících záznamů z čp. 122, 130, 133 a 156 a jediné popsané rubové strany (sn. 114 čp. 61). Přepis 143 archů se 100 % shoduje s tištěným součtem 467 v Lexikonu 1924 (a opravuje OCR zkreslení 142 domů a 10 Čechoslováků).",
    summaryEn: "Unified scans 1–286 including previously omitted entries in No. 122, 130, 133, 156 and back continuation scan 114 (No. 61), achieving 100% match with the 467 total printed in Lexikon 1924 (fixing OCR misreads).",
    summaryDe: "Scans 1–286 vollständig vereint inkl. Rückseite Scan 114 (Nr. 61) – 100 % Übereinstimmung mit den 467 im Ortslexikon 1924 gedruckten Einwohnern.",
    links: [
      { label: "Vyhledat v sčítání 1921", labelEn: "Search 1921 Census", labelDe: "Zählung 1921 durchsuchen", href: "obyvatele.html" },
      { label: "Clustery & vazby", labelEn: "Clusters & Links", labelDe: "Cluster & Beziehungen", href: "cluster.html" }
    ]
  },
  {
    id: "news_2026_11_21_1910_revize",
    date: "2026-11-21",
    category: "analysis",
    badge: "Revize 1910 PO/PZ",
    badgeEn: "1910 PO/PZ Audit",
    badgeDe: "Revision 1910 PO/PZ",
    title: "Rekonstrukce třívrstvé revize sčítání 1910 (531 obyvatel) a Přehledu zvířectva (272 skotu, 127 koz)",
    titleEn: "Reconstructed 3-layer ink revision of 1910 census (531 inhabitants) & Livestock summary",
    titleDe: "Dreischichtige Tinte-Revision 1910 (531 Einw.) & Viehstand (272 Rinder, 127 Ziegen)",
    summary: "Analýza původních sumářů ze sčítání 1910 prokázala posun obcovací řeči ze 491/37 přes 492/36 na finálních 487 německých, 41 českých a 3 cizozemce a detailně zmapovala dobytek podle popisných čísel vč. podčísel 1a–74a.",
    summaryEn: "Analysis of the 1910 summary sheets reveals the shift from 491/37 through 492/36 to the final 487 German / 41 Czech / 3 foreign citizens, plus complete livestock by house.",
    summaryDe: "Analyse der drei Tintenschichten 1910 (491/37 -> 492/36 -> 487 DE / 41 CS / 3 Ausl.) inkl. komplettem Viehbestand.",
    links: [
      { label: "Demografie 1910–1921", labelEn: "Demography 1910–1921", labelDe: "Demografie 1910–1921", href: "demografie.html" }
    ]
  },
  {
    id: "news_2026_11_20_barinka_mza",
    date: "2026-11-20",
    category: "analysis",
    badge: "Trojmezí & F. Bařinka",
    badgeEn: "Tri-Border & WW2 Memory",
    badgeDe: "Dreiländereck & Zeitgeschichte",
    title: "Začleněny soudní pře 16. století (MZA Brno) a biografie Františka Bařinky (1911–1945, vazba na čp. 7)",
    titleEn: "Integrated 16th-century border lawsuits (MZA Brno) and biography of František Bařinka (1911–1945)",
    titleDe: "Grenzprozesse des 16. Jh. (MZA Brünn) & Biografie František Bařinka (1911–1945) integriert",
    summary: "Historie obce byla prohloubena o prameny z olomouckých zemských desek (1511, 1531) a o archivně ověřený životopis Františka Bařinky (*1911 Valašské Klobouky, v l. 1938–1939 spojeného s čp. 7), oběti potopení vězeňské lodi Thielbek.",
    summaryEn: "Expanded historical scope with 1511/1531 Moravian Land Table charters and the verified WWII biography of František Bařinka (*1911 Valašské Klobouky, 1938–1939 connection to House No. 7), who died aboard SS Thielbek.",
    summaryDe: "Erweiterung um Einträge der Landtafel Olmütz (1511, 1531) sowie die dokumentierte Biografie von František Bařinka (*1911 Valašské Klobouky, Verbindung zu Nr. 7 1938–1939).",
    links: [
      { label: "Příběh obce", labelEn: "Village Story", labelDe: "Ortsgeschichte", href: "pribeh.html" },
      { label: "Katalog pramenů", labelEn: "Source Catalog", labelDe: "Quellenkatalog", href: "reference.html" }
    ]
  }
];
