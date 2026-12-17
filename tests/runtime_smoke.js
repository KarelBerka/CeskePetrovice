/**
 * tests/runtime_smoke.js
 * Independent black-box Node `vm` runtime smoke suite (SPEC.md §5.2 item 4 & §3.5).
 *
 * Evaluates generated data/*.js modules together with app.js and cluster_app.js
 * against minimal DOM stubs without modifying any repository data files.
 */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');

const results = [];
function record(name, ok, detail = '') {
  results.push({ name, ok, detail });
  const tag = ok ? 'PASS' : 'FAIL';
  console.log(`[${tag}] ${name}${detail ? ` — ${detail}` : ''}`);
}

function makeClassList() {
  const set = new Set();
  return {
    add: (...cls) => cls.forEach(c => set.add(c)),
    remove: (...cls) => cls.forEach(c => set.delete(c)),
    toggle: (c, force) => {
      if (force === undefined) {
        if (set.has(c)) { set.delete(c); return false; }
        set.add(c); return true;
      }
      if (force) set.add(c); else set.delete(c);
      return Boolean(force);
    },
    contains: (c) => set.has(c),
    toString: () => [...set].join(' ')
  };
}

function makeCanvasContext() {
  const noop = () => {};
  return {
    clearRect: noop, fillRect: noop, strokeRect: noop, beginPath: noop,
    closePath: noop, moveTo: noop, lineTo: noop, arc: noop, fill: noop,
    stroke: noop, fillText: noop, strokeText: noop, save: noop, restore: noop,
    translate: noop, scale: noop, rotate: noop, setLineDash: noop,
    measureText: (t) => ({ width: String(t || '').length * 6 }),
    fillStyle: '', strokeStyle: '', lineWidth: 1, font: '', textAlign: 'left', globalAlpha: 1
  };
}

function makeElement(id = '', tagName = 'DIV') {
  const children = [];
  const el = {
    id,
    tagName: tagName.toUpperCase(),
    innerHTML: '',
    textContent: '',
    value: '',
    href: '',
    src: '',
    alt: '',
    download: '',
    width: 900,
    height: 520,
    style: {},
    dataset: {},
    children,
    options: [],
    classList: makeClassList(),
    appendChild(child) {
      children.push(child);
      if (el.tagName === 'SELECT' && child && child.tagName === 'OPTION') {
        el.options.push(child);
      }
      return child;
    },
    querySelector(sel) {
      const m = /^option\[value="([^"]*)"\]$/.exec(sel);
      if (m) return el.options.find(o => o.value === m[1]) || null;
      return null;
    },
    querySelectorAll() { return []; },
    addEventListener: () => {},
    click: () => {},
    getContext: (kind) => (kind === '2d' ? makeCanvasContext() : null),
    getBoundingClientRect: () => ({ left: 0, top: 0, width: 900, height: 520 })
  };
  return el;
}

