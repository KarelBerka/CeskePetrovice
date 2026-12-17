// ==========================================================================
// TROJJAZYČNÁ LOKALIZACE PORTÁLU ČESKÉ PETROVICE (CZ / EN / DE)
// ==========================================================================

const SITE_STORAGE_LANG_KEY = "ceske_petrovice_lang";
window.currentLang = localStorage.getItem(SITE_STORAGE_LANG_KEY) || "cs";

const SITE_I18N = {
  cs: {
    siteTitle: "České Petrovice",
    siteSub: "Böhmisch Petersdorf • Historie, Sčítání 1869–1921 & Mapa",
    navHome: "Úvod",
    navStory: "Příběh",
    navMap: "Mapa & Stavení",
    navPeople: "Obyvatelé",
    navDemography: "Demografie",
    navReferences: "Reference",
    navCluster: "Clustery",
    searchPlaceholder: "Hledat čp., příjmení nebo místo narození...",
    btnClose: "Zavřít",
    heroComicBtn: "🎨 Komiksová kronika (18)",
    storyEpistemicPill: "📖 Kronika a dějiny obce na pramenném základě [doc] / [ed] / [lit]",
    storyPageTitle: "Příběh Českých Petrovic (1511–2026)",
    storyPageSub: "Deset historických kapitol sledujících proměnu pohraničního údolí od sporů na česko-moravsko-kladském trojmezí po současnost.",
    storyTabChapters: "Kapitoly příběhu (10)",
    storyTabFacts: "Zajímavosti (18)",
    storyTabComic: "Komiksová kronika (18)",
    storyTabProbes: "Sondy (3)",
    storyTabAll: "Vše",
    storyFactsHeading: "💡 Archivní zajímavosti & detektivní objevy z pramenů",
    storyProbesHeading: "🔬 Tematické hloubkové sondy & zdrojové studie",
    demoTabComic: "🎨 Obživa v komiksu (1869–1921)"
  },
  en: {
    siteTitle: "České Petrovice",
    siteSub: "Böhmisch Petersdorf • History, 1869–1921 Censuses & Map",
    navHome: "Home",
    navStory: "Story",
    navMap: "Map & Houses",
    navPeople: "Inhabitants",
    navDemography: "Demography",
    navReferences: "References",
    navCluster: "Cluster Lab",
    searchPlaceholder: "Search house No., surname or birthplace...",
    btnClose: "Close",
    heroComicBtn: "🎨 Comic Chronicle (18)",
    storyEpistemicPill: "📖 Village Chronicle Grounded in Primary Sources [doc] / [ed] / [lit]",
    storyPageTitle: "Story of České Petrovice (1511–2026)",
    storyPageSub: "Ten historical chapters tracing the border mountain valley from Bohemia–Moravia–Glatz frontier disputes to the present day.",
    storyTabChapters: "Story Chapters (10)",
    storyTabFacts: "Archival Facts (18)",
    storyTabComic: "Comic Chronicle (18)",
    storyTabProbes: "Deep Dives (3)",
    storyTabAll: "All",
    storyFactsHeading: "💡 Archival Highlights & Source Discoveries",
    storyProbesHeading: "🔬 Thematic Deep Dives & Source Studies",
    demoTabComic: "🎨 Livelihoods in Comic (1869–1921)"
  },
  de: {
    siteTitle: "Böhmisch Petersdorf",
    siteSub: "České Petrovice • Geschichte, Zählungen 1869–1921 & Karte",
    navHome: "Start",
    navStory: "Geschichte",
    navMap: "Karte & Häuser",
    navPeople: "Einwohner",
    navDemography: "Demografie",
    navReferences: "Quellen",
    navCluster: "Cluster-Labor",
    searchPlaceholder: "Hausnummer, Nachname oder Geburtsort suchen...",
    btnClose: "Schließen",
    heroComicBtn: "🎨 Comic-Chronik (18)",
    storyEpistemicPill: "📖 Ortschronik auf Basis von Primärquellen [doc] / [ed] / [lit]",
    storyPageTitle: "Geschichte von Böhmisch Petersdorf (1511–2026)",
    storyPageSub: "Zehn historische Kapitel über den Wandel des Gebirgstals am Dreiländereck Böhmen–Mähren–Glatz bis in die Gegenwart.",
    storyTabChapters: "Chronik-Kapitel (10)",
    storyTabFacts: "Archiv-Funde (18)",
    storyTabComic: "Comic-Chronik (18)",
    storyTabProbes: "Studien (3)",
    storyTabAll: "Alle",
    storyFactsHeading: "💡 Archiv-Besonderheiten & Entdeckungen",
    storyProbesHeading: "🔬 Thematische Tiefensonden & Quellstudien",
    demoTabComic: "🎨 Erwerb im Comic (1869–1921)"
  }
};

function setSiteLanguage(lang) {
  if (!SITE_I18N[lang]) lang = "cs";
  window.currentLang = lang;
  try {
    localStorage.setItem(SITE_STORAGE_LANG_KEY, lang);
  } catch (e) {}
  applyLanguageToPage();
}

function applyLanguageToPage() {
  const lang = window.currentLang || "cs";
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-lang-btn]").forEach(btn => {
    const isAct = btn.dataset.langBtn === lang;
    btn.classList.toggle("bg-amber-400", isAct);
    btn.classList.toggle("text-amber-950", isAct);
    btn.classList.toggle("font-extrabold", isAct);
    btn.classList.toggle("bg-amber-900/60", !isAct);
    btn.classList.toggle("text-amber-100", !isAct);
  });

  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.dataset.i18n;
    const dict = SITE_I18N[lang] || SITE_I18N.cs;
    if (dict[key]) el.textContent = dict[key];
  });

  if (typeof renderNewsSection === "function" && document.getElementById("news-cards-grid")) {
    renderNewsSection();
  }
  if (typeof renderReferencesSection === "function" && document.getElementById("references-grid")) {
    renderReferencesSection();
  }
  if (typeof renderDemographySection === "function" && document.getElementById("demography-kpi-grid")) {
    renderDemographySection();
  }
  if (typeof renderComicSection === "function" && document.getElementById("story-comic-container")) {
    renderComicSection();
  }
  if (typeof renderDemographyLivelihoodComic === "function" && document.getElementById("demography-livelihood-comic-card")) {
    renderDemographyLivelihoodComic();
  }
  if (typeof renderRegistryPaginationBar === "function" && typeof lastRegistryRecords !== "undefined" && document.getElementById("registry-pagination-bar")) {
    renderRegistryPaginationBar((lastRegistryRecords || []).length);
  }
}

function protectLocalizedDomSubtree() {
  // No-op kompatibilní hook pro podstromy s vlastním překladem
}
