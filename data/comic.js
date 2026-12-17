// ============================================================================
// KOMIKSOVÁ KRONIKA ČESKÝCH PETROVIC (BÖHMISCH PETERSDORF, 1511–2026)
// Hybridní trojjazyčný modul (CZ / EN / DE): 6 stran • 18 obrazů ve stylu
// ligne claire bez vypáleného textu + ostré HTML/CSS bubliny a interaktivní
// prokliky na mapu, rejstřík obyvatel, demografii a archivní skeny.
// ============================================================================

const comicData = {
  badge: "🎨 Grafický výstup z pramenů",
  badgeEn: "🎨 Visual Chronicle from Primary Sources",
  badgeDe: "🎨 Grafische Chronik aus Primärquellen",
  title: "Kronika Českých Petrovic v obrazech (1511–2026)",
  titleEn: "The Chronicle of České Petrovice in Pictures (1511–2026)",
  titleDe: "Chronik von Böhmisch Petersdorf in Bildern (1511–2026)",
  subtitle: "Šest stran a osmnáct komiksových obrazů z pomezí Čech, Moravy a Kladska: od zemských sporů 16. století a předbělohorských matrik přes éru domáckých tkalců, sčítání 1869–1921 a válečnou hranici až po současnou horskou obec v Orlických horách.",
  subtitleEn: "Six pages and eighteen comic panels from the Bohemia–Moravia–Glatz borderland: from 16th-century land disputes and pre-White Mountain registers through the era of cottage weavers, the 1869–1921 censuses, and the wartime frontier to the modern Orlické hory village.",
  subtitleDe: "Sechs Seiten und achtzehn Comic-Bilder aus dem Dreiländereck Böhmen–Mähren–Glatz: von Grenzstreitigkeiten des 16. Jahrhunderts und Matriken vor 1620 über die Zeit der Hausweber, die Volkszählungen 1869–1921 und die Kriegsjahre bis zur heutigen Berggemeinde.",
  pages: [
    {
      id: "page-1",
      pageNumber: 1,
      roman: "I.",
      era: "1511–1672",
      eraEn: "1511–1672",
      eraDe: "1511–1672",
      title: "Trojmezí Čech, Moravy a Kladska & nejstarší farní svět",
      titleEn: "The Bohemia–Moravia–Glatz Tripoint & Earliest Parish World",
      titleDe: "Dreiländereck Böhmen–Mähren–Glatz & die älteste Pfarrwelt",
      subtitle: "Od hraničních sporů na mapách 16. století přes předbělohorskou bartošovickou matriku 2-8336 až k objevu staršího petrovického kostela (1655) v lukavických knihách.",
      subtitleEn: "From 16th-century border maps and pre-1620 Bartošovice register 2-8336 to the discovery of the older village church (1655) in Lukavice registers.",
      subtitleDe: "Von Grenzkarten des 16. Jahrhunderts über die Batzdorfer Matrik 2-8336 bis zur Entdeckung der älteren Petersdorfer Kirche (1655) in den Lukawitzer Büchern.",
      panels: [
        {
          id: "panel-01",
          number: 1,
          year: "1511–1579",
          yearEn: "1511–1579",
          yearDe: "1511–1579",
          location: "Horské sedlo nad Divokou Orlicí • pomezí Čech, Moravy a Kladska",
          locationEn: "Mountain pass above Divoká Orlice • Bohemia–Moravia–Glatz border",
          locationDe: "Bergsattel über der Wilden Adler • Grenze Böhmen–Mähren–Glatz",
          title: "Horské pomezí na prvních mapách a spory o hranici",
          titleEn: "The Mountain Borderland on Early Maps & Boundary Disputes",
          titleDe: "Das Gebirgsgrenzland auf frühen Karten & Grenzstreitigkeiten",
          image: "assets/comic/panel_01.jpg",
          narrator: "Nad údolím Divoké Orlice se stýkala panství Kladska (Mittelwalde – rod von Tschirnhaus), Králík (páni ze Žampachu, od r. 1577 Zdeněk z Valdštejna) a severomoravského Šilperka [doc][ed]. Zemské desky olomoucké (1511, 1531) a mapy M. Helwiga (1561 / [1579]) i P. Fabricia (1569) zachycují drsný pohraniční průsmyk.",
          narratorEn: "Above the Divoká Orlice valley met the estates of Glatz (Mittelwalde – von Tschirnhaus), Králíky (Lords of Žampach, from 1577 Zdeněk of Waldstein), and Moravian Šilperk [doc][ed]. Moravian Land Rolls (1511, 1531) and maps by M. Helwig (1561 / [1579]) and P. Fabricius (1569) chart this rugged mountain pass.",
          narratorDe: "Oberhalb der Wilden Adler trafen die Herrschaften Glatz (Mittelwalde – von Tschirnhaus), Grulich (Herren von Žampach, ab 1577 Zdeněk von Waldstein) und Schildberg aufeinander [doc][ed]. Die Olmützer Landtafel (1511, 1531) sowie Karten von M. Helwig (1561 / [1579]) und P. Fabricius (1569) dokumentieren diesen Gebirgspass.",
          bubbles: [
            {
              speaker: "Panský měřič (16. stol.)",
              speakerEn: "Estate Surveyor (16th c.)",
              speakerDe: "Herrschaftsvermesser (16. Jh.)",
              text: "Tady na hřebeni se stýkají hranice Čech, Moravy a Kladska – každý mezník a lesní cesta do Mittelwalde rozhoduje o příjmech panství!",
              textEn: "Here along the ridge meet the borders of Bohemia, Moravia, and Glatz—every boundary stone and forest track toward Mittelwalde defines our estate rights!",
              textDe: "Hier auf dem Kamm treffen die Grenzen Böhmens, Mährens und des Glatzer Landes zusammen – jeder Grenzstein und Weg nach Mittelwalde entscheidet über herrschaftliche Rechte!"
            },
            {
              speaker: "Horský osadník",
              speakerEn: "Mountain Settler",
              speakerDe: "Bergsiedler",
              text: "My v hlubokém sedle kácíme smrčí, klademe roubení a žijeme z toho, co hory dovolí – ať už se páni přou v Olomouci či v Kladsku.",
              textEn: "In this high saddle we clear spruce timber, raise log cottages, and live off what the mountains allow—no matter where lords dispute in Olomouc or Glatz.",
              textDe: "Wir hier im Bergsattel schlagen Fichten, zimmern Blockhäuser und leben von dem, was das Gebirge gibt – mögen die Herren in Olmütz oder Glatz streiten."
            }
          ],
          sourceNote: "Moravské zemské desky olomoucké II (1511, 1531) [ed]; MZA Brno B 10 kt. 79 & G 154 [inv]; Helwigova mapa Slezska (1561 / [1579]) v MZK [doc].",
          sourceNoteEn: "Moravian Land Rolls Olomouc II (1511, 1531) [ed]; MZA Brno B 10 kt. 79 & G 154 [inv]; Helwig's Map of Silesia (1561 / [1579]), MZK [doc].",
          sourceNoteDe: "Mährische Landtafel Olmütz II (1511, 1531) [ed]; MZA Brünn B 10 Kt. 79 & G 154 [inv]; Helwigs Schlesienkarte (1561 / [1579]), MZK [doc].",
          actions: [
            {
              label: "🗺️ Helwigova mapa (1561)",
              labelEn: "🗺️ Helwig Map (1561)",
              labelDe: "🗺️ Helwig-Karte (1561)",
              onclick: "openArchiveViewer('assets/maps/mapa_1561_helwig.jpg', 'Helwigova mapa Slezska (1561 / [1579])', 'Mollova sbírka MZK Brno [doc] – pomezí Kladska, Čech a Moravy.')"
            },
            {
              label: "📜 Zemské desky (1531)",
              labelEn: "📜 Land Rolls (1531)",
              labelDe: "📜 Landtafel (1531)",
              onclick: "openArchiveViewer('assets/archives/mzd2_1531_silperk_prodej_p346.jpg', 'Moravské zemské desky II (1531)', 'ZDO XXIII fol. 7 – prodej Šilperka a pohraniční majetky [ed].')"
            },
            {
              label: "📖 Kapitola I",
              labelEn: "📖 Chapter I",
              labelDe: "📖 Kapitel I",
              onclick: "switchStoryTab('chapters'); selectStoryChapter(0)"
            }
          ]
        },
        {
          id: "panel-02",
          number: 2,
          year: "1594–1622",
          yearEn: "1594–1622",
          yearDe: "1594–1622",
          location: "Farnost Bartošovice (sign. 2-8336) • ‚Behmisch Pettersdorff‘",
          locationEn: "Bartošovice Parish (reg. 2-8336) • 'Behmisch Pettersdorff'",
          locationDe: "Pfarre Batzdorf (Sign. 2-8336) • ‚Behmisch Pettersdorff‘",
          title: "Nejstarší matriční zápisy a předbělohorský ženatý farář",
          titleEn: "Earliest Register Entries & Pre-White Mountain Married Pastor",
          titleDe: "Älteste Matrikeneinträge & verheirateter Pfarrer vor 1620",
          image: "assets/comic/panel_02.jpg",
          narrator: "Kompletní přepis všech 97 snímků bartošovické matriky 2-8336 (1591–1624) přinesl 153 ověřených zápisů [doc]: od r. 1594 (Z) a 1597 (N, před B. 1. Batzdorf) jsou důsledně odlišovány České Petrovice (‚p./P.‘, ‚Vom Behmischen Pittersdorff‘). V letech 1621–1622 zde působil ženatý nekatolický farář Tobias Egenhoffer [doc].",
          narratorEn: "Complete transcription of all 97 folios of Bartošovice register 2-8336 (1591–1624) yielded 153 verified entries [doc]: from 1594 (burials) and 1597 (baptisms, right before 'B. 1. Batzdorf'), České Petrovice is marked 'p./P.' and 'Vom Behmischen Pittersdorff'. In 1621–1622, married non-Catholic pastor Tobias Egenhoffer served here [doc].",
          narratorDe: "Die vollständige Auswertung aller 97 Aufnahmen der Batzdorfer Matrik 2-8336 (1591–1624) ergab 153 gesicherte Einträge [doc]: Ab 1594 bzw. 1597 unterscheidet das Kürzel ‚p./P.‘ bzw. ‚Vom Behmischen Pittersdorff‘ eindeutig den Ort. 1621–1622 wirkte hier der verheiratete Pfarrer Tobias Egenhoffer [doc].",
          bubbles: [
            {
              speaker: "Farář Tobias Egenhoffer (1621)",
              speakerEn: "Pastor Tobias Egenhoffer (1621)",
              speakerDe: "Pfarrer Tobias Egenhoffer (1621)",
              text: "Do knihy píši ‚zum Behmisch Pettersdorff‘ – pro rody Adlerů, Wagnerů, Luxů i Schrollerů ať je každé křestní i úmrtní jméno věrně zachováno!",
              textEn: "I write 'zum Behmisch Pettersdorff' in the register—may every baptism and burial of the Adler, Wagner, Lux, and Schroller families be faithfully preserved!",
              textDe: "Ich trage ‚zum Behmisch Pettersdorff‘ ein – jeder Name der Familien Adler, Wagner, Lux und Schroller sei für die Nachwelt treu bewahrt!"
            },
            {
              speaker: "Paní farářová & sousedé",
              speakerEn: "Pastor's Wife & Villagers",
              speakerDe: "Pfarrersfrau & Nachbarn",
              text: "Píše se léto po Bílé hoře a časy se mění, ale tady v horském údolí ještě držíme naši víru i společnou farní knihu.",
              textEn: "The years after White Mountain bring uncertain times, yet here in our mountain valley we still hold fast to our faith and parish book.",
              textDe: "Nach der Schlacht am Weißen Berg ziehen raue Zeiten auf, doch hier im Gebirgstal halten wir noch an unserem Glauben und Kirchenbuch fest."
            }
          ],
          sourceNote: "SOA HK, matrika farnosti Bartošovice v O. h. sign. 2-8336 (1591–1624, 153 + 37 záznamů) [doc]; Šůla 2014 [lit].",
          sourceNoteEn: "SOA Hradec Králové, Bartošovice register 2-8336 (1591–1624, 153 + 37 entries) [doc]; Šůla 2014 [lit].",
          sourceNoteDe: "SOA Königgrätz, Matrik Batzdorf Sign. 2-8336 (1591–1624, 153 + 37 Einträge) [doc]; Šůla 2014 [lit].",
          actions: [
            {
              label: "📜 Sken matriky 2-8336 (1596)",
              labelEn: "📜 Scan 2-8336 (1596)",
              labelDe: "📜 Matrik-Scan 2-8336 (1596)",
              onclick: "openArchiveViewer('assets/archives/matrika_2_8336_1596.jpg', 'Bartošovická matrika 2-8336 (1596)', 'Nejstarší zápisy Českých Petrovic (značka p./P.) [doc].')"
            },
            {
              label: "🔍 Behmisch Pettersdorff",
              labelEn: "🔍 Behmisch Pettersdorff",
              labelDe: "🔍 Behmisch Pettersdorff",
              onclick: "openArchiveViewer('assets/archives/matrika_2_8336_behm_petersdorff.jpg', 'Zápis Behmisch Pettersdorff (2-8336)', 'Výslovné pojmenování Českých Petrovic a farář Egenhoffer (1621) [doc].')"
            },
            {
              label: "⛪ Matriční rejstřík (2 659)",
              labelEn: "⛪ Parish Register (2,659)",
              labelDe: "⛪ Matriken-Index (2.659)",
              onclick: "window.location.href='obyvatele.html#parish'"
            }
          ]
        },
        {
          id: "panel-03",
          number: 3,
          year: "1653–1672",
          yearEn: "1653–1672",
          yearDe: "1653–1672",
          location: "Farnost Lukavice (sign. 83-1 & 83-2) • starší chrám a škola",
          locationEn: "Lukavice Parish (reg. 83-1 & 83-2) • Older Church & School",
          locationDe: "Pfarre Lukawitz (Sign. 83-1 & 83-2) • Ältere Kirche & Schule",
          title: "Zapomenutý starší chrám (80 let před r. 1734!), rektor a rychtář",
          titleEn: "The Forgotten Older Church (80 Years Before 1734!), Schoolmaster & Reeve",
          titleDe: "Die ältere Kirche (80 Jahre vor 1734!), Schulmeister & Richter",
          image: "assets/comic/panel_03.jpg",
          narrator: "Přepis lukavických matrik 83-1 a 83-2 (1646–1702, celkem 1 173 záznamů) přinesl zásadní objev: více než 150 zápisů z let 1655–1702 (‚w kosteli petrowskym‘) dokládá v obci starší chrám téměř 80 let před barokní stavbou r. 1734 [doc]! Doloženi jsou i rektoři (Matis Langer †1669), rychtář Adam Wagner (†1672), mlynáři a vysloužilý voják [doc].",
          narratorEn: "Transcribing Lukavice registers 83-1 and 83-2 (1646–1702, 1,173 entries) revealed a major discovery: over 150 records from 1655–1702 ('in the Petrovice church') prove an older church stood here nearly 80 years before 1734 [doc], alongside schoolmasters (Matis Langer †1669), reeve Adam Wagner (†1672), millers, and a veteran soldier [doc].",
          narratorDe: "Die Auswertung der Lukawitzer Matriken 83-1 und 83-2 (1646–1702, 1.173 Einträge) brachte eine Entdeckung: Über 150 Belege (1655–1702, ‚w kosteli petrowskym‘) bezeugen eine Vorgängerkirche fast 80 Jahre vor dem Bau von 1734 [doc] – samt Schulmeister Matis Langer (†1669), Richter Adam Wagner (†1672), Müllern und einem Veteranen [doc].",
          bubbles: [
            {
              speaker: "Rychtář Adam Wagner († 1672) & rektor Matis Langer",
              speakerEn: "Reeve Adam Wagner († 1672) & Rector Matis Langer",
              speakerDe: "Richter Adam Wagner († 1672) & Rektor Matis Langer",
              text: "V našem starém kostele se křtí i oddává už od roku 1655, a ve škole učíme horské děti číst i psát!",
              textEn: "Weddings and burials have taken place at our older Petrovice church since 1655, and our school already teaches mountain children to read and write!",
              textDe: "In unserer alten Kirche finden seit 1655 Trauungen und Begräbnisse statt, und in der Schule unterrichten wir die Bergkinder!"
            },
            {
              speaker: "Mlynář & vysloužilý voják (1666–1672)",
              speakerEn: "Miller & Retired Soldier (1666–1672)",
              speakerDe: "Müller & abgedankter Soldat (1666–1672)",
              text: "Po třicetileté válce a Berní rule (57 usedlíků) se dolní mlýn znovu točí a i brněnský ‚Soldat Odankowany‘ našel klid u našeho chrámu.",
              textEn: "After the Thirty Years' War and the 1654 Tax Roll (57 farms), our mill wheel turns again and even a discharged soldier from Brno found rest by our church.",
              textDe: "Nach dem Dreißigjährigen Krieg und der Steuerrolle 1654 (57 Anwesen) dreht sich das Mühlrad wieder und ein abgedankter Soldat aus Brünn fand hier Heimat."
            }
          ],
          sourceNote: "SOA HK, matriky farnosti Lukavice 83-1 (1646–1671, 334 zápisů) a 83-2 (1672–1702, 839 zápisů) [doc]; Berní rula 1654 [lit].",
          sourceNoteEn: "SOA HK, Lukavice registers 83-1 (1646–1671, 334 entries) & 83-2 (1672–1702, 839 entries) [doc]; Berní rula 1654 [lit].",
          sourceNoteDe: "SOA HK, Matriken Lukawitz 83-1 (1646–1671, 334) & 83-2 (1672–1702, 839 Einträge) [doc]; Steuerrolle 1654 [lit].",
          actions: [
            {
              label: "📜 Matrika 83-2 (1672)",
              labelEn: "📜 Register 83-2 (1672)",
              labelDe: "📜 Matrik 83-2 (1672)",
              onclick: "openArchiveViewer('assets/archives/matrika_83_2_petersdorf.jpg', 'Lukavická matrika sign. 83-2 (1672)', 'Doklady sňatků a pohřbů přímo v kostele petrovickém před r. 1734 [doc].')"
            },
            {
              label: "⚔️ Zápisy vojáků",
              labelEn: "⚔️ Soldier Records",
              labelDe: "⚔️ Soldaten-Einträge",
              onclick: "window.location.href='obyvatele.html?tab=parish&pq=Soldat#parish'"
            },
            {
              label: "🔬 Sonda 1591–1784",
              labelEn: "🔬 Probe 1591–1784",
              labelDe: "🔬 Studie 1591–1784",
              onclick: "switchStoryTab('probes')"
            }
          ]
        }
      ]
    },
    {
      id: "page-2",
      pageNumber: 2,
      roman: "II.",
      era: "1734–1806",
      eraEn: "1734–1806",
      eraDe: "1734–1806",
      title: "Barokní chrám, královští celníci a přečíslování domů",
      titleEn: "Baroque Church, Royal Customs Officers & House Renumbering",
      titleDe: "Barockkirche, königliche Zöllner & Hausnummern-Reform",
      subtitle: "Od dostavby barokního kostela sv. Petra a Pavla (1734) přes samostatnou lokálii (1784) a Repertorium až po přečíslování domů a epidemický rok 1806.",
      subtitleEn: "From the baroque Church of Sts. Peter and Paul (1734) through the independent curacy (1784) and Repertorium to the 1805/1806 renumbering and epidemic year 1806.",
      subtitleDe: "Vom Bau der Barockkirche St. Peter und Paul (1734) über die eigene Lokalie (1784) und das Repertorium bis zur Umnummerierung 1805/1806 und dem Seuchenjahr 1806.",
      panels: [
        {
          id: "panel-04",
          number: 4,
          year: "1734",
          yearEn: "1734",
          yearDe: "1734",
          location: "Kostel sv. Petra a Pavla (st. p. 57, ÚSKP 34598/6-4044) & Nekoř 109-1",
          locationEn: "Church of Sts. Peter & Paul (ÚSKP 34598/6-4044) & Nekoř 109-1",
          locationDe: "Kirche St. Peter & Paul (ÚSKP 34598/6-4044) & Nekorsch 109-1",
          title: "Dostavba barokního kostela a tři Josefové Šolcové",
          titleEn: "Completion of the Baroque Church & the Three Josef Scholtzes",
          titleDe: "Bau der Barockkirche & die drei Josef Scholtz",
          image: "assets/comic/panel_04.jpg",
          narrator: "V letech 1732–1734 vystavěli obyvatelé nový barokní kostel sv. Petra a Pavla (portál 1734, ÚSKP 1000146326_0001) [ed][inv]. Ve farní knize Nekoř 109-1 (899 křtů z let 1705–1753) musel farář pečlivě rozlišovat tři současníky jménem Josephus Scholtz podle řemesla: celníka (Teloniarius), pekaře (Pistor) a dolního mlynáře (in büsenmühl) [doc].",
          narratorEn: "In 1732–1734, villagers built the baroque Church of Sts. Peter and Paul (portal dated 1734, heritage ID 1000146326_0001) [ed][inv]. In Nekoř register 109-1 (899 baptisms, 1705–1753), the priest had to distinguish three contemporary men named Josephus Scholtz by trade: customs officer (Teloniarius), baker (Pistor), and lower miller (in büsenmühl) [doc].",
          narratorDe: "1732–1734 erbauten die Einwohner die barocke Kirche St. Peter und Paul (Portal 1734, Denkmalschutz 1000146326_0001) [ed][inv]. In der Nekorscher Matrik 109-1 (899 Taufen, 1705–1753) unterschied der Pfarrer drei namensgleiche Josephus Scholtz strikt nach Beruf: Zöllner (Teloniarius), Bäcker (Pistor) und Untermüller [doc].",
          bubbles: [
            {
              speaker: "Celník Josephus Scholtz (Teloniarius, † 1734)",
              speakerEn: "Customs Officer Josephus Scholtz († 1734)",
              speakerDe: "Zöllner Josephus Scholtz († 1734)",
              text: "Lešení z věže už jde dolů a na portálu září letopočet 1734! Jen v nekořské matrice se nás tři jmenovci pletou tak, že nám farář píše latinská řemesla.",
              textEn: "The tower scaffolding is coming down and 1734 shines on our portal! Only in the Nekoř register do the three of us share one name, so the priest notes each trade in Latin.",
              textDe: "Das Baugerüst am Turm fällt und die Jahreszahl 1734 prangt am Portal! Nur im Kirchenbuch muss uns drei Namensvettern der Beruf auseinanderhalten."
            },
            {
              speaker: "Pekař (Pistor) & dolní mlynář Scholtz",
              speakerEn: "Baker (Pistor) & Lower Miller Scholtz",
              speakerDe: "Bäcker (Pistor) & Untermüller Scholtz",
              text: "Tak je to správné – každý známe své místo: celní závora, pec s bochníky chleba a mlýnský náhon pod kopcem!",
              textEn: "Just as it should be—each keeps his post: the customs toll, the bread oven, and the millrace down in the valley!",
              textDe: "So ist es recht – jeder weiß seinen Platz: Schlagbaum, Backofen und der Mühlgraben im Tal!"
            }
          ],
          sourceNote: "SOA HK, Nekoř 109-1 (1705–1753, sn. 121) [doc]; Sommer 1836 [ed]; NPÚ ÚSKP 34598/6-4044 [inv].",
          sourceNoteEn: "SOA HK, Nekoř 109-1 (1705–1753, fol. 121) [doc]; Sommer 1836 [ed]; NPÚ ÚSKP 34598/6-4044 [inv].",
          sourceNoteDe: "SOA HK, Nekorsch 109-1 (1705–1753, Fol. 121) [doc]; Sommer 1836 [ed]; NPÚ ÚSKP 34598/6-4044 [inv].",
          actions: [
            {
              label: "⛪ Kostel na mapě",
              labelEn: "⛪ Church on Map",
              labelDe: "⛪ Kirche auf Karte",
              onclick: "window.location.href='mapa.html#house=kostel_sv_petra_a_pavla'"
            },
            {
              label: "📜 Matrika 109-1 (1734)",
              labelEn: "📜 Register 109-1 (1734)",
              labelDe: "📜 Matrik 109-1 (1734)",
              onclick: "openArchiveViewer('assets/archives/matrika_109_1_1734_petersdorf.jpg', 'Matrika Nekoř sign. 109-1 (1734–1735)', 'Zápis celníka J. Scholtze a dalších rodin po dostavbě chrámu [doc].')"
            },
            {
              label: "🛂 Celníci v rejstříku",
              labelEn: "🛂 Customs Officers",
              labelDe: "🛂 Zöllner-Einträge",
              onclick: "window.location.href='obyvatele.html?tab=parish&pq=Teloniar#parish'"
            }
          ]
        },
        {
          id: "panel-05",
          number: 5,
          year: "1770–1784",
          yearEn: "1770–1784",
          yearDe: "1770–1784",
          location: "Fara čp. 25 & vlastní křestní kniha sign. 23-1",
          locationEn: "Rectory čp. 25 & First Parish Register 23-1",
          locationDe: "Pfarrhaus Nr. 25 & eigene Taufmatrik Sign. 23-1",
          title: "Samostatná lokálie (1784), matrika 23-1 a kaplan svědkem",
          titleEn: "Independent Curacy (1784), Register 23-1 & Self-Witnessing Chaplain",
          titleDe: "Eigene Lokalie (1784), Matrik 23-1 & Kaplan als eigener Zeuge",
          image: "assets/comic/panel_05.jpg",
          narrator: "Od ledna 1770 navazuje na nekořskou 109-2 samostatná petrovická křestní kniha 23-1 (zavedená za kaplana P. Ondřeje Güntnera, jenž r. 1760 žertovně zapsal sám sebe za 1. svědka křtu) [doc]. V květnu 1784 vznikla samostatná lokálie a P. Franz Leo Kožischek(?) doplnil klíčové abecední Repertorium domů [doc].",
          narratorEn: "From January 1770, Petrovice kept its own baptism register 23-1 (started under chaplain Andreas Güntner, who in 1760 curiously listed himself as 1st witness at a baptism he performed) [doc]. In May 1784 an independent curacy was established, and P. Franz Leo Kožischek(?) compiled the alphabetical house Repertorium [doc].",
          narratorDe: "Ab Januar 1770 schloss an Nekorsch 109-2 das eigene Taufbuch 23-1 an (unter Kaplan Andreas Güntner, der sich 1760 selbst als 1. Taufzeugen eintrug) [doc]. Im Mai 1784 entstand die eigene Lokalie, und P. Franz Leo Kožischek(?) erstellte das Schlüssel-Repertorium der Hausnummern [doc].",
          bubbles: [
            {
              speaker: "Lokalista P. Franz Leo Kožischek(?) (1784)",
              speakerEn: "Local Priest P. Franz Leo Kožischek(?) (1784)",
              speakerDe: "Lokalist P. Franz Leo Kožischek(?) (1784)",
              text: "Od května 1784 máme pod patronátem Kyšperka vlastní lokálii! Repertorium v knize 23-1 navíc zachová přehled všech stavení před úpravou čísel.",
              textEn: "Since May 1784 we have our own curacy under Kyšperk patronage! The Repertorium in book 23-1 will preserve every household across house number changes.",
              textDe: "Seit Mai 1784 besitzen wir unter Geyersberger Patronat eine eigene Lokalie! Und das Repertorium in Buch 23-1 hält alle Häuser fest."
            },
            {
              speaker: "Vzpomínka na kaplana P. Güntnera",
              speakerEn: "Recalling Chaplain Güntner",
              speakerDe: "Erinnerung an Kaplan Güntner",
              text: "A pamatujete rok 1760? Když nikdo jiný nestál u křtitelnice, zapsal náš kaplan za prvního svědka sám sebe – hlavně že křest platil!",
              textEn: "Remember 1760? When no witness stood near the font, our chaplain entered himself as first witness—making sure the baptism stood recorded!",
              textDe: "Erinnern Sie sich an 1760? Als kein Pate zur Stelle war, schrieb sich unser Kaplan einfach selbst als ersten Zeugen ein!"
            }
          ],
          sourceNote: "SOA HK, FÚ České Petrovice sign. 23-1 (1770–1784, Repertorium s. 35) a Nekoř 109-2 (sn. 52, 134) [doc].",
          sourceNoteEn: "SOA HK, České Petrovice register 23-1 (1770–1784, Repertorium p. 35) & Nekoř 109-2 (fol. 52, 134) [doc].",
          sourceNoteDe: "SOA HK, Matrik Böhmisch Petersdorf 23-1 (1770–1784, Repertorium S. 35) & Nekorsch 109-2 (Fol. 52, 134) [doc].",
          actions: [
            {
              label: "📜 Repertorium 23-1",
              labelEn: "📜 Repertorium 23-1",
              labelDe: "📜 Repertorium 23-1",
              onclick: "openArchiveViewer('assets/archives/matrika_23_1_repertorium_s35.jpg', 'Repertorium v matrice 23-1 (sn. 35)', 'Abecední převodník starých a nových domovních čísel od P. Kožischka(?) [doc].')"
            },
            {
              label: "🏛️ Fara čp. 25 na mapě",
              labelEn: "🏛️ Rectory čp. 25",
              labelDe: "🏛️ Pfarrhaus Nr. 25",
              onclick: "window.location.href='mapa.html#house=cp25'"
            },
            {
              label: "📖 Kapitola III",
              labelEn: "📖 Chapter III",
              labelDe: "📖 Kapitel III",
              onclick: "switchStoryTab('chapters'); selectStoryChapter(2)"
            }
          ]
        },
        {
          id: "panel-06",
          number: 6,
          year: "1805–1806",
          yearEn: "1805–1806",
          yearDe: "1805–1806",
          location: "Statek čp. 1 & úmrtní kniha sign. 23-5 (sn. 28)",
          locationEn: "Farmstead čp. 1 & Death Register 23-5 (fol. 28)",
          locationDe: "Bauernhof Nr. 1 & Sterbematrik Sign. 23-5 (Fol. 28)",
          title: "Přečíslování domů (1805/1806) a epidemická zima",
          titleEn: "House Renumbering (1805/1806) & Epidemic Winter",
          titleDe: "Hausnummern-Reform (1805/1806) & Seuchenwinter",
          image: "assets/comic/panel_06.jpg",
          narrator: "Pozdně osvícenská konskripce let 1805–1806 změnila většinu adres (např. staré čp. 25 přešlo na čp. 40, zatímco jádrový statek čp. 1 zůstal čp. 1) — přechod výslovně datoval lokalista P. Joseph Ullrich v úmrtní matrice 23-5 právě uprostřed napoleonské epidemie r. 1806 (47 zemřelých) [doc].",
          narratorEn: "The 1805–1806 conscription changed most house addresses (e.g. old čp. 25 became new čp. 40, while core farmstead čp. 1 kept its number)—dated explicitly by priest Joseph Ullrich in death register 23-5 amidst the 1806 wartime fever epidemic (47 deaths) [doc].",
          narratorDe: "Die Konskription 1805/1806 änderte die meisten Hausnummern (z. B. alt Nr. 25 → neu Nr. 40, während Stammhof Nr. 1 blieb) – ausdrücklich datiert von Lokalist Joseph Ullrich in der Sterbematrik 23-5 inmitten der Epidemie von 1806 (47 Tote) [doc].",
          bubbles: [
            {
              speaker: "Lokalista P. Joseph Ullrich (1806)",
              speakerEn: "Priest Joseph Ullrich (1806)",
              speakerDe: "Lokalist Joseph Ullrich (1806)",
              text: "Zapišme přesně do matriky 23-5: pro rok 1806 přijímáme nová konskripční čísla z roku 1805! Jen statek čp. 1 si své číslo drží již od roku 1771.",
              textEn: "Let us record clearly in register 23-5: for 1806 we adopt the new conscription numbers of 1805! Only farmstead No. 1 keeps its number unchanged since 1771.",
              textDe: "Halten wir genau in Matrik 23-5 fest: Für 1806 gelten die neuen Konskriptionsnummern von 1805! Nur Stammhof Nr. 1 behält seine Nummer seit 1771."
            },
            {
              speaker: "Sousedé na návsi",
              speakerEn: "Villagers on the Lane",
              speakerDe: "Dorfbewohner auf der Gasse",
              text: "Nechť Bůh dá lepší časy – zlá zimní horečka letos vzala sedmačtyřicet duší a osada Čihák už dostává vlastní úmrtní svazek.",
              textEn: "May God grant calmer years—this winter fever took forty-seven souls, and neighboring Čihák now receives its own burial volume.",
              textDe: "Gebe Gott ruhigere Zeiten – das hitzige Fieber kostete heuer siebenundvierzig Menschenleben, und Tschihak erhält nun ein eigenes Sterbebuch."
            }
          ],
          sourceNote: "SOA HK, matrika Z sign. 23-5 (sn. 28, p. 45, 49, r. 1806) & matrika N sign. 23-1 (1771) [doc].",
          sourceNoteEn: "SOA HK, death register 23-5 (fol. 28, pp. 45, 49, year 1806) & baptism register 23-1 (1771) [doc].",
          sourceNoteDe: "SOA HK, Sterbematrik 23-5 (Fol. 28, S. 45, 49, Jahr 1806) & Taufmatrik 23-1 (1771) [doc].",
          actions: [
            {
              label: "📜 Matrika 23-5 (1806)",
              labelEn: "📜 Register 23-5 (1806)",
              labelDe: "📜 Matrik 23-5 (1806)",
              onclick: "openArchiveViewer('assets/archives/matrika_23_5_1806_umrti.jpg', 'Matrika zemřelých 23-5 (sn. 28, 1806)', 'Poznámka P. Josepha Ullricha o nových číslech domů z r. 1805/1806 [doc].')"
            },
            {
              label: "🔢 Konkordance čp. 40",
              labelEn: "🔢 Concordance čp. 40",
              labelDe: "🔢 Konkordanz Nr. 40",
              onclick: "window.location.href='mapa.html#house=cp40'"
            },
            {
              label: "⚰️ Krize úmrtnosti",
              labelEn: "⚰️ Mortality Crises",
              labelDe: "⚰️ Sterblichkeitskrisen",
              onclick: "window.location.href='demografie.html#krize'"
            }
          ]
        }
      ]
    },
    {
      id: "page-3",
      pageNumber: 3,
      roman: "III.",
      category: "census",
      era: "1869–1900",
      eraEn: "1869–1900",
      eraDe: "1869–1900",
      title: "Obživa a sčítání I.: Zlatá éra tkalců, škola a první turisté",
      titleEn: "Livelihoods & Censuses I: Golden Age of Weavers, School & Early Hikers",
      titleDe: "Erwerb & Zählungen I: Blütezeit der Weber, Schule & erste Wanderer",
      subtitle: "Od sčítání roku 1869 (869 obyv.) přes absolutní maximum 882 obyvatel (1880) a domácké tkalcovství (Lohnweber) až k úbytku na přelomu století.",
      subtitleEn: "From the 1869 census (869 residents) through the all-time peak of 882 inhabitants (1880) and handloom weaving (Lohnweber) to the turn-of-the-century decline.",
      subtitleDe: "Von der Volkszählung 1869 (869 Einw.) über das historische Maximum von 882 Einwohnern (1880) und die Hausweberei bis zum Umbruch um 1900.",
      panels: [
        {
          id: "panel-07",
          number: 7,
          censusYear: 1869,
          year: "Sčítání 1869",
          yearEn: "1869 Census",
          yearDe: "Zählung 1869",
          location: "Obecná škola čp. 27, statek čp. 1 (Umlauf), čp. 44 & fara čp. 25 • 869 obyv.",
          locationEn: "School čp. 27, Farm čp. 1 (Umlauf), čp. 44 & Rectory čp. 25 • 869 inhab.",
          locationDe: "Volksschule Nr. 27, Hof Nr. 1 (Umlauf), Nr. 44 & Pfarre Nr. 25 • 869 Einw.",
          title: "1869: Učitel Faltus, ‚handl‘ na jazyk a studenti v Praze",
          titleEn: "1869: Teacher Faltus, Language Exchange & Students in Prague",
          titleDe: "1869: Lehrer Faltus, Sprachwechsel & Studenten in Prag",
          image: "assets/comic/panel_07.jpg",
          narrator: "První moderní sčítání k 31. 12. 1869 (869 obyv.) ukazuje v 17domovém vzorku [doc] převahu námezdních tkalců (Lohnweber), ale i bohaté statky: z čp. 1 (Umlauf) a čp. 44 (Morawetz) studují synové v Praze, na faře čp. 25 působí P. Wenzl Sabata a u učitele Andrease Faltuse (čp. 27) bydlí česká dívka Marie Chaloupková (*1858) ‚zur Erlernung der deutschen Sprache‘ [doc].",
          narratorEn: "The first modern census on Dec 31, 1869 (869 residents) shows in a 17-house sample [doc] a majority of cottage weavers (Lohnweber) alongside prosperous farms: sons from čp. 1 (Umlauf) and čp. 44 (Morawetz) study in Prague, pastor Wenzl Sabata leads rectory čp. 25, and teacher Andreas Faltus (čp. 27) boards Czech girl Marie Chaloupková (*1858) 'to learn German' [doc].",
          narratorDe: "Die erste moderne Volkszählung vom 31. 12. 1869 (869 Einw.) zeigt neben zahlreichen Lohnwebern wohlhabende Höfe [doc]: Söhne aus Nr. 1 (Umlauf) und Nr. 44 (Morawetz) studieren in Prag, Pfarrer Wenzl Sabata leitet das Pfarrhaus Nr. 25 und Lehrer Andreas Faltus (Nr. 27) beherbergt Marie Chaloupková (*1858) ‚zur Erlernung der deutschen Sprache‘ [doc].",
          bubbles: [
            {
              speaker: "Učitel Andreas Faltus (*1804, čp. 27)",
              speakerEn: "Teacher Andreas Faltus (*1804, čp. 27)",
              speakerDe: "Lehrer Andreas Faltus (*1804, Nr. 27)",
              text: "Píšeš vzorně, Marie! Takový pobyt ‚na výměnu‘ pomůže dětem z českého podhůří k němčině a místním zase k sousedství.",
              textEn: "You write splendidly, Marie! Boarding in our border school gives children from the Czech foothills fluent German and builds lifelong neighborly ties.",
              textDe: "Du schreibst vorbildlich, Marie! Solch ein Kostaufenthalt hilft Kindern aus dem böhmischen Vorland beim Deutschlernen und stärkt die Nachbarschaft."
            },
            {
              speaker: "Student z čp. 1 / čp. 44 & rodiče",
              speakerEn: "Prague Student (čp. 1 / čp. 44) & Parents",
              speakerDe: "Prager Student (Nr. 1 / Nr. 44) & Eltern",
              text: "Sbohem na statku čp. 1! Vezu si do Prahy na Karmelitánskou kolej i gymnázium poctivou vůli našeho horského rodu.",
              textEn: "Farewell to farmstead No. 1! I carry the diligence of our mountain family with me to the Carmelite college and gymnasium in Prague.",
              textDe: "Lebt wohl auf Hof Nr. 1! Ich nehme den Fleiß unserer Gebirgsfamilie mit ans Prager Gymnasium und Kolleg."
            }
          ],
          sourceNote: "SOkA ÚO, OÚ Žamberk sčítání 1869 (čp. 1, 25, 27, 44; sn. 2, 75–76) [doc]; ČSÚ 869 obyv. [ed].",
          sourceNoteEn: "SOkA Ústí n. O., 1869 Census (čp. 1, 25, 27, 44; fol. 2, 75–76) [doc]; ČSÚ 869 residents [ed].",
          sourceNoteDe: "SOkA Ústí n. O., Volkszählung 1869 (Nr. 1, 25, 27, 44; Fol. 2, 75–76) [doc]; ČSÚ 869 Einw. [ed].",
          actions: [
            {
              label: "📜 Arch 1869: Škola čp. 27",
              labelEn: "📜 1869 Sheet: School čp. 27",
              labelDe: "📜 Bogen 1869: Schule Nr. 27",
              onclick: "openArchiveViewer('assets/archives/scitani_1869_cp27_skola.jpg', 'Sčítání 1869 – Obecná škola čp. 27', 'Učitel Andreas Faltus a česká schovanka Marie Chaloupková (sn. 75–76) [doc].')"
            },
            {
              label: "🏡 Statek čp. 1 (Umlauf)",
              labelEn: "🏡 Farm čp. 1 (Umlauf)",
              labelDe: "🏡 Hof Nr. 1 (Umlauf)",
              onclick: "window.location.href='mapa.html#house=cp1'"
            },
            {
              label: "📊 Obživa 1869 v Demografii",
              labelEn: "📊 1869 Livelihoods",
              labelDe: "📊 Erwerb 1869",
              onclick: "window.location.href='demografie.html#komiks'"
            }
          ]
        },
        {
          id: "panel-08",
          number: 8,
          censusYear: 1880,
          year: "1880–1890",
          yearEn: "1880–1890",
          yearDe: "1880–1890",
          location: "Tkalcovské chalupy, vodní mlýn čp. 152 & hostince • 882 obyv. (max.)",
          locationEn: "Weaver cottages, watermill čp. 152 & inns • 882 inhab. (peak)",
          locationDe: "Weberhäuser, Wassermühle Nr. 152 & Gasthäuser • 882 Einw. (Max.)",
          title: "Historické maximum 882 obyvatel: klapot stavů v každé chalupě",
          titleEn: "All-Time Peak of 882 Inhabitants: Handlooms in Every Cottage",
          titleDe: "Historisches Maximum 882 Einwohner: Webstühle in jedem Haus",
          image: "assets/comic/panel_08.jpg",
          narrator: "Mezi lety 1880 (historické maximum 882 obyvatel) a 1890 (876 obyvatel ve 157 domech) zažívají České Petrovice nejhustší zalidnění svých dějin [ed]. Téměř každá chalupa žije domáckým ručním tkalcovstvím (Lohnweber), pod kopcem klape vodní mlýn čp. 152 (rod Scholzů) a v čp. 67 (Hensel) i čp. 156 (Effenberger) kvetou krámky s hostinci [doc][ed].",
          narratorEn: "Between 1880 (all-time peak of 882 residents) and 1890 (876 residents in 157 houses), České Petrovice reached its highest population density in history [ed]. Nearly every cottage relied on handloom weaving (Lohnweber), while watermill čp. 152 (Scholz family) and shops/inns at čp. 67 and čp. 156 anchored village trade [doc][ed].",
          narratorDe: "Zwischen 1880 (Höchststand von 882 Einwohnern) und 1890 (876 Einwohner in 157 Häusern) erreichte der Ort seine höchste Bevölkerungsdichte [ed]. Fast jedes Häuschen lebte von der Handweberei (Lohnweber), dazu mahlte die Wassermühle Nr. 152 (Scholz) und blühten die Gasthäuser Nr. 67 und Nr. 156 [doc][ed].",
          bubbles: [
            {
              speaker: "Domácký tkadlec (Lohnweber)",
              speakerEn: "Home Handloom Weaver (Lohnweber)",
              speakerDe: "Hausweber (Lohnweber)",
              text: "Člunek létá od svítání do noci – na našem malém horském políčku by se devět set lidí neuživilo, ale plátno dává chléb celé vsi!",
              textEn: "The shuttle flies from dawn till night—our steep mountain fields alone could never feed nearly nine hundred people, but linen cloth sustains the entire village!",
              textDe: "Das Weberschiffchen fliegt vom Morgengrauen bis in die Nacht – unsere kargen Bergfelder allein würden keine neunhundert Menschen ernähren, doch die Leinwand trägt das Dorf!"
            },
            {
              speaker: "Mlynář z čp. 152 & hostinský",
              speakerEn: "Miller (čp. 152) & Innkeeper",
              speakerDe: "Müller (Nr. 152) & Gastwirt",
              text: "Ve sto padesáti sedmi domech je živo od rána do večera – žentour, mlýnské kolo i šenk jedou naplno!",
              textEn: "Across one hundred and fifty-seven houses life bustles from morning to night—the mill wheel and village tavern never stop turning!",
              textDe: "In den einhundertsiebenundfünfzig Häusern herrscht Hochbetrieb – Mühlrad und Gaststube stehen niemals still!"
            }
          ],
          sourceNote: "ČSÚ Historický lexikon obcí (1880: 882 obyv., 1890: 876 obyv. / 157 domů) [ed]; sčítání 1869/1921 čp. 67, 152, 156 [doc].",
          sourceNoteEn: "ČSÚ Historical Lexicon (1880: 882, 1890: 876 residents / 157 houses) [ed]; 1869/1921 censuses čp. 67, 152, 156 [doc].",
          sourceNoteDe: "ČSÚ Historisches Ortslexikon (1880: 882, 1890: 876 Einw. / 157 Häuser) [ed]; Zählungen 1869/1921 Nr. 67, 152, 156 [doc].",
          actions: [
            {
              label: "⚙️ Vodní mlýn čp. 152",
              labelEn: "⚙️ Watermill čp. 152",
              labelDe: "⚙️ Wassermühle Nr. 152",
              onclick: "window.location.href='mapa.html#house=cp152'"
            },
            {
              label: "🍺 Hostinec čp. 156",
              labelEn: "🍺 Inn čp. 156",
              labelDe: "🍺 Gasthaus Nr. 156",
              onclick: "window.location.href='mapa.html#house=cp156'"
            },
            {
              label: "📈 Dlouhodobý graf",
              labelEn: "📈 Long-Term Chart",
              labelDe: "📈 Langzeit-Diagramm",
              onclick: "window.location.href='demografie.html#dlouhodoby'"
            }
          ]
        },
        {
          id: "panel-09",
          number: 9,
          year: "1898–1900",
          yearEn: "1898–1900",
          yearDe: "1898–1900",
          location: "Horská hranice u Kladska • spolek B. D. O. • 657 obyv. (1900)",
          locationEn: "Glatz mountain border • B. D. O. hiking club • 657 inhab. (1900)",
          locationDe: "Glatzer Berggrenze • Gebirgsverein B. D. O. • 657 Einw. (1900)",
          title: "Krize tkalcovství, pašeráci a první horský spolek",
          titleEn: "Weaving Crisis, Smugglers & the First Mountain Club",
          titleDe: "Weberkrise, Schmuggler & der erste Gebirgsverein",
          image: "assets/comic/panel_09.jpg",
          narrator: "Konkurence továren srazila ruční tkalcovství na kolena: mezi lety 1890 a 1900 ztratila obec 219 obyvatel (pokles na 657 osob), mladí odcházeli za prací do pruského Kladska či Vídně a na hranici řádili pašeráci [ed]. Zároveň však průvodce z r. 1898 už doporučuje ‚B.-Petersdorf‘ (632 m n. m.) turistům horského spolku B. D. O. [ed].",
          narratorEn: "Factory competition devastated handloom weaving: between 1890 and 1900 the village lost 219 residents (dropping to 657), as youth migrated to Prussian Glatz or Vienna and smugglers clashed with guards along the border [ed]. Yet an 1898 guidebook already praised 'B.-Petersdorf' (632 m) and its B. D. O. mountain club [ed].",
          narratorDe: "Die Fabrikskonkurrenz traf die Handweber hart: 1890–1900 verlor das Dorf 219 Einwohner (Rückgang auf 657), Junge wanderten nach Preußisch-Glatz oder Wien ab und Schmuggler kreuzten die Grenze [ed]. Zugleich empfahl ein Reiseführer 1898 ‚B.-Petersdorf‘ (632 m) samt Gebirgsverein B. D. O. [ed].",
          bubbles: [
            {
              speaker: "Odcházející tkadlec (1900)",
              speakerEn: "Departing Weaver (1900)",
              speakerDe: "Fortziehender Weber (1900)",
              text: "Mechanické stavy v nížině nás připravily o výdělek – bereme kufry a jdeme za chlebem přes hranici do Kladska nebo do měst.",
              textEn: "Power looms in the lowlands took our living—we must pack our suitcases and seek factory work across the border in Glatz or in the cities.",
              textDe: "Die mechanischen Webstühle im Tal nehmen uns das Brot – wir packen die Koffer und suchen Arbeit jenseits der Grenze im Glatzer Land."
            },
            {
              speaker: "Turisté spolku B. D. O. (1898)",
              speakerEn: "B. D. O. Mountain Hikers (1898)",
              speakerDe: "Wanderer des Gebirgsvereins B. D. O. (1898)",
              text: "V průvodci píší pravdu: v ‚B.-Petersdorfu‘ u kameníka Josefa Pischela a v horských hostincích čekají krásné hřebenové výhledy!",
              textEn: "The 1898 guidebook is right: in 'B.-Petersdorf', under stone-mason Josef Pischel's mountain club, three welcoming inns and sweeping ridge vistas await!",
              textDe: "Der Führer von 1898 hat recht: In ‚B.-Petersdorf‘ beim Gebirgsverein des Steinmetzen Josef Pischel erwarten uns drei Gasthäuser und herrliche Kammblicke!"
            }
          ],
          sourceNote: "Führer durch das Adler-Gebirge (1898, s. 21) [ed]; Národní listy (1890–1905) [ed]; ČSÚ 1900 (657 obyv.) [ed].",
          sourceNoteEn: "Führer durch das Adler-Gebirge (1898, p. 21) [ed]; Národní listy (1890–1905) [ed]; ČSÚ 1900 (657 residents) [ed].",
          sourceNoteDe: "Führer durch das Adler-Gebirge (1898, S. 21) [ed]; Národní listy (1890–1905) [ed]; ČSÚ 1900 (657 Einw.) [ed].",
          actions: [
            {
              label: "📖 Průvodce 1898 (s. 21)",
              labelEn: "📖 Guidebook 1898 (p. 21)",
              labelDe: "📖 Reiseführer 1898 (S. 21)",
              onclick: "openArchiveViewer('assets/archives/tisk_1898_fuhrer_adlergebirge_p21.jpg', 'Führer durch das Adler-Gebirge (1898, s. 21)', 'První turistický popis Českých Petrovic, spolku B. D. O. a hostinců [ed].')"
            },
            {
              label: "📖 Kapitola VII",
              labelEn: "📖 Chapter VII",
              labelDe: "📖 Kapitel VII",
              onclick: "switchStoryTab('chapters'); selectStoryChapter(6)"
            }
          ]
        }
      ]
    },
    {
      id: "page-4",
      pageNumber: 4,
      roman: "IV.",
      category: "census",
      era: "1910–1921",
      eraEn: "1910–1921",
      eraDe: "1910–1921",
      title: "Obživa a sčítání II.: Kozy tkalců, tři vrstvy inkoustu & rok 1921",
      titleEn: "Livelihoods & Censuses II: Goats, Three Layers of Ink & 1921",
      titleDe: "Erwerb & Zählungen II: Ziegen der Weber, drei Tintenschichten & 1921",
      subtitle: "Kompletní sčítací a dobytčí archy let 1910 (531 přít. + 92 nepřít.) a 1921 (143 archů, 467 obyv.) odhalují sociální pyramidu, jazykovou revizi i stopy 1. světové války.",
      subtitleEn: "Complete 1910 (531 present + 92 absent) and 1921 (143 sheets, 467 residents) census records expose the social pyramid, ink revisions, and scars of WWI.",
      subtitleDe: "Vollständige Zählungsbogen 1910 (531 + 92 Abwesende) und 1921 (143 Bogen, 467 Einw.) enthüllen Sozialpyramide, Sprachenrevision und Weltkriegsspuren.",
      panels: [
        {
          id: "panel-10",
          number: 10,
          censusYear: 1910,
          year: "1910 (PZ)",
          yearEn: "1910 (Livestock)",
          yearDe: "1910 (Viehstand)",
          location: "137 obydlených domů • Přehled zvířectva (OÚ Žamberk inv. č. 607)",
          locationEn: "137 inhabited houses • Livestock Survey (inv. no. 607)",
          locationDe: "137 bewohnte Häuser • Viehstandszählung (Inv.-Nr. 607)",
          title: "25 koní sedláků vs. 127 koz ‚krav chudých‘ v chalupách",
          titleEn: "25 Farm Horses vs. 127 Goats ('The Poor Man's Cow')",
          titleDe: "25 Bauernpferde gegen 127 Ziegen (‚Kuh der kleinen Leute‘)",
          image: "assets/comic/panel_10.jpg",
          narrator: "Přehled zvířectva z 31. 12. 1910 přesně rýsuje sociální rozdělení vsi [doc]: 23 koňských statků drželo všech 25 koní (čp. 113 a 116 po páru) a největší stáda z 272 kusů skotu (čp. 88 mělo 15 ks), kdežto 55 chalup domkářů a tkalců chovalo pouze ‚krávu chudých‘ — celkem 127 koz [doc].",
          narratorEn: "The Dec 31, 1910 livestock census sharply maps the village class divide [doc]: 23 horse-owning farms held all 25 horses (čp. 113 and 116 held pairs) and the largest herds out of 272 cattle (čp. 88 held 15 head), while 55 weaver and cottager homes relied solely on 'the poor man's cow'—127 goats [doc].",
          narratorDe: "Die Viehstandsübersicht vom 31. 12. 1910 zeigt scharf die soziale Schichtung [doc]: 23 Bauernhöfe hielten alle 25 Pferde (Nr. 113 und 116 je zwei) und den Hauptteil der 272 Rinder (Nr. 88 hatte 15 Stück), während 55 Weberhäuschen nur auf die ‚Kuh des armen Mannes‘ setzten – 127 Ziegen [doc].",
          bubbles: [
            {
              speaker: "Sedlák ze statku (čp. 113 / čp. 88)",
              speakerEn: "Prosperous Farmer (čp. 113 / čp. 88)",
              speakerDe: "Vollbauer (Nr. 113 / Nr. 88)",
              text: "V obci je dvacet pět koní a dvě stě sedmdesát dva kusů skotu – kdo má potah a louky, ten horské hospodářství udrží!",
              textEn: "There are twenty-five horses and two hundred seventy-two cattle in the village—with a horse team and pastures, a mountain farm endures!",
              textDe: "Im Dorf gibt es fünfundzwanzig Pferde und zweihundertzweiundsiebzig Rinder – wer Gespann und Wiesen besitzt, hält den Berghof!"
            },
            {
              speaker: "Tkadlena u chalupy",
              speakerEn: "Cottage Weaver Woman",
              speakerDe: "Weberin am Häuschen",
              text: "A v našich pětapadesáti chalupách nás zachraňují kozy a slepice – bez mléka té ‚krávy chudých‘ bychom zimu nepřečkali.",
              textEn: "And in our fifty-five small cottages, goats and hens save us—without milk from the 'poor man's cow', we could never survive winter.",
              textDe: "Und in unseren fünfundfünfzig Häuschen retten uns Ziegen und Hühner – ohne die Milch der ‚kleinen Kuh‘ kämen wir durch keinen Winter."
            }
          ],
          sourceNote: "SOkA ÚO, OÚ Žamberk inv. č. 607 (Přehled zvířectva 1910: 25 koní, 272 skotu, 127 koz, 170 skut. prasat, 803 skut. drůbeže) [doc].",
          sourceNoteEn: "SOkA ÚO, inv. no. 607 (1910 Livestock Survey: 25 horses, 272 cattle, 127 goats, 170 actual pigs, 803 poultry) [doc].",
          sourceNoteDe: "SOkA ÚO, Inv.-Nr. 607 (Viehstand 1910: 25 Pferde, 272 Rinder, 127 Ziegen, 170 Schweine, 803 Geflügel) [doc].",
          actions: [
            {
              label: "📜 Arch PZ 1910 (sn. 2)",
              labelEn: "📜 1910 Livestock Sheet",
              labelDe: "📜 Bogen PZ 1910",
              onclick: "openArchiveViewer('assets/archives/scitani_1910_pz_s02.jpg', 'Přehled zvířectva 1910 (PZ sn. 2)', 'Podrobná evidence skotu, koní a koz podle čísel popisných [doc].')"
            },
            {
              label: "🐄 Půda & Dobytek 1910",
              labelEn: "🐄 Land & Livestock 1910",
              labelDe: "🐄 Boden & Vieh 1910",
              onclick: "window.location.href='demografie.html#hospodarstvi'"
            },
            {
              label: "🏡 Statek čp. 88 (15 skotu)",
              labelEn: "🏡 Farm čp. 88 (15 cattle)",
              labelDe: "🏡 Hof Nr. 88 (15 Rinder)",
              onclick: "window.location.href='mapa.html#house=cp88'"
            }
          ]
        },
        {
          id: "panel-11",
          number: 11,
          censusYear: 1910,
          year: "1910 (PO)",
          yearEn: "1910 (Summary)",
          yearDe: "1910 (Übersicht)",
          location: "Sumární arch PO 1910 (sn. 10) • 531 přítomných + 92 nepřítomných",
          locationEn: "1910 Population Summary (fol. 10) • 531 present + 92 absent",
          locationDe: "Bevölkerungsübersicht 1910 (Fol. 10) • 531 Anwesende + 92 Abwesende",
          title: "Tři vrstvy inkoustu: revize obcovací řeči (487 DE / 41 CS)",
          titleEn: "Three Layers of Ink: Language Revision (487 DE / 41 CS)",
          titleDe: "Drei Tintenschichten: Sprachenrevision (487 DE / 41 CS)",
          image: "assets/comic/panel_11.jpg",
          narrator: "Na součtovém listu Přehledu obyvatelstva z 31. 12. 1910 se zachovaly tři vrstvy revizního zápisu obcovací řeči [doc]: původní náčrt 491 DE / 37 CS byl přepsán na 492 / 36 a definitivně opraven fialovým i černým inkoustem na 487 německých, 41 českých (v 11 domech vč. fary čp. 25 a čp. 129) a 3 cizince [doc].",
          narratorEn: "The Dec 31, 1910 summary sheet preserves three sequential ink layers for everyday language (Umgangssprache) [doc]: an initial 491 DE / 37 CS draft was altered to 492 / 36 and finally revised in black and violet ink to 487 German, 41 Czech (in 11 houses incl. čp. 25 and 129), and 3 foreigners [doc].",
          narratorDe: "Auf dem Summenbogen vom 31. 12. 1910 sind drei Korrekturschichten der Umgangssprache erhalten [doc]: Der Erstentwurf 491 DE / 37 CS wurde auf 492 / 36 geändert und schließlich mit schwarzer und violetter Tinte auf 487 Deutsche, 41 Tschechen (in 11 Häusern) und 3 Ausländer revidiert [doc].",
          bubbles: [
            {
              speaker: "Revizní úředník s lupou",
              speakerEn: "Revision Clerk with Magnifier",
              speakerDe: "Revisionsbeamter mit Lupe",
              text: "Podívejte na čp. 25 (Fara) a čp. 129 (Hubálek)! Původní tužkový náčrt 491 ku 37 nesedí – opravujeme na 1/1 na faře a 3/5 u Hubálků!",
              textEn: "Look closely at čp. 25 (Rectory) and čp. 129 (Hubálek)! The first pencil tally of 491 to 37 is off—we must correct it to 1/1 at the rectory and 3/5 at Hubálek's!",
              textDe: "Sehen Sie auf Nr. 25 (Pfarre) und Nr. 129 (Hubálek)! Der erste Bleistiftentwurf 491 zu 37 stimmt nicht – korrigieren wir auf 1/1 und 3/5!"
            },
            {
              speaker: "Okresní písař s fialovým inkoustem",
              speakerEn: "District Clerk with Violet Ink",
              speakerDe: "Bezirksschreiber mit violetter Tinte",
              text: "Stvrzeno fialovým inkoustem: konečný stav je 487 německé, 41 české řeči a 3 cizozemci – plus 92 nepřítomných, z nichž dvě třetiny odešly až za hranice!",
              textEn: "Certified in violet ink: the final tally stands at 487 German, 41 Czech, and 3 foreigners—plus 92 absentees, two-thirds of them abroad!",
              textDe: "Mit violetter Tinte bestätigt: Endstand ist 487 Deutsch, 41 Tschechisch und 3 Ausländer – dazu 92 Abwesende, zwei Drittel davon im Ausland!"
            }
          ],
          sourceNote: "SOkA ÚO, OÚ Žamberk inv. č. 529 (PO 1910, sn. 10) a Hilfsausweis [doc].",
          sourceNoteEn: "SOkA ÚO, inv. no. 529 (1910 PO Summary, fol. 10) & Hilfsausweis [doc].",
          sourceNoteDe: "SOkA ÚO, Inv.-Nr. 529 (PO 1910, Fol. 10) & Hilfsausweis [doc].",
          actions: [
            {
              label: "📜 Sumář PO 1910 (sn. 10)",
              labelEn: "📜 1910 Summary (fol. 10)",
              labelDe: "📜 Übersicht 1910 (Fol. 10)",
              onclick: "openArchiveViewer('assets/archives/scitani_1910_po_s10.jpg', 'Sumární arch PO 1910 (sn. 10)', 'Tři vrstvy inkoustových korekcí obcovací řeči u čp. 142–160 a v součtech [doc].')"
            },
            {
              label: "🖋️ Graf jazykové revize",
              labelEn: "🖋️ Ink Revision Chart",
              labelDe: "🖋️ Sprachenrevision",
              onclick: "window.location.href='demografie.html#jazyk1910'"
            }
          ]
        },
        {
          id: "panel-12",
          number: 12,
          censusYear: 1921,
          year: "15. 2. 1921",
          yearEn: "Feb 15, 1921",
          yearDe: "15. 2. 1921",
          location: "Dům čp. 160, čp. 83 & čp. 61 • 143 archů, 467 obyvatel (100 % přepis)",
          locationEn: "House čp. 160, čp. 83 & čp. 61 • 143 sheets, 467 residents",
          locationDe: "Haus Nr. 160, Nr. 83 & Nr. 61 • 143 Bogen, 467 Einwohner",
          title: "První republika: finanční stráž, jizvy války a novorozeně na rubu",
          titleEn: "First Republic: Border Guards, War Scars & Newborn on the Reverse",
          titleDe: "Erste Republik: Finanzwache, Kriegsfolgen & ein Säugling auf der Rückseite",
          image: "assets/comic/panel_12.jpg",
          narrator: "Učitel české menšinové školy Josef Gruber sečetl 15. 2. 1921 všech 467 obyvatel (392 DE, 70 CS ve 26 domech, 5 ciz.) [doc]. Sám bydlel se 4 finančními strážníky vč. legionáře Františka Šlesingra v čp. 160. Sčítání odkrývá kráter mužů 30–44 let po válce, 41 vdov i porodní bábu Filomenu Adlerovou (čp. 83) spěchající za 4denní Marií Elsnerovou na jediný popsaný rub archu (čp. 61) [doc].",
          narratorEn: "Czech schoolteacher Josef Gruber recorded all 467 residents on Feb 15, 1921 (392 DE, 70 CS across 26 houses, 5 foreign) [doc]. He lodged with 4 border financial guards incl. legionary František Šlesinger at čp. 160. The census reveals the WWI male deficit (30–44 cohort), 41 widows, and midwife Filomena Adlerová (čp. 83) hurrying to 4-day-old Marie Elsnerová on the sole written reverse page (čp. 61) [doc].",
          narratorDe: "Lehrer Josef Gruber zählte am 15. 2. 1921 alle 467 Einwohner (392 DE, 70 CS in 26 Häusern, 5 Ausl.) [doc]. Mit vier Finanzwächtern samt Legionär František Šlesinger wohnte er in Nr. 160. Die Zählung zeigt Kriegslücken bei 30–44-jährigen Männern, 41 Witwen und Hebamme Filomena Adlerová (Nr. 83) auf dem Weg zur 4 Tage alten Marie Elsnerová (Nr. 61, einzige beschriebene Rückseite) [doc].",
          bubbles: [
            {
              speaker: "Strážmistr F. Šlesinger & komisař J. Gruber (čp. 160)",
              speakerEn: "Sgt. F. Šlesinger & Census Taker J. Gruber (čp. 160)",
              speakerDe: "Wachtmeister Šlesinger & Kommissär Gruber (Nr. 160)",
              text: "Všech sto čtyřicet tři archů mám sečtených! Zůstalo tu sedmačtyřicet setin méně dětí z válečných let a třetinu domů dnes vedou ženy a vdovy.",
              textEn: "All one hundred and forty-three sheets are tallied! Wartime birth rates fell by half, and over a quarter of all houses are now headed by women and widows.",
              textDe: "Alle einhundertdreiundvierzig Zählbogen sind erfasst! Die Kriegsgeburten sanken um fast die Hälfte, und über ein Viertel der Häuser führen Frauen und Witwen."
            },
            {
              speaker: "Porodní asistentka Filomena Adlerová (čp. 83)",
              speakerEn: "Midwife Filomena Adlerová (čp. 83)",
              speakerDe: "Hebamme Filomena Adlerová (Nr. 83)",
              text: "Pane učiteli, připište ještě na rub archu čp. 61 malou Marii Elsnerovou – narodila se před čtyřmi dny, jedenáctého února!",
              textEn: "Teacher, don't forget to enter baby Marie Elsnerová on the back of sheet No. 61—she was born just four days ago, on February 11th!",
              textDe: "Herr Lehrer, tragen Sie auf der Rückseite von Bogen Nr. 61 noch die kleine Marie Elsnerová nach – geboren vor vier Tagen, am 11. Februar!"
            }
          ],
          sourceNote: "SOkA ÚO, Sčítání 1921 (inv. č. 970, čp. 160 sn. 285, čp. 61 sn. 114, čp. 83) [doc]; Lexikon 1924 (s. 92) [doc][ed].",
          sourceNoteEn: "SOkA ÚO, 1921 Census (inv. no. 970, čp. 160 fol. 285, čp. 61 fol. 114, čp. 83) [doc]; 1924 Lexicon (p. 92) [doc][ed].",
          sourceNoteDe: "SOkA ÚO, Volkszählung 1921 (Inv.-Nr. 970, Nr. 160 Fol. 285, Nr. 61 Fol. 114, Nr. 83) [doc]; Ortslexikon 1924 (S. 92) [doc][ed].",
          actions: [
            {
              label: "📜 Arch 1921: Čp. 160",
              labelEn: "📜 1921 Sheet: čp. 160",
              labelDe: "📜 Bogen 1921: Nr. 160",
              onclick: "openArchiveViewer('assets/archives/scitani_1921_cp160_straz.jpg', 'Sčítací arch čp. 160 (15. 2. 1921)', 'Finanční stráž vč. F. Šlesingra a sčítací komisař Josef Gruber [doc].')"
            },
            {
              label: "👥 Rejstřík 467 obyvatel",
              labelEn: "👥 467 Residents Index",
              labelDe: "👥 Einwohner-Index (467)",
              onclick: "window.location.href='obyvatele.html'"
            },
            {
              label: "🔬 Demografická sonda",
              labelEn: "🔬 Demographic Probe",
              labelDe: "🔬 Demografische Sonde",
              onclick: "window.location.href='demografie.html#sonda'"
            }
          ]
        }
      ]
    },
    {
      id: "page-5",
      pageNumber: 5,
      roman: "V.",
      era: "1935–1945",
      eraEn: "1935–1945",
      eraDe: "1935–1945",
      title: "Kašparova chata, pevnost Adam & stín druhé světové války",
      titleEn: "Kašparova Chalet, Fort Adam & the Shadow of World War II",
      titleDe: "Kašpar-Baude, Festung Adam & der Schatten des Weltkriegs",
      subtitle: "Od otevření Kašparovy chaty KČST (1936) a vzpomínek MUDr. Josefa Moravce přes mnichovský zábor (1938) a 21 přípisů Ahnenpassu až k válečným letům v místních matrikách.",
      subtitleEn: "From the 1936 opening of Kašparova Chalet and Dr. Josef Moravec's memoirs through the 1938 Munich annexation and 21 Ahnenpass notes to wartime local parish records.",
      subtitleDe: "Von der Eröffnung der Kašpar-Baude (1936) und den Erinnerungen von Dr. Josef Moravec über den Oktober 1938 und 21 Ahnenpass-Vermerke bis zu den Kriegsjahren in den Ortsmatriken.",
      panels: [
        {
          id: "panel-13",
          number: 13,
          year: "1935–1936",
          yearEn: "1935–1936",
          yearDe: "1935–1936",
          location: "Vrch Adam (762 m n. m.) • Kašparova chata KČST & Tvrz Adam",
          locationEn: "Mt. Adam (762 m) • Kašparova Chalet KČST & Artillery Fort Adam",
          locationDe: "Adamsberg (762 m) • Kašpar-Baude KČST & Festung Adam",
          title: "MUDr. Moravec (85 let), Kašparova chata a beton tvrze Adam",
          titleEn: "Dr. Josef Moravec (85), Kašparova Chalet & Fort Adam",
          titleDe: "MUDr. Moravec (85), die Kašpar-Baude & Festung Adam",
          image: "assets/comic/panel_13.jpg",
          narrator: "V červenci 1935 vzpomínal v tisku 85letý rodák, lékař a zemský poslanec MUDr. Josef Moravec (*1850) na česko-německou školu svého dětství [ed]. Dne 21. 6. 1936 otevřel KČST na Adamu slavnostně Kašparovu chatu (91 211 Kč), zatímco od srpna 1936 hned vedle vyrůstala dělostřelecká tvrz Adam [ed][lit].",
          narratorEn: "In July 1935, 85-year-old native son Dr. Josef Moravec (*1850, physician and provincial deputy) shared memoirs of the village's bilingual school [ed]. On June 21, 1936, the Czech Tourist Club opened Kašparova Chalet on Mt. Adam (91,211 CZK), while from August 1936 artillery fort Adam rose right beside it [ed][lit].",
          narratorDe: "Im Juli 1935 erinnerte der 85-jährige Heimatsohn MUDr. Josef Moravec (*1850) an seine Kindheit [ed]. Am 21. 6. 1936 eröffnete der tschechische Touristenklub auf dem Adamsberg feierlich die Kašpar-Baude (91.211 Kč), während seit August 1936 daneben das Artilleriewerk Adam entstand [ed][lit].",
          bubbles: [
            {
              speaker: "MUDr. Josef Moravec (*1850)",
              speakerEn: "Dr. Josef Moravec (*1850)",
              speakerDe: "MUDr. Josef Moravec (*1850)",
              text: "V osmdesáti pěti letech rád vzpomínám na našeho učitele Faltuse – a hle, nad rodnou vsí dnes stojí nová chata turistů!",
              textEn: "At eighty-five I fondly recall our teacher Faltus—and look, a proud new tourist chalet now crowns the ridge above my native village!",
              textDe: "Mit fünfundachtzig Jahren denke ich gern an Lehrer Faltus zurück – und nun krönt diese schöne Schutzhütte den Kamm über meinem Heimatdorf!"
            },
            {
              speaker: "Turisté u Kašparovy chaty (21. 6. 1936)",
              speakerEn: "Hikers at Kašparova Chalet (1936)",
              speakerDe: "Wanderer an der Kašpar-Baude (1936)",
              text: "Z jedné strany krásná pohorská chata pro výletníky z celé země, z druhé strany však dělníci už lijí beton do pevnostních srubů na Adamu…",
              textEn: "On one side a welcoming mountain chalet for hikers, yet just across the ridge crews are already pouring concrete for the Adam fortress bunkers…",
              textDe: "Auf der einen Seite eine einladende Wanderhütte, doch auf dem Kamm gegenüber gießen Bauarbeiter schon Beton für die Festungsbunker…"
            }
          ],
          sourceNote: "Naše menšiny (červenec 1935, s. 114) [ed]; Turistický Hrádeček (červen 1936) [ed]; opevnění tvrze Adam [lit].",
          sourceNoteEn: "Naše menšiny (July 1935, p. 114) [ed]; Turistický Hrádeček (June 1936) [ed]; Fort Adam literature [lit].",
          sourceNoteDe: "Naše menšiny (Juli 1935, S. 114) [ed]; Turistický Hrádeček (Juni 1936) [ed]; Festung Adam [lit].",
          actions: [
            {
              label: "📰 MUDr. Moravec (1935)",
              labelEn: "📰 Dr. Moravec (1935)",
              labelDe: "📰 MUDr. Moravec (1935)",
              onclick: "openArchiveViewer('assets/archives/tisk_1935_nase_mensiny_moravec_p114.jpg', 'Naše menšiny (červenec 1935, s. 114)', 'Rozhovor k 85. narozeninám rodáka MUDr. Josefa Moravce [ed].')"
            },
            {
              label: "🏔️ Kašparova chata (1936)",
              labelEn: "🏔️ Kašparova Chalet (1936)",
              labelDe: "🏔️ Kašpar-Baude (1936)",
              onclick: "openArchiveViewer('assets/archives/tisk_1936_turisticky_hradecek_kasparova_chata.jpg', 'Turistický Hrádeček (červen 1936)', 'Zpráva o otevření Kašparovy chaty KČST na Adamově vrchu [ed].')"
            },
            {
              label: "👤 Profil MUDr. Moravce",
              labelEn: "👤 Dr. Moravec Profile",
              labelDe: "👤 Profil MUDr. Moravec",
              onclick: "window.location.href='obyvatele.html'"
            }
          ]
        },
        {
          id: "panel-14",
          number: 14,
          year: "1938–1944",
          yearEn: "1938–1944",
          yearDe: "1938–1944",
          location: "Říšská župa Sudety (Landkreis Grulich) • matriky 109-1 & 109-2",
          locationEn: "Reichsgau Sudetenland (Landkreis Grulich) • registers 109-1 & 109-2",
          locationDe: "Reichsgau Sudetenland (Landkreis Grulich) • Matriken 109-1 & 109-2",
          title: "Mnichovský zábor (1938) a 21 tužkových stop po Ahnenpassu",
          titleEn: "Munich Annexation (1938) & 21 Ahnenpass Pencil Marginalia",
          titleDe: "Münchner Abkommen (1938) & 21 Ahnenpass-Bleistiftvermerke",
          image: "assets/comic/panel_14.jpg",
          narrator: "Po Mnichovu v říjnu 1938 připadly České Petrovice k Německé říši (Landkreis Grulich), tvrz Adam padla bez boje a české menšinové instituce v čp. 160 zanikly [ed][lit]. Na okrajích barokních křtů v matrikách 109-1 a 109-2 (1743–1766) se dodnes dochovalo 21 tužkových přípisů ‚lit. dat 3/3 941‘ z dobového ověřování původu [doc].",
          narratorEn: "After the October 1938 Munich Agreement, the village was annexed into Nazi Germany (Landkreis Grulich), Fort Adam fell without a shot, and Czech institutions at čp. 160 closed [ed][lit]. In the margins of baroque baptisms (1743–1766) in registers 109-1 and 109-2, 21 wartime pencil notes ('lit. dat 3/3 941') for Ahnenpass ancestry checks survive [doc].",
          narratorDe: "Nach dem Münchner Abkommen im Oktober 1938 fiel das Dorf an den Reichsgau Sudetenland (Landkreis Grulich), Festung Adam wurde kampflos übergeben und die tschechischen Stellen in Nr. 160 schlossen [ed][lit]. In den Matriken 109-1 und 109-2 (1743–1766) blieben 21 Bleistiftvermerke (‚lit. dat 3/3 941‘) für den Ahnenpass erhalten [doc].",
          bubbles: [
            {
              speaker: "Odcházející český strážník & učitel (10/1938)",
              speakerEn: "Departing Czech Guard & Teacher (Oct 1938)",
              speakerDe: "Abziehender tschechischer Wächter & Lehrer (10/1938)",
              text: "Tvrz nad námi nevystřelila a nová hranice nás odřízla od vnitrozemí… Balíme školní knihy i prapor a odcházíme z čp. 160.",
              textEn: "The fortress above us never fired a shot, and the new border cuts us off from the interior… We pack our schoolbooks and leave čp. 160.",
              textDe: "Die Festung über uns gab keinen Schuss ab, und die neue Grenze trennt uns vom Landesinneren… Wir packen die Schulbücher und verlassen Nr. 160."
            },
            {
              speaker: "Farní archivář (1941–1944)",
              speakerEn: "Parish Archivist (1941–1944)",
              speakerDe: "Pfarrarchivar (1941–1944)",
              text: "Na staré listy z let 1743 až 1766 musíme tužkou připisovat data vydaných opisů ‚lit. dat 941–944‘ – tolik rodin dnes musí dokládat předky šest generací zpět.",
              textEn: "In the margins of 1743–1766 pages we mark 'lit. dat 941–944' in pencil—so many families now must trace their baptismal ancestry six generations back.",
              textDe: "Auf die Barockseiten von 1743–1766 schreiben wir mit Bleistift ‚lit. dat 941–944‘ – so viele Familien müssen heute Ahnen sechs Generationen zurück nachweisen."
            }
          ],
          sourceNote: "Mapa VZÚ Žamberk 1938 [doc]; přípisy lit. dat (21×) v matrikách 109-1 a 109-2 [doc].",
          sourceNoteEn: "VZÚ Žamberk Map 1938 [doc]; 21 'lit. dat' marginalia in registers 109-1 & 109-2 [doc].",
          sourceNoteDe: "Militärkarte VZÚ Senftenberg 1938 [doc]; 21 ‚lit. dat‘-Vermerke in 109-1 & 109-2 [doc].",
          actions: [
            {
              label: "🗺️ Vojenská mapa 1938",
              labelEn: "🗺️ Military Map 1938",
              labelDe: "🗺️ Militärkarte 1938",
              onclick: "openArchiveViewer('assets/maps/mapa_1938_pomezi_detail.jpg', 'Speciální mapa Žamberk (VZÚ 1938)', 'Detail pomezí Českých Petrovic s průběhem hranice a opevněného pásma [doc].')"
            },
            {
              label: "✏️ Přípisy lit. dat (21×)",
              labelEn: "✏️ 'lit. dat' Notes (21×)",
              labelDe: "✏️ ‚lit. dat‘-Vermerke (21×)",
              onclick: "window.location.href='obyvatele.html?tab=parish&pq=lit.%20dat#parish'"
            }
          ]
        },
        {
          id: "panel-15",
          number: 15,
          year: "1940–1945",
          yearEn: "1940–1945",
          yearDe: "1940–1945",
          location: "Kostel sv. Petra a Pavla, čp. 6 & matriky 23-8990 / 23-6334",
          locationEn: "Church of Sts. Peter & Paul, čp. 6 & registers 23-8990 / 23-6334",
          locationDe: "Kirche St. Peter & Paul, Nr. 6 & Matriken 23-8990 / 23-6334",
          title: "Válečný život vsi: biskupská vizitace 1940 a květnový přípis 1945",
          titleEn: "Wartime Village Life: 1940 Bishop's Visitation & May 1945 Entry",
          titleDe: "Kriegsalltag im Dorf: Bischofsvisitation 1940 & Eintrag vom Mai 1945",
          image: "assets/comic/panel_15.jpg",
          narrator: "Válečná léta v obci dokládají místní matriky: 2. 7. 1940 navštívil kostel litoměřický biskup A. A. Weber [doc][inv], digitalizovaná kniha zemřelých 23-8990 končí r. 1942 (32 civilních úmrtí za roky 1938–1942) a konec války v květnu 1945 odráží dodatečný křížek v oddací knize 23-6334 u válečného invalidy Franze Dolečka z čp. 6: ‚† 25. 5. 1945, Böhm. Petersdorf‘ [doc].",
          narratorEn: "Wartime village life is recorded directly in local parish registers: on July 2, 1940, Bishop A. A. Weber visited the church [doc][inv]; death register 23-8990 ends in 1942 (32 civilian deaths in 1938–1942); and May 1945 appears as a marginal cross in marriage book 23-6334 for war invalid Franz Doleček of čp. 6: '† 25. 5. 1945, Böhm. Petersdorf' [doc].",
          narratorDe: "Die Kriegsjahre vor Ort belegen die Pfarrbücher: Am 2. 7. 1940 visitierte Bischof A. A. Weber die Kirche [doc][inv], die Sterbematrik 23-8990 endet 1942 (32 Todesfälle 1938–1942), und das Kriegsende spiegelt ein Nachtrag im Trauungsbuch 23-6334 beim Kriegsinvaliden Franz Doleček aus Nr. 6: ‚† 25. 5. 1945, Böhm. Petersdorf‘ [doc].",
          bubbles: [
            {
              speaker: "Farník na cestě ke kostelu (1940–1944)",
              speakerEn: "Parishioner Walking to Church (1940–1944)",
              speakerDe: "Pfarrkind auf dem Kirchweg (1940–1944)",
              text: "V červenci 1940 nás přijel povzbudit litoměřický biskup Weber – ale čím déle válka trvá, tím více domů zůstává tichých a bez mužů.",
              textEn: "In July 1940 Bishop Weber came to encourage our parish—yet the longer the war drags on, the more cottages stand quiet without their men.",
              textDe: "Im Juli 1940 kam Bischof Weber zur Visitation – doch je länger der Krieg dauert, desto stiller werden die Häuser ohne ihre Männer."
            },
            {
              speaker: "Matrikář v květnu 1945 (23-6334)",
              speakerEn: "Parish Registrar in May 1945 (23-6334)",
              speakerDe: "Matrikenführer im Mai 1945 (23-6334)",
              text: "Zatímco kniha zemřelých končí rokem 1942, sem k sňatku válečného invalidy Franze Dolečka z čp. 6 připisuji poslední tečku za válkou: † 25. května 1945.",
              textEn: "While the death register closes in 1942, here beside war invalid Franz Doleček's marriage entry for čp. 6 I mark the war's final date: † May 25, 1945.",
              textDe: "Während das Sterbebuch 1942 endet, vermerke ich beim Trauungseintrag des Kriegsinvaliden Franz Doleček aus Nr. 6 das Kriegsende: † 25. Mai 1945."
            }
          ],
          sourceNote: "SOA HK, matrika Z 23-8990 (do 1942) a matrika O 23-6334 (sn. 140, fol. 135: † 25. 5. 1945 Franz Doleček čp. 6) [doc]; FÚ České Petrovice [inv].",
          sourceNoteEn: "SOA HK, death register 23-8990 (to 1942) & marriage register 23-6334 (fol. 140: † 25. 5. 1945 Franz Doleček čp. 6) [doc]; Parish Archive [inv].",
          sourceNoteDe: "SOA HK, Sterbematrik 23-8990 (bis 1942) & Trauungsmatrik 23-6334 (Fol. 140: † 25. 5. 1945 Franz Doleček Nr. 6) [doc]; Pfarrarchiv [inv].",
          actions: [
            {
              label: "🏡 Dům čp. 6 na mapě",
              labelEn: "🏡 House čp. 6 on Map",
              labelDe: "🏡 Haus Nr. 6 auf Karte",
              onclick: "window.location.href='mapa.html#house=cp6'"
            },
            {
              label: "📜 Matrika 23-8990",
              labelEn: "📜 Register 23-8990",
              labelDe: "📜 Matrik 23-8990",
              onclick: "openArchiveViewer('assets/archives/matrika_23_8990_1918_umrti.jpg', 'Matrika zemřelých sign. 23-8990', 'Pramenná kniha úmrtí končící válečným rokem 1942 [doc].')"
            },
            {
              label: "📖 Kapitola IX",
              labelEn: "📖 Chapter IX",
              labelDe: "📖 Kapitel IX",
              onclick: "switchStoryTab('chapters'); selectStoryChapter(8)"
            }
          ]
        }
      ]
    },
    {
      id: "page-6",
      pageNumber: 6,
      roman: "VI.",
      era: "1945–2026",
      eraEn: "1945–2026",
      eraDe: "1945–2026",
      title: "Poválečné dosídlení, 55 zaniklých chalup & paměť údolí",
      titleEn: "Post-War Resettlement, 55 Vanished Cottages & Living Memory",
      titleDe: "Neubesiedlung, 55 verschwundene Häuser & Erinnerung des Tals",
      subtitle: "Od založení 104. jednoty Sokola roku 1946 přes zánik třetiny domů na horských svazích až k dnešní samostatné obci (157 obyv.) a pojistce proti 7 Petrovicím.",
      subtitleEn: "From founding the 104th Sokol unit in 1946 and the disappearance of a third of hillside cottages to today's independent village (157 residents) and our 7-Petrovice safeguard.",
      subtitleDe: "Von der Gründung des 104. Sokol-Vereins 1946 und dem Verschwinden eines Drittels der Berghäuser bis zur heutigen Gemeinde (157 Einw.) und den 7 Namensvettern.",
      panels: [
        {
          id: "panel-16",
          number: 16,
          year: "1945–1946",
          yearEn: "1945–1946",
          yearDe: "1945–1946",
          location: "Usedlost čp. 145 (Josef Voksa) & Sokolské zprávy (4. 5. 1946)",
          locationEn: "Farmstead čp. 145 (Josef Voksa) & Sokol News (May 4, 1946)",
          locationDe: "Hof Nr. 145 (Josef Voksa) & Sokol-Nachrichten (4. 5. 1946)",
          title: "Vysídlení, noví osídlenci a 104. jednota Sokola (1946)",
          titleEn: "Displacement, New Settlers & the 104th Sokol Unit (1946)",
          titleDe: "Aussiedlung, Neusiedler & der 104. Sokol-Verein (1946)",
          image: "assets/comic/panel_16.jpg",
          narrator: "Po odsunu původního německojazyčného obyvatelstva klesl počet obyvatel ze 443 (1930) na 196 (1949) a 179 (1950) [ed]. Nově příchozí osídlenci spolu s místním českým starousedlíkem a předsedou správní komise Josefem Voksou z čp. 145 založili 31. 3. 1946 v obci 104. jednotu Sokola [ed].",
          narratorEn: "After the post-war expulsion of German-speaking residents, the population fell from 443 (1930) to 196 (1949) and 179 (1950) [ed]. Newly arrived Czech settlers joined local resident and administrative chairman Josef Voksa of čp. 145 to found the 104th Sokol unit on March 31, 1946 [ed].",
          narratorDe: "Nach der Aussiedlung der deutschsprachigen Bevölkerung sank die Einwohnerzahl von 443 (1930) auf 196 (1949) und 179 (1950) [ed]. Neusiedler gründeten gemeinsam mit dem alteingesessenen Josef Voksa (Nr. 145) am 31. 3. 1946 die 104. Sokol-Einheit [ed].",
          bubbles: [
            {
              speaker: "Josef Voksa (čp. 145, předseda správní komise)",
              speakerEn: "Josef Voksa (čp. 145, Administrative Chairman)",
              speakerDe: "Josef Voksa (Nr. 145, Vorsitzender)",
              text: "Vítejte v Českých Petrovicích! Spolu s bratry Kadičem a Flanderkou tu dne 31. března 1946 zakládáme 104. jednotu Sokola – ať se horská ves znovu rozžije!",
              textEn: "Welcome to České Petrovice! Together with brothers Kadič and Flanderka, on March 31, 1946 we launch the 104th Sokol unit—let our mountain village thrive anew!",
              textDe: "Willkommen in České Petrovice! Gemeinsam mit Kadič und Flanderka gründen wir am 31. März 1946 den 104. Sokol-Verein – auf dass neues Leben ins Tal kehrt!"
            },
            {
              speaker: "Noví osídlenci u vozu",
              speakerEn: "New Settlers by the Wagon",
              speakerDe: "Neusiedler am Wagen",
              text: "Ze čtyř set čtyřiceti lidí zbyla ani ne polovina, ale ze starých statků a nových rukou vykřešeme nový začátek.",
              textEn: "Fewer than half of the pre-war four hundred and forty remain, yet with old farmsteads and willing hands we will build a fresh beginning.",
              textDe: "Nicht einmal die Hälfte der einst vierhundertvierzig Bewohner blieb, doch aus alten Höfen und neuen Händen wächst ein Neuanfang."
            }
          ],
          sourceNote: "Sokolské zprávy (4. 5. 1946, s. 4) [ed]; Seznam obcí 1949 & ČSÚ [ed]; MNV & NPF Žamberk [inv].",
          sourceNoteEn: "Sokolské zprávy (May 4, 1946, p. 4) [ed]; 1949 Municipal List & ČSÚ [ed]; MNV & NPF Žamberk [inv].",
          sourceNoteDe: "Sokolské zprávy (4. 5. 1946, S. 4) [ed]; Ortsverzeichnis 1949 & ČSÚ [ed]; MNV & NPF Senftenberg [inv].",
          actions: [
            {
              label: "📰 Sokolské zprávy (1946)",
              labelEn: "📰 Sokol News (1946)",
              labelDe: "📰 Sokol-Nachrichten (1946)",
              onclick: "openArchiveViewer('assets/archives/tisk_1946_sokol_zpravy_p4.jpg', 'Sokolské zprávy (4. 5. 1946, s. 4)', 'Založení 104. jednoty Sokola v Českých Petrovicích dne 31. 3. 1946 [ed].')"
            },
            {
              label: "🏡 Usedlost čp. 145 (Voksa)",
              labelEn: "🏡 Farm čp. 145 (Voksa)",
              labelDe: "🏡 Hof Nr. 145 (Voksa)",
              onclick: "window.location.href='mapa.html#house=cp145'"
            }
          ]
        },
        {
          id: "panel-17",
          number: 17,
          year: "1950–2026",
          yearEn: "1950–2026",
          yearDe: "1950–2026",
          location: "Katastr 622702 (629,83 ha) • 105 stojících & 55 zaniklých čp. ≤ 160",
          locationEn: "Cadastre 622702 (629.83 ha) • 105 standing & 55 vanished čp. ≤ 160",
          locationDe: "Kataster 622702 (629,83 ha) • 105 bestehende & 55 abgegangene Nr. ≤ 160",
          title: "105 stojících a 55 zaniklých stavení v horské krajině",
          titleEn: "105 Standing & 55 Vanished Houses in the Mountain Landscape",
          titleDe: "105 bestehende & 55 verschwundene Häuser in der Berglandschaft",
          image: "assets/comic/panel_17.jpg",
          narrator: "Z historické řady čp. 1–160 dnes v RÚIAN 2026 stojí 105 domů, zatímco 55 stavení (34,4 %, zejména kolem kostela a na východních svazích) zaniklo [inv]. Na katastru 622702 (629,83 ha) dnes převažují louky a pastviny (37,7 %) a lesy (27,9 %); zmizelá stavení odhaluje ortofoto CENIA 1953 [inv].",
          narratorEn: "Of the historic čp. 1–160 series, 105 houses still stand in RÚIAN 2026 while 55 (34.4%, especially near the church and on eastern slopes) have vanished [inv]. Meadows/pastures (37.7%) and forests (27.9%) now dominate the 629.83 ha cadastre, and vanished homes remain visible on 1953 aerial imagery [inv].",
          narratorDe: "Von den historischen Hausnummern 1–160 stehen 2026 noch 105 Gebäude, während 55 (34,4 %, meist um die Kirche und an den Osthängen) verschwunden sind [inv]. Auf 629,83 ha dominieren heute Wiesen (37,7 %) und Wälder (27,9 %); alte Grundrisse zeigt das Luftbild 1953 [inv].",
          bubbles: [
            {
              speaker: "Historická mapa & ortofoto 1953",
              speakerEn: "Historical Map & 1953 Aerial View",
              speakerDe: "Historische Karte & Luftbild 1953",
              text: "Tady na východních stráních a kolem kostela stávalo pětapadesát chalup! Dnes po nich v trávě a u starých jabloní zůstaly jen kamenné meze.",
              textEn: "Fifty-five cottages once stood along these eastern slopes and around the church! Today only mossy stone foundations and lone apple trees mark them.",
              textDe: "Fünfundfünfzig Häuschen standen einst an diesen Osthängen und rund um die Kirche! Heute zeugen nur bemooste Grundmauern und alte Apfelbäume von ihnen."
            },
            {
              speaker: "Hlas digitální mapy (170 objektů)",
              speakerEn: "Voice of the Digital Map (170 Objects)",
              speakerDe: "Stimme der digitalen Karte (170 Objekte)",
              text: "Díky vrstvě CENIA 1953 (kalibrované na 3,7 cm) a datům RÚIAN jsme vrátili všech 170 objektů čp. 1–163 i evidenčních čísel zpět na mapu!",
              textEn: "Thanks to the 1953 CENIA aerial layer (calibrated to 3.7 cm) and RÚIAN data, all 170 historical and modern buildings are mapped again!",
              textDe: "Dank der Luftbildschicht 1953 (auf 3,7 cm kalibriert) und RÚIAN-Daten sind alle 170 historischen und modernen Objekte wieder auf der Karte!"
            }
          ],
          sourceNote: "ČÚZK RÚIAN 2026 (629,83 ha, 1 777 parcel, 105 + 55 + 3 čp. + 6 č.ev. + kostel) [inv]; CENIA Ortofoto 1953 [inv].",
          sourceNoteEn: "ČÚZK RÚIAN 2026 (629.83 ha, 1,777 parcels, 105+55+3+6+church) [inv]; CENIA 1953 Orthophoto [inv].",
          sourceNoteDe: "ČÚZK RÚIAN 2026 (629,83 ha, 1.777 Parzellen, 170 Objekte) [inv]; CENIA Orthofoto 1953 [inv].",
          actions: [
            {
              label: "🗺️ Interaktivní mapa 170 domů",
              labelEn: "🗺️ Interactive Map (170)",
              labelDe: "🗺️ Interaktive Karte (170)",
              onclick: "window.location.href='mapa.html'"
            },
            {
              label: "🌾 Půda RÚIAN 2026",
              labelEn: "🌾 RÚIAN Land Use 2026",
              labelDe: "🌾 Bodennutzung 2026",
              onclick: "window.location.href='demografie.html#hospodarstvi'"
            }
          ]
        },
        {
          id: "panel-18",
          number: 18,
          year: "2026",
          yearEn: "2026",
          yearDe: "2026",
          location: "ZÚJ 580066 • k. ú. 622702 • znak REKOS 5727 • 157 stálých obyvatel",
          locationEn: "ZÚJ 580066 • Cadastre 622702 • Coat of Arms REKOS 5727 • 157 residents",
          locationDe: "ZÚJ 580066 • Kataster 622702 • Wappen REKOS 5727 • 157 Einwohner",
          title: "Klíče sv. Petra, meč sv. Pavla a pojistka proti 7 Petrovicím",
          titleEn: "Keys of St. Peter, Sword of St. Paul & the 7-Petrovice Safeguard",
          titleDe: "Schlüssel St. Peters, Schwert St. Pauls & Schutz vor 7 Namensvettern",
          image: "assets/comic/panel_18.jpg",
          narrator: "Od 1. 3. 1990 jsou České Petrovice opět samostatnou obcí (k 1. 1. 2026: 157 obyvatel) [ed] s modro-červeným znakem klíčů sv. Petra a meče sv. Pavla pod korunou (2005) [inv]. Náš portál propojuje 832 identit [doc] a přísně chrání České Petrovice (okr. Ústí n. O.) před záměnou s Petrovičkami a 5 dalšími homonymy [inv].",
          narratorEn: "Independent again since March 1, 1990 (157 residents as of Jan 1, 2026) [ed], the village carries the blue-and-red coat of arms with St. Peter's keys and St. Paul's sword beneath a crown (2005) [inv]. This portal links 832 historical identities [doc] while strictly distinguishing České Petrovice from Petrovičky and 5 other homonymous villages [inv].",
          narratorDe: "Seit dem 1. 3. 1990 wieder selbstständig (157 Einwohner zum 1. 1. 2026) [ed], führt die Gemeinde im blau-roten Wappen die Schlüssel St. Peters und das Schwert St. Pauls (2005) [inv]. Dieses Portal verknüpft 832 Identitäten [doc] und schützt vor Verwechslungen mit Deutsch Petersdorf und 5 weiteren Namensvettern [inv].",
          bubbles: [
            {
              speaker: "Dnešní návštěvníci nad údolím (2026)",
              speakerEn: "Modern Hikers Above the Valley (2026)",
              speakerDe: "Heutige Wanderer über dem Tal (2026)",
              text: "Podívej na náš výletní plán: kostel sv. Petra a Pavla i oba klíče s mečem ve znaku obce nás provázejí více než čtyřmi sty lety dějin!",
              textEn: "Look at our trail map: the Church of Sts. Peter and Paul and the keys and sword on the village crest guide us across more than four centuries of history!",
              textDe: "Schau auf unsere Wanderkarte: Die Kirche St. Peter und Paul sowie Schlüssel und Schwert im Gemeindewappen begleiten über vier Jahrhunderte Geschichte!"
            },
            {
              speaker: "Hlas badatelského portálu",
              speakerEn: "Voice of the Research Portal",
              speakerDe: "Stimme des Forschungsportals",
              text: "A pamatujte v archivech: ZÚJ 580066, Böhmisch Petersdorf — nezaměnit se sousedními Petrovičkami ani dalšími pěti Petrovicemi!",
              textEn: "And remember in the archives: ZÚJ 580066, Böhmisch Petersdorf—never confuse it with neighboring Petrovičky (Deutsch Petersdorf) or five other Petrovices!",
              textDe: "Und merken wir uns im Archiv: ZÚJ 580066, Böhmisch Petersdorf – niemals mit Deutsch Petersdorf oder fünf weiteren Namensvettern verwechseln!"
            }
          ],
          sourceNote: "ČSÚ k 1. 1. 2026 (157 obyv.) [ed]; REKOS PČR č. 5727 (25. 3. 2005) [inv]; Badatelský průvodce & tabulka 7 homonym [inv].",
          sourceNoteEn: "ČSÚ Jan 1, 2026 (157 residents) [ed]; REKOS ID 5727 (Mar 25, 2005) [inv]; Research Guide & 7-homonym table [inv].",
          sourceNoteDe: "ČSÚ 1. 1. 2026 (157 Einw.) [ed]; REKOS Nr. 5727 (25. 3. 2005) [inv]; Forschungsführer & Homonym-Tabelle [inv].",
          actions: [
            {
              label: "🛡️ Znak obce (REKOS 5727)",
              labelEn: "🛡️ Village Crest (REKOS 5727)",
              labelDe: "🛡️ Gemeindewappen (REKOS 5727)",
              onclick: "openArchiveViewer('assets/icons/ceske_petrovice_erb.svg', 'Znak Českých Petrovic (REKOS č. 5727)', 'V modro-červeně polceném štítě stříbrný meč se zlatým jílcem a dva klíče pod zlatou korunou (25. 3. 2005) [inv].')"
            },
            {
              label: "⚠️ Tabulka 7 homonym",
              labelEn: "⚠️ 7-Homonym Safeguard",
              labelDe: "⚠️ 7-Homonym-Schutz",
              onclick: "window.location.href='reference.html#pruvodce'"
            },
            {
              label: "🕸️ Laboratoř clusterů",
              labelEn: "🕸️ Cluster Lab",
              labelDe: "🕸️ Cluster-Labor",
              onclick: "window.location.href='cluster.html'"
            }
          ]
        }
      ]
    }
  ]
};