function createBrowserEnv(pageName = 'inhabitants') {
  const elements = new Map();
  const docListeners = {};
  const winListeners = {};
  const storage = new Map();

  const body = makeElement('__body__', 'BODY');
  body.dataset = { page: pageName };
  const documentElement = makeElement('__html__', 'HTML');

  const getEl = (id) => {
    if (!elements.has(id)) elements.set(id, makeElement(id));
    return elements.get(id);
  };

  const document = {
    body,
    documentElement,
    getElementById: (id) => getEl(id),
    createElement: (tag) => makeElement('', tag),
    querySelectorAll: () => [],
    querySelector: () => null,
    addEventListener: (ev, fn) => {
      docListeners[ev] = docListeners[ev] || [];
      docListeners[ev].push(fn);
    }
  };

  const leafletLayer = () => {
    const obj = {
      addTo: () => obj,
      clearLayers: () => obj,
      bindTooltip: () => obj,
      on: () => obj,
      removeLayer: () => obj,
      setOpacity: () => obj
    };
    return obj;
  };
  const L = {
    map: () => ({
      setView: () => {},
      getZoom: () => 15,
      getCenter: () => ({ lat: 50.121, lng: 16.5975 }),
      on: () => {},
      removeLayer: () => {},
      addLayer: () => {}
    }),
    tileLayer: Object.assign(() => leafletLayer(), { wms: () => leafletLayer() }),
    control: { layers: () => leafletLayer() },
    layerGroup: () => leafletLayer(),
    polygon: () => leafletLayer(),
    circleMarker: () => leafletLayer(),
    divIcon: (opts) => opts,
    marker: () => leafletLayer()
  };

  const windowObj = {
    location: { search: '', hash: '', href: `http://127.0.0.1:8086/${pageName}.html` },
    currentLang: 'cs',
    scrollTo: () => {},
    open: () => {},
    addEventListener: (ev, fn) => {
      winListeners[ev] = winListeners[ev] || [];
      winListeners[ev].push(fn);
    },
    document,
    L
  };
  windowObj.window = windowObj;

  const sandbox = {
    window: windowObj,
    document,
    L,
    console: { log: () => {}, warn: () => {}, error: () => {} },
    localStorage: {
      getItem: (k) => (storage.has(k) ? storage.get(k) : null),
      setItem: (k, v) => storage.set(k, String(v)),
      removeItem: (k) => storage.delete(k)
    },
    URLSearchParams,
    URL: { createObjectURL: () => 'blob:mock' },
    Blob: function MockBlob(parts, opts) { this.parts = parts; this.opts = opts; },
    setTimeout: (fn) => { if (typeof fn === 'function') fn(); return 0; },
    clearTimeout: () => {}
  };
  sandbox.globalThis = sandbox;
  const ctx = vm.createContext(sandbox);
  return { ctx, elements, getEl, docListeners };
}

function loadScriptIntoVm(ctx, relPath) {
  const full = path.join(ROOT, relPath);
  const code = fs.readFileSync(full, 'utf-8');
  vm.runInContext(code, ctx, { filename: relPath });
}

