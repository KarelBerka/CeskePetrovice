/**
 * Sestaví sjednocený rejstřík všech obyvatel ze sčítání lidu (1869, 1880, 1890, 1900 & 1921)
 * přímo z data/houses.js -> data/census_registry.js, a ověří integritu linkedCensusIds
 * v data/people.js (vč. deterministických ID cen_<year>_<houseId>_<rowIdx>).
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

function normTok(s) {
  return (s || '')
    .toString()
    .toLowerCase()
    .replace(/ß/g, 'ss')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();
}

function loadGlobalVar(relPath, varName) {
  const fullPath = path.join(__dirname, relPath);
  if (!fs.existsSync(fullPath)) return undefined;
  const code = fs.readFileSync(fullPath, 'utf-8');
  const ctx = {};
  vm.runInNewContext(`${code}\nthis.__EXPORT__ = typeof ${varName} !== 'undefined' ? ${varName} : undefined;`, ctx);
  return ctx.__EXPORT__;
}

function getPersonCategory(relation = '', occupation = '', notes = '') {
  const text = `${relation} ${occupation} ${notes}`.toLowerCase();

  if (/výměnk|ausgeding/.test(text)) {
    return { key: 'vymenek', label: 'Výměnkář / Výměnkářka', icon: '👴', badgeClass: 'bg-stone-100 text-stone-900 border-stone-300' };
  }
  if (/farář|kněz|učitel|finanč|strážmistr|dozorce|pfarrer|lehrer|komisař/.test(text)) {
    return { key: 'vzdelanec', label: 'Duchovní / Učitel / Finanční stráž', icon: '🎓', badgeClass: 'bg-indigo-100 text-indigo-950 border-indigo-300' };
  }
  if (/čeled|pohůnek|děvečk|slouž|služeb|kočí|knecht|magd|köchin|schovan|učedník/.test(text)) {
    return { key: 'celed', label: 'Čeleď, služebnictvo & učedníci', icon: '🐎', badgeClass: 'bg-amber-100 text-amber-950 border-amber-300' };
  }
  if (/majitel|hospodář|wirthschaftsbesitzer|samostatn|hostinský|hostinství|mlynář/.test(text) && !/pomocník|dělník/.test(text)) {
    return { key: 'grunt', label: 'Držitel gruntu / Živnostník', icon: '🏡', badgeClass: 'bg-emerald-100 text-emerald-950 border-emerald-300' };
  }
  if (/tkadl|tkalcov|weber|lohnweber|zedn|tesař|obuvn|krejč|truhlář|dřevař|dělník|nádeník|knofl/.test(text)) {
    return { key: 'remeslo', label: 'Tkadlec / Řemeslník / Dělník', icon: '🧵', badgeClass: 'bg-sky-100 text-sky-950 border-sky-300' };
  }
  return { key: 'ostatni', label: 'Rodinný příslušník / Podruh', icon: '👥', badgeClass: 'bg-slate-100 text-slate-800 border-slate-300' };
}

function main() {
  const houses = loadGlobalVar('data/houses.js', 'housesData') || [];
  const people = loadGlobalVar('data/people.js', 'peopleData') || [];

  const registry = [];
  const seenIds = new Set();
  let seqCounter = 0;

  for (const h of houses) {
    const censuses = Array.isArray(h.census) ? h.census : [];
    for (const c of censuses) {
      const year = Number(c.year);
      const inhList = Array.isArray(c.inhabitants) ? c.inhabitants : [];
      let rowIdx = 0;
      for (const inh of inhList) {
        if (!inh || !inh.name) continue;
        seqCounter++;
        rowIdx++;
        const id = `cen_${year}_${h.id}_${rowIdx}`;
        if (seenIds.has(id)) {
          console.error(`ERROR: Duplicate deterministic id ${id}`);
          process.exit(1);
        }
        seenIds.add(id);
        const cat = getPersonCategory(inh.relation, inh.occupation, inh.notes);
        registry.push({
          id,
          seqId: seqCounter,
          censusSeq: inh.seq || null,
          fullName: inh.name,
          censusYear: year,
          isSample: Boolean(c.isSample),
          epistemic: inh.epistemic || c.epistemic || 'doc',
          houseId: h.id,
          houseNumber: h.number,
          sector: h.sector || '',
          locality: 'České Petrovice',
          relation: inh.relation || '-',
          sex: inh.sex || '',
          maritalStatus: inh.maritalStatus || '',
          birthDate: inh.birthDate || (inh.birthYear ? String(inh.birthYear) : '-'),
          birthYear: inh.birthYear || null,
          birthPlace: inh.birthPlace || '-',
          inVillageSince: inh.inVillageSince || '',
          domovska: inh.domovska || '-',
          nationality: inh.nationality || '',
          religion: inh.religion || '',
          literacy: inh.literacy || '',
          occupation: inh.occupation || '-',
          employer: inh.employer || '',
          occupation1914: inh.occupation1914 || '',
          notes: inh.notes || c.source || '',
          scanFile: c.scanFile || '',
          scanTitle: c.scanTitle || '',
          originalUrl: c.originalUrl || '',
          categoryKey: cat.key,
          categoryLabel: cat.label,
          categoryIcon: cat.icon,
          categoryBadgeClass: cat.badgeClass
        });
      }
    }
  }

  const byYear = {};
  for (const r of registry) {
    byYear[r.censusYear] = (byYear[r.censusYear] || 0) + 1;
  }
  const count1921 = byYear[1921] || 0;
  const byId = new Map(registry.map(r => [r.id, r]));

  const outCode =
    '// Automaticky generováno skriptem build_registry.js z data/houses.js\n\n' +
    `const censusRegistryData = ${JSON.stringify(registry)};\n`;
  fs.writeFileSync(path.join(__dirname, 'data/census_registry.js'), outCode, 'utf-8');

  const regKB = fs.statSync(path.join(__dirname, 'data/census_registry.js')).size / 1024;
  console.log(
    `Generated data/census_registry.js (${regKB.toFixed(1)} KB): ${registry.length} records ` +
    `(${Object.keys(byYear).sort().map(y => `${y}: ${byYear[y]}`).join(', ')})`
  );

  for (const reqYr of [1869, 1880, 1890, 1900, 1921]) {
    if (!byYear[reqYr]) {
      console.error(`ERROR: Missing census records for year ${reqYr}`);
      process.exit(1);
    }
  }

  if (count1921 !== 467) {
    console.error(`ERROR: Expected 467 1921 census records, got ${count1921}`);
    process.exit(1);
  }

  const detIdRe = /^cen_(\d+)_(cp\d+[a-z]?|cev\d+|kostel_sv_petra_a_pavla)_(\d+)$/;
  for (const r of registry) {
    const m = detIdRe.exec(r.id);
    if (!m || Number(m[1]) !== r.censusYear || m[2] !== r.houseId) {
      console.error(`ERROR: Non-deterministic ID ${r.id} for (${r.censusYear}, ${r.houseId})`);
      process.exit(1);
    }
  }

  let broken = 0;
  let linkedCount = 0;
  for (const p of people) {
    for (const cid of (p.linkedCensusIds || [])) {
      linkedCount++;
      const rec = byId.get(cid);
      if (!rec) {
        console.error(`BROKEN linkedCensusId in ${p.id}: ${cid}`);
        broken++;
        continue;
      }
      const m = detIdRe.exec(cid);
      const expectedYear = m ? Number(m[1]) : null;
      const expectedHouseId = m ? m[2] : null;
      if (expectedYear !== rec.censusYear || expectedHouseId !== rec.houseId) {
        console.error(`MISMATCH linkedCensusId ${cid} in ${p.id}: got (${rec.censusYear}, ${rec.houseId})`);
        broken++;
      }
      if (p.houseId && rec.houseId !== p.houseId) {
        console.error(`HOUSE MISMATCH linkedCensusId ${cid} in ${p.id}: rec.houseId=${rec.houseId}, expected=${p.houseId}`);
        broken++;
      }
      const pText = normTok(`${p.name} ${(p.aliases || []).join(' ')}`);
      const rToks = normTok(rec.fullName).split(/[^a-z]+/).filter(t => t.length >= 3);
      const matched = rToks.some(rt => pText.includes(rt.replace(/(ova|owa)$/, '')));
      if (!matched) {
        console.error(`SURNAME MISMATCH linkedCensusId ${cid} in ${p.id}: ${rec.fullName} vs ${p.name}`);
        broken++;
      }
    }
  }

  if (broken > 0) {
    console.error(`FAILED Integrity check: ${broken} broken/mismatched linkedCensusIds!`);
    process.exit(1);
  }

  console.log(`Integrity check OK: 0 broken linkedCensusIds (${linkedCount} checked across ${people.length} curated profiles).`);
}

main();