// ============================================================================
// STRUKTUROVANÝ ATLAS OBŽIVY A HOSPODÁŘSTVÍ PRO ROKY SČÍTÁNÍ (1869, 1910, 1921)
// Používá se v demografie.html (záložka Komiks & obživa) v režimu CZ / EN / DE.
// ============================================================================
const censusLivelihoodAtlas = {
  1869: {
    year: 1869,
    panelId: "panel-07",
    image: "assets/comic/panel_07.jpg",
    badge: "Sčítání 1869 • 17domovní vzorek & 869 obyv. v obci",
    badgeEn: "1869 Census • 17-House Sample & 869 Residents",
    badgeDe: "Zählung 1869 • 17-Häuser-Stichprobe & 869 Einwohner",
    headline: "Domáčtí tkalci (Lohnweber), statky se studenty v Praze, učitel Faltus a fara čp. 25",
    headlineEn: "Handloom Weavers (Lohnweber), Farms with Prague Students, Schoolmaster Faltus & Rectory čp. 25",
    headlineDe: "Lohnweber, Höfe mit Prager Studenten, Lehrer Faltus & Pfarre Nr. 25",
    totalRecords: 62,
    housesCount: 17,
    estVillagePop: "869 obyv. v celé obci (ČSÚ) • 17 klíčových stavení ve vzorku [doc][ed]",
    estVillagePopEn: "869 residents in village (ČSÚ) • 17 key houses transcribed [doc][ed]",
    estVillagePopDe: "869 Einwohner im Ort (ČSÚ) • 17 Schlüsselhäuser transkribiert [doc][ed]",
    summary: "První moderní sčítání k 31. 12. 1869 odhaluje ostrou horskou specializaci: chalupy v čp. 7, 26 či 93 žily bez dobytka z námezdního tkalcovství (Lohnweber), zatímco bohaté statky (čp. 1 Umlauf, čp. 44 Morawetz) posílaly syny na gymnázia a koleje do Prahy a ve škole čp. 27 pobývala česká dívka na výuce němčiny.",
    summaryEn: "The first modern census on Dec 31, 1869 shows sharp mountain specialization: cottages like čp. 7, 26, and 93 kept no livestock and relied on wage weaving (Lohnweber), while large farms (čp. 1 Umlauf, čp. 44 Morawetz) sent sons to Prague schools and čp. 27 hosted a Czech girl for German study.",
    summaryDe: "Die Zählung vom 31. 12. 1869 zeigt klare Spezialisierung: Häuser wie Nr. 7, 26 oder 93 lebten ohne Vieh von Lohnweberei, große Höfe (Nr. 1 Umlauf, Nr. 44 Morawetz) schickten Söhne nach Prag und Schule Nr. 27 nahm ein tschechisches Mädchen zum Deutschlernen auf.",
    sectors: [
      {
        label: "Námezdní domáčtí tkalci (Lohnweber) a drobní živnostníci",
        labelEn: "Wage Handloom Weavers (Lohnweber) & Petty Trades",
        labelDe: "Haus-Lohnweber & Kleingewerbe",
        count: 19,
        pct: 30.6,
        icon: "🧵",
        color: "bg-rose-600",
        examples: "Chalupy čp. 7 (Krause), čp. 26 (Koth), čp. 67 (Hensel – tkadlec a kupec), čp. 93",
        examplesEn: "Cottages čp. 7 (Krause), čp. 26 (Koth), čp. 67 (Hensel – weaver & grocer), čp. 93",
        examplesDe: "Häuser Nr. 7 (Krause), Nr. 26 (Koth), Nr. 67 (Hensel – Weber & Krämer), Nr. 93"
      },
      {
        label: "Sedláci, chovatelé dobytka a hospodářská čeleď",
        labelEn: "Farmers, Cattle Holders & Farm Servants",
        labelDe: "Bauern, Viehhalter & Gesinde",
        count: 20,
        pct: 32.3,
        icon: "🌾",
        color: "bg-emerald-600",
        examples: "Statek čp. 1 (Umlauf), čp. 44 (Morawetz: 2 koně, 10 skotu), čp. 156 (Effenberger: 8 včelstev)",
        examplesEn: "Farm čp. 1 (Umlauf), čp. 44 (Morawetz: 2 horses, 10 cattle), čp. 156 (Effenberger: 8 beehives)",
        examplesDe: "Hof Nr. 1 (Umlauf), Nr. 44 (Morawetz: 2 Pferde, 10 Rinder), Nr. 156 (Effenberger: 8 Bienenstöcke)"
      },
      {
        label: "Fara, škola a studenti v Praze",
        labelEn: "Rectory, School & Students in Prague",
        labelDe: "Pfarre, Schule & Prager Studenten",
        count: 7,
        pct: 11.3,
        icon: "🎓",
        color: "bg-indigo-600",
        examples: "Farář W. Sabata (čp. 25), učitel A. Faltus & M. Chaloupková (čp. 27), studenti v Praze (čp. 1, čp. 44)",
        examplesEn: "Pastor W. Sabata (čp. 25), teacher A. Faltus & M. Chaloupková (čp. 27), Prague students (čp. 1, 44)",
        examplesDe: "Pfarrer W. Sabata (Nr. 25), Lehrer A. Faltus & M. Chaloupková (Nr. 27), Prager Studenten (Nr. 1, 44)"
      },
      {
        label: "Rodinní příslušníci a děti v domácnostech vzorku",
        labelEn: "Family Members & Children in Sample Households",
        labelDe: "Familienangehörige & Kinder der Stichprobe",
        count: 16,
        pct: 25.8,
        icon: "🏡",
        color: "bg-stone-500",
        examples: "Ženy v domácnosti, výměnkáři a školní mládež v 17 zkoumaných domech",
        examplesEn: "Homemakers, retired elders, and schoolchildren across the 17 sampled houses",
        examplesDe: "Hausfrauen, Ausgedinger und Schulkinder in den 17 erfassten Häusern"
      }
    ]
  },
  1910: {
    year: 1910,
    panelId: "panel-10",
    image: "assets/comic/panel_10.jpg",
    badge: "Sčítání 1910 • 100 % přepis PO & PZ (531 přít. + 92 nepřít.)",
    badgeEn: "1910 Census • 100% Transcribed (531 Present + 92 Absent)",
    badgeDe: "Zählung 1910 • 100 % transkribiert (531 + 92 Abwesende)",
    headline: "Majetková pyramida 137 domů (25 koní vs. 127 koz) a odchod 66,3 % nepřítomných za hranice",
    headlineEn: "Social Pyramid of 137 Houses (25 Horses vs. 127 Goats) & 66.3% Cross-Border Emigration",
    headlineDe: "Sozialpyramide von 137 Häusern (25 Pferde vs. 127 Ziegen) & 66,3 % Abwanderung ins Ausland",
    totalRecords: 531,
    housesCount: 137,
    estVillagePop: "531 přítomných (487 DE / 41 CS / 3 ciz.) + 92 nepřítomných • 137 obydl. domů [doc]",
    estVillagePopEn: "531 present (487 DE / 41 CS / 3 foreign) + 92 absent • 137 inhabited houses [doc]",
    estVillagePopDe: "531 Anwesende (487 DE / 41 CS / 3 Ausl.) + 92 Abwesende • 137 bewohnte Häuser [doc]",
    summary: "Úplné sčítání z 31. 12. 1910 (PO inv. č. 529 & PZ inv. č. 607) odhaluje hluboký hospodářský zlom po tkalcovské krizi: 40,1 % domů drželo pouze kozy (127 ks), zatímco 23 koňských statků soustředilo všechny koně (25 ks) a hlavní stáda skotu (272 ks). Ze 92 nepřítomných odešlo 61 (66,3 %) až mimo Předlitavsko.",
    summaryEn: "The complete Dec 31, 1910 census (PO inv. 529 & PZ inv. 607) reveals deep restructuring after the weaving crisis: 40.1% of houses kept only goats (127 head), while 23 horse farms held all 25 horses and top cattle herds (272 total). Of 92 absentees, 61 (66.3%) lived outside Cisleithania.",
    summaryDe: "Die vollständige Zählung vom 31. 12. 1910 zeigt den Umbruch nach der Weberkrise: 40,1 % der Häuser hielten nur Ziegen (127 Stück), während 23 Höfe alle 25 Pferde und Großviehherden (272 Rinder) besaßen. Von 92 Abwesenden lebten 61 (66,3 %) im Ausland.",
    sectors: [
      {
        label: "1. Sedláci s koňským potahem (23 domů • 25 koní)",
        labelEn: "1. Horse-Team Farmers (23 houses • 25 horses)",
        labelDe: "1. Bauern mit Pferdegespann (23 Häuser • 25 Pferde)",
        count: 23,
        pct: 16.8,
        icon: "🐎",
        color: "bg-amber-700",
        examples: "Pár koní na čp. 113 (Vogel) a čp. 116 (Aliger); nejvíce skotu čp. 88 (15 ks), čp. 69 & 76 (po 12 ks)",
        examplesEn: "Horse pairs at čp. 113 (Vogel) & čp. 116 (Aliger); top cattle at čp. 88 (15), čp. 69 & 76 (12 each)",
        examplesDe: "Pferdepaare Nr. 113 (Vogel) & Nr. 116 (Aliger); meiste Rinder Nr. 88 (15), Nr. 69 & 76 (je 12)"
      },
      {
        label: "2. Malorolníci se skotem bez koní (32 domů)",
        labelEn: "2. Cattle Smallholders without Horses (32 houses)",
        labelDe: "2. Kleinbauern mit Rindern ohne Pferd (32 Häuser)",
        count: 32,
        pct: 23.4,
        icon: "🐄",
        color: "bg-emerald-600",
        examples: "Celkem 55 chovatelů skotu (40,1 % vsi, 272 ks); čp. 44 mělo 14 ks skotu bez koně",
        examplesEn: "55 cattle-holding houses total (40.1%, 272 head); čp. 44 kept 14 cattle without a horse",
        examplesDe: "Insgesamt 55 Rinderhalter (40,1 %, 272 Stück); Nr. 44 hielt 14 Rinder ohne Pferd"
      },
      {
        label: "3. Domkáři & tkalci jen s kozami (55 domů • 127 koz)",
        labelEn: "3. Cottagers & Weavers with Goats Only (55 houses • 127 goats)",
        labelDe: "3. Häusler & Weber nur mit Ziegen (55 Häuser • 127 Ziegen)",
        count: 55,
        pct: 40.1,
        icon: "🐐",
        color: "bg-rose-600",
        examples: "‚Kráva chudých‘ (127 koz v 68 domech celkem) – přesně stejně domů jako všichni chovatelé skotu",
        examplesEn: "'Poor man's cow' (127 goats across 68 houses total)—matching the number of cattle-holding homes",
        examplesDe: "‚Kuh der kleinen Leute‘ (127 Ziegen in 68 Häusern gesamt) – genauso viele Häuser wie Rinderhalter"
      },
      {
        label: "4.–5. Jen drůbež/prasata/včely (15) a domy bez zvířectva (12)",
        labelEn: "4.–5. Poultry/Pigs/Bees Only (15) & No Livestock (12)",
        labelDe: "4.–5. Nur Kleinvieh/Bienen (15) & ohne Vieh (12)",
        count: 27,
        pct: 19.7,
        icon: "🏡",
        color: "bg-stone-500",
        examples: "Fara čp. 25, škola čp. 27, kasárna čp. 36 a jediný včelař obce na čp. 77 (3 úly)",
        examplesEn: "Rectory čp. 25, school čp. 27, guard barracks čp. 36, and the village's sole beekeeper at čp. 77 (3 hives)",
        examplesDe: "Pfarre Nr. 25, Schule Nr. 27, Kaserne Nr. 36 und einziger Imker auf Nr. 77 (3 Stöcke)"
      }
    ]
  },
  1921: {
    year: 1921,
    panelId: "panel-12",
    image: "assets/comic/panel_12.jpg",
    badge: "Sčítání 15. 2. 1921 • 100 % přepis všech 143 archů (467 osob)",
    badgeEn: "Feb 15, 1921 Census • 100% of 143 Sheets (467 Residents)",
    badgeDe: "Zählung 15. 2. 1921 • 100 % aller 143 Bogen (467 Personen)",
    headline: "Odchod od tkalcovství (1914→1921), nová česká správa v čp. 160 & poválečné jizvy",
    headlineEn: "Leaving the Loom (1914→1921), Czech Border Posts at čp. 160 & Post-War Scars",
    headlineDe: "Abkehr vom Webstuhl (1914→1921), Finanzwache Nr. 160 & Kriegsnarben",
    totalRecords: 467,
    housesCount: 130,
    estVillagePop: "467 přítomných (392 DE / 70 CS / 5 ciz.) ve 130 obydlených ze 143 domů [doc]",
    estVillagePopEn: "467 present (392 DE / 70 CS / 5 foreign) in 130 inhabited of 143 houses [doc]",
    estVillagePopDe: "467 Anwesende (392 DE / 70 CS / 5 Ausl.) in 130 bewohnten von 143 Häusern [doc]",
    summary: "První československé sčítání z 15. 2. 1921 (143 archů, 467 osob) ukazuje zrychlený ústup od tkalcovství (40 % tkalců z r. 1914 přešlo do zemědělství, lesnictví či k finanční stráži), vzestup české menšiny z 11 na 26 domů (medián věku 26 vs. 37 let u Němců) a 36 domácností vedených ženami.",
    summaryEn: "The Feb 15, 1921 census (143 sheets, 467 residents) shows rapid retreat from weaving (40% of 1914 weavers shifted to farming, forestry, or border service), growth of the Czech minority from 11 to 26 houses (median age 26 vs. 37 for Germans), and 36 female-headed households.",
    summaryDe: "Die Volkszählung vom 15. 2. 1921 (143 Bogen, 467 Personen) zeigt den Rückgang der Weberei (40 % der Weber von 1914 wechselten in Landwirtschaft, Forst oder Finanzwache), den Anstieg tschechischer Haushalte von 11 auf 26 (Medianalter 26 vs. 37 Jahre) sowie 36 Haushalte unter Frauenleitung.",
    sectors: [
      {
        label: "Zemědělství, lesnictví a nádeničina na gruntech",
        labelEn: "Farming, Forestry & Agricultural Labor",
        labelDe: "Landwirtschaft, Forstwesen & Tagelohn",
        count: 148,
        pct: 31.7,
        icon: "🌾",
        color: "bg-emerald-600",
        examples: "Marie Umlaufová (čp. 1), Josef Koth (čp. 7), Josef Voksa (čp. 145) i ex-tkadlec lesní dělník J. Schroller (čp. 146)",
        examplesEn: "Marie Umlaufová (čp. 1), Josef Koth (čp. 7), Josef Voksa (čp. 145) & ex-weaver forest worker J. Schroller (čp. 146)",
        examplesDe: "Marie Umlaufová (Nr. 1), Josef Koth (Nr. 7), Josef Voksa (Nr. 145) & Ex-Weber Forstarbeiter J. Schroller (Nr. 146)"
      },
      {
        label: "Tkalcovství (domácké & tovární) a textilní řemesla",
        labelEn: "Weaving (Home & Factory) & Textile Crafts",
        labelDe: "Weberei (Haus- & Fabrikarbeit) & Textilgewerbe",
        count: 42,
        pct: 9.0,
        icon: "🧵",
        color: "bg-rose-600",
        examples: "Ze 20 předválečných tkalců (1914) u oboru zůstalo 12, ostatní přešli k půdě, lesu či stráži",
        examplesEn: "Of 20 pre-war weavers (1914), 12 stayed at the loom while 8 moved to farming, forestry, or border service",
        examplesDe: "Von 20 Vorkriegswebern (1914) blieben 12 beim Webstuhl, 8 wechselten in Land-, Forstwirtschaft oder Wachdienst"
      },
      {
        label: "Státní služba (finanční stráž, škola, fara), mlynářství & řemesla",
        labelEn: "State Service (Border Guard, School, Church), Mill & Crafts",
        labelDe: "Staatsdienst (Finanzwache, Schule, Pfarre), Mühle & Handwerk",
        count: 58,
        pct: 12.4,
        icon: "🏫",
        color: "bg-indigo-600",
        examples: "Čp. 160 (F. Šlesinger, R. Štehover, J. Gruber), fara čp. 25 (P. Chládek), mlýn čp. 152 (Adolf Scholz), hostinec čp. 156 (F. Pacha), porodní asistentka F. Adlerová (čp. 83)",
        examplesEn: "čp. 160 (F. Šlesinger, R. Štehover, J. Gruber), rectory čp. 25 (P. Chládek), mill čp. 152 (Adolf Scholz), inn čp. 156 (F. Pacha), midwife F. Adlerová (čp. 83)",
        examplesDe: "Nr. 160 (Šlesinger, Štehover, Gruber), Pfarre Nr. 25 (Chládek), Mühle Nr. 152 (Scholz), Gasthaus Nr. 156 (Pacha), Hebamme F. Adlerová (Nr. 83)"
      },
      {
        label: "Členové domácnosti, výměnkáři, vdovy (41) & děti",
        labelEn: "Household Members, Retirees, Widows (41) & Children",
        labelDe: "Haushaltsmitglieder, Ausgedinger, Witwen (41) & Kinder",
        count: 219,
        pct: 46.9,
        icon: "🏡",
        color: "bg-stone-500",
        examples: "Nejstarší obyvatelé (87 let, čp. 34 a 103), 41 vdov oproti 14 vdovcům, novorozená Marie Elsnerová (*11. 2. 1921, čp. 61)",
        examplesEn: "Oldest residents (age 87, čp. 34 & 103), 41 widows vs. 14 widowers, newborn Marie Elsnerová (*Feb 11, 1921, čp. 61)",
        examplesDe: "Älteste Einwohner (87 Jahre, Nr. 34 & 103), 41 Witwen vs. 14 Witwer, Säugling Marie Elsnerová (*11. 2. 1921, Nr. 61)"
      }
    ]
  }
};