function runAppVmTests() {
  const env = createBrowserEnv('inhabitants');
  const requiredData = [
    'data/i18n.js',
    'data/news.js',
    'data/guide.js',
    'data/story.js',
    'data/demography.js',
    'data/references.js',
    'data/maps.js',
    'data/boundaries.js',
    'data/houses.js',
    'data/people.js',
    'data/census_registry.js',
    'data/census_links.js',
    'data/parish_registers.js'
  ];
  const optionalData = ['data/parish_registers_nove.js'];

  let loadOk = true;
  const loadedFiles = [];
  for (const rel of requiredData) {
    if (!fs.existsSync(path.join(ROOT, rel))) {
      loadOk = false;
      record(`app_vm_load:${rel}`, false, 'missing required file');
      continue;
    }
    try {
      loadScriptIntoVm(env.ctx, rel);
      loadedFiles.push(rel);
    } catch (err) {
      loadOk = false;
      record(`app_vm_load:${rel}`, false, err.message);
    }
  }
  for (const rel of optionalData) {
    if (fs.existsSync(path.join(ROOT, rel))) {
      try {
        loadScriptIntoVm(env.ctx, rel);
        loadedFiles.push(rel);
      } catch (err) {
        loadOk = false;
        record(`app_vm_load:${rel}`, false, err.message);
      }
    }
  }
  try {
    loadScriptIntoVm(env.ctx, 'app.js');
    loadedFiles.push('app.js');
  } catch (err) {
    loadOk = false;
    record('app_vm_load:app.js', false, err.message);
  }
  if (loadOk) {
    record('app_vm_load_all', true, `loaded ${loadedFiles.length} modules without syntax/runtime error`);
  }

  // Test initialization & rendering across all app.js page renderers
  const initProbes = [
    ['applyLanguageToPage', 'applyLanguageToPage();'],
    ['renderNewsSection', 'renderNewsSection();'],
    ['renderStorySection', 'renderStorySection();'],
    ['initInteractiveMap', 'initInteractiveMap();'],
    ['initInhabitantsPage', 'initInhabitantsPage();'],
    ['renderDemographySection', 'renderDemographySection();'],
    ['renderReferencesSection', 'renderReferencesSection();']
  ];
  for (const [fnName, stmt] of initProbes) {
    try {
      vm.runInContext(stmt, env.ctx);
      record(`app_init:${fnName}`, true);
    } catch (err) {
      record(`app_init:${fnName}`, false, `${err.name}: ${err.message}`);
    }
  }

  // Test filtering in inhabitants registry & parish registers
  try {
    const filterCheck = vm.runInContext(`
      (() => {
        const regAll = getFilteredRegistry();
        currentRegYear = "1921";
        const reg1921 = getFilteredRegistry();
        currentRegYear = "all";
        const parAll = getFilteredParishRegisters();
        currentParishVol = parishRegistersData.volumes?.[0]?.sign || "all";
        const parVol = getFilteredParishRegisters();
        currentParishVol = "all";
        return {
          regAll: regAll.length,
          reg1921: reg1921.length,
          parAll: parAll.length,
          parVol: parVol.length
        };
      })()
    `, env.ctx);
    const ok = filterCheck.regAll > 0 && filterCheck.reg1921 === 467 && filterCheck.parAll > 0 && filterCheck.parVol > 0;
    record('app_filtering', ok, JSON.stringify(filterCheck));
  } catch (err) {
    record('app_filtering', false, `${err.name}: ${err.message}`);
  }

  // Test renderHouseDetailCard on real house + synthetic multi-year (1869..1921) & epistemic house
  try {
    const houseRes = vm.runInContext(`
      (() => {
        renderHouseDetailCard(housesData[0]);
        const realHtml = document.getElementById("house-detail-card").innerHTML;
        const synthHouse = {
          id: "cp_test_synth",
          number: "999",
          localName: "Usedlost čp. 999 (Test)",
          type: "Usedlost",
          sector: "Test",
          description: "Testovací popis",
          location: { precision: "ruian_verified", source: "RÚIAN" },
          census: [
            { year: 1869, houseOwner: "Test69", inhabitants: [{ name: "A69", relation: "Majitel", birthYear: 1830 }] },
            { year: 1880, houseOwner: "Test80", inhabitants: [{ name: "A80", relation: "Majitel", birthYear: 1830 }] },
            { year: 1890, houseOwner: "Test90", inhabitants: [{ name: "A90", relation: "Majitel", birthYear: 1830 }] },
            { year: 1900, houseOwner: "Test00", inhabitants: [{ name: "A00", relation: "Majitel", birthYear: 1830 }] },
            { year: 1921, houseOwner: "Test21", inhabitants: [{ name: "A21", relation: "Majitel", birthYear: 1870 }] }
          ],
          documents: [
            { type: "Kronika", year: 1910, title: "DocDraftTest", description: "Popis", epistemic: "ocr-draft" }
          ],
          timeline: [
            { year: 1650, owner: "TestOwner", event: "Pozemková kniha", epistemic: "ocr-draft" }
          ]
        };
        renderHouseDetailCard(synthHouse);
        const synthHtml = document.getElementById("house-detail-card").innerHTML;
        return {
          realHasName: realHtml.includes(housesData[0].localName.replace(/&/g, "&amp;")) || realHtml.length > 100,
          has1880: synthHtml.includes("A80") && synthHtml.includes("1880"),
          has1890: synthHtml.includes("A90") && synthHtml.includes("1890"),
          has1900: synthHtml.includes("A00") && synthHtml.includes("1900"),
          hasOcrDraftBadge: /ocr-draft/i.test(synthHtml)
        };
      })()
    `, env.ctx);
    record(
      'app_renderHouseDetailCard_basic',
      houseRes.realHasName,
      'renders real house card without error'
    );
    record(
      'app_renderHouseDetailCard_multiyear_1880_1900',
      houseRes.has1880 && houseRes.has1890 && houseRes.has1900,
      `1880=${houseRes.has1880}, 1890=${houseRes.has1890}, 1900=${houseRes.has1900}`
    );
    record(
      'app_renderHouseDetailCard_epistemic_badges',
      houseRes.hasOcrDraftBadge,
      `renders explicit epistemic badge on documents/timeline: ${houseRes.hasOcrDraftBadge}`
    );
  } catch (err) {
    record('app_renderHouseDetailCard', false, `${err.name}: ${err.message}`);
  }

  // Test renderParishRegistersTable: critical check that epistemic="ocr-draft" is NEVER rendered as [doc]
  try {
    const parishRes = vm.runInContext(`
      (() => {
        const origEntries = parishRegistersData.entries;
        const synth = [
          {
            id: "m_synth_doc",
            sign: "23-2",
            parish: "České Petrovice",
            record_type: "N",
            year: 1790,
            date_raw: "1790-01-01",
            scan: 5,
            village_tag: "Böhmisch Petersdorf",
            epistemic: "doc",
            subject: "SYNTH_DOC_SUBJ",
            transcription: "Test doc"
          },
          {
            id: "m_synth_disputed",
            sign: "2-8336",
            parish: "Bartošovice",
            record_type: "Z",
            year: 1591,
            date_raw: "1591-11-03",
            scan: 4,
            village_tag: "Pitzßdorff",
            epistemic: "doc_disputed",
            subject: "SYNTH_DISPUTED_SUBJ",
            transcription: "Test disputed"
          },
          {
            id: "m_synth_ocrdraft",
            sign: "23-2",
            parish: "České Petrovice",
            record_type: "N",
            year: 1791,
            date_raw: "1791-02-02",
            scan: 6,
            village_tag: "Böhmisch Petersdorf",
            epistemic: "ocr-draft",
            subject: "SYNTH_OCRDRAFT_SUBJ",
            transcription: "Test transcription"
          }
        ];
        parishRegistersData.entries = synth.concat(origEntries);
        currentParishPage = 1;
        currentParishVol = "all";
        currentParishType = "all";
        currentParishSearch = "";
        showDisputedParish = true;
        renderParishRegistersTable();
        const html = document.getElementById("parish-table-body").innerHTML;
        parishRegistersData.entries = origEntries;
        renderParishRegistersTable();

        const rows = html.split("<tr ").slice(1);
        const docRow = rows.find(r => r.includes("SYNTH_DOC_SUBJ")) || "";
        const dispRow = rows.find(r => r.includes("SYNTH_DISPUTED_SUBJ")) || "";
        const ocrRow = rows.find(r => r.includes("SYNTH_OCRDRAFT_SUBJ")) || "";
        return {
          docHasDocBadge: docRow.includes("[doc]") && !docRow.includes("ocr-draft"),
          dispHasDisputedBadge: dispRow.includes("sporné [doc]"),
          ocrShowsOcrDraft: /ocr-draft/i.test(ocrRow),
          ocrNeverShowsDoc: ocrRow.length > 0 && !ocrRow.includes("[doc]")
        };
      })()
    `, env.ctx);
    const ok = parishRes.docHasDocBadge && parishRes.dispHasDisputedBadge && parishRes.ocrShowsOcrDraft && parishRes.ocrNeverShowsDoc;
    record('app_renderParishRegistersTable_epistemic', ok, JSON.stringify(parishRes));
  } catch (err) {
    record('app_renderParishRegistersTable_epistemic', false, `${err.name}: ${err.message}`);
  }
}

function runClusterVmTests() {
  const env = createBrowserEnv('cluster');
  const scripts = ['data/houses.js', 'data/people.js', 'data/cluster_dataset.js'];
  const extPath = path.join(ROOT, 'data/cluster_records_ext.js');
  const hasExt = fs.existsSync(extPath);
  if (hasExt) scripts.push('data/cluster_records_ext.js');
  scripts.push('cluster_app.js');

  let loadOk = true;
  for (const rel of scripts) {
    try {
      loadScriptIntoVm(env.ctx, rel);
    } catch (err) {
      loadOk = false;
      record(`cluster_vm_load:${rel}`, false, err.message);
    }
  }
  if (loadOk) {
    record('cluster_vm_load_all', true, `loaded ${scripts.length} files (cluster_records_ext=${hasExt})`);
  }

  try {
    const res = vm.runInContext(`
      (() => {
        initClusterApp();
        setClusterFilter('multi');
        setClusterSearch('Scholz');
        setClusterFilter('all');
        setClusterSearch('');
        switchMainTab('review');
        switchMainTab('typology');
        switchMainTab('network');
        switchMainTab('timeline');
        switchMainTab('identity');

        let missingIds = 0;
        for (const c of clState.clusters) {
          for (const rid of (c.recordIds || [])) {
            if (!clState.recordsById.has(rid)) missingIds++;
          }
        }
        return {
          recordsSize: clState.recordsById.size,
          clustersCount: clState.clusters.length,
          missingIds
        };
      })()
    `, env.ctx);
    const ok = res.recordsSize > 0 && res.clustersCount > 0 && res.missingIds === 0;
    record('cluster_app_init_and_hydration', ok, JSON.stringify(res));
  } catch (err) {
    record('cluster_app_init_and_hydration', false, `${err.name}: ${err.message}`);
  }

  // Verify cluster_app.js supports clusterRecordsExt hydration even if external file doesn't exist yet
  try {
    const extEnv = createBrowserEnv('cluster');
    vm.runInContext(`
      const housesData = [];
      const peopleData = [];
      const clusterDataset = {
        meta: { aronUrlsBySign: {}, archetypes: {}, badgeByKey: {} },
        stats: { totalRecords: 1 },
        records: [],
        identityClusters: [{ id: "cl_ext_1", canonicalName: "Ext Test", recordIds: ["ext_rec_1"], sourcesUsed: ["23-2"] }],
        candidatePairs: [],
        migrationFlows: [],
        kinshipEdges: [],
        knowledgeGraph: { nodes: [], edges: [] }
      };
      const clusterRecordsExt = [{ id: "ext_rec_1", year: 1800, fullName: "Ext Test", sourceTypeLabel: "Matrika" }];
    `, extEnv.ctx);
    loadScriptIntoVm(extEnv.ctx, 'cluster_app.js');
    const hydrated = vm.runInContext(`
      initClusterApp();
      clState.recordsById.has("ext_rec_1")
    `, extEnv.ctx);
    record('cluster_app_supports_clusterRecordsExt', Boolean(hydrated), `hydrated ext_rec_1=${hydrated}`);
  } catch (err) {
    record('cluster_app_supports_clusterRecordsExt', false, `${err.name}: ${err.message}`);
  }
}

function runNeverejneOfflineTest() {
  const htmlPath = path.join(ROOT, 'neverejne/web/index.html');
  const dataPath = path.join(ROOT, 'neverejne/web/neverejne_data.js');
  if (!fs.existsSync(htmlPath) || !fs.existsSync(dataPath)) {
    record(
      'neverejne_web_offline',
      false,
      `missing offline portal files (index.html=${fs.existsSync(htmlPath)}, neverejne_data.js=${fs.existsSync(dataPath)})`
    );
    return;
  }

  const html = fs.readFileSync(htmlPath, 'utf-8');
  const hasScriptTag = /<script[^>]+src=["'](?:\.\/)?neverejne_data\.js["']/i.test(html);
  const usesFetch = /\bfetch\s*\(/i.test(html);
  if (!hasScriptTag || usesFetch) {
    record('neverejne_web_offline_contract', false, `hasScriptTag=${hasScriptTag}, usesFetch=${usesFetch}`);
  } else {
    record('neverejne_web_offline_contract', true, 'uses <script src="neverejne_data.js"> without fetch()');
  }

  // Evaluate neverejne_data.js and inline scripts in vm
  try {
    const env = createBrowserEnv('neverejne');
    loadScriptIntoVm(env.ctx, 'neverejne/web/neverejne_data.js');
    const inlineScripts = [...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)].map(m => m[1]);
    for (const s of inlineScripts) {
      vm.runInContext(s, env.ctx, { filename: 'neverejne/web/index.html#inline' });
    }
    if (Array.isArray(env.docListeners.DOMContentLoaded)) {
      env.docListeners.DOMContentLoaded.forEach(fn => fn());
    }
    record('neverejne_web_vm_eval', true, `evaluated neverejne_data.js + ${inlineScripts.length} inline script(s) cleanly`);
  } catch (err) {
    record('neverejne_web_vm_eval', false, `${err.name}: ${err.message}`);
  }
}

runAppVmTests();
runClusterVmTests();
runNeverejneOfflineTest();

const passed = results.filter(r => r.ok).length;
const failed = results.filter(r => !r.ok).length;
console.log(`\nSummary: ${passed} passed, ${failed} failed (total ${results.length})`);
process.exit(failed > 0 ? 1 : 0);
