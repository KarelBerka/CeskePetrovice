#!/usr/bin/env python3
"""
tests/acceptance_test.py
Independent black-box acceptance test suite for České Petrovice (SPEC.md §5.2).

Completely disjoint from tools/validate_project.py (owned by M0).
Reads repository files in read-only mode (plus spawning serve.js transiently on a
test port and running `node --check`) and reports PASS/FAIL for each invariant.
"""

from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
NODE_BIN = os.environ.get("NODE_BIN", r"C:\Program Files\nodejs\node.exe")
if not Path(NODE_BIN).exists():
    NODE_BIN = "node"

HTML_PAGES = [
    "index.html",
    "pribeh.html",
    "mapa.html",
    "obyvatele.html",
    "demografie.html",
    "reference.html",
    "cluster.html",
]

EXPECTED_MATRIKY_FILES = [
    "83_3.json",
    "109_8.json",
    "109_13.json",
    "109_14.json",
    "109_15.json",
    "23_2.json",
    "23_3.json",
    "23_3310_p1.json",
    "23_3310_p2.json",
    "23_6333.json",
    "23_4.json",
    "23_6334.json",
    "23_5.json",
    "23_8990.json",
]

EXPECTED_SCITANI_FILES = [
    "1869_p1.json",
    "1869_p2a.json",
    "1869_p2b.json",
    "1880_p1.json",
    "1880_p2.json",
    "1880_p3.json",
    "1890_p1.json",
    "1890_p2.json",
    "1890_p3.json",
    "1900_p1.json",
    "1900_p2.json",
]

ALLOWED_EPISTEMIC = {"doc", "doc_disputed", "ocr-draft", "ed", "inv"}

# Mapped linkedCensusIds expected after M12 (SPEC.md §3.5 item 2)
EXPECTED_LINKED_IDS_MAP = {
    "p_umlauf_rod_cp1": ("cen_1921_cp1_1", 1921, "cp1", "umlauf"),
    "p_koth_rod_cp7": ("cen_1921_cp7_1", 1921, "cp7", "koth"),
    "p_schroller_rod_cp21": ("cen_1921_cp21_1", 1921, "cp21", "schroller"),
    "p_wenzl_sabata_1823": ("cen_1869_cp25_1", 1869, "cp25", "sabata"),
    "p_frantisek_chladek_1864": ("cen_1921_cp25_1", 1921, "cp25", "chladek"),
    "p_andreas_faltus_1804": ("cen_1869_cp27_1", 1869, "cp27", "faltus"),
    "p_filomena_adlerova_1877": ("cen_1921_cp83_2", 1921, "cp83", "adler"),
    "p_adolf_scholz_1882": ("cen_1921_cp152_1", 1921, "cp152", "scholz"),
    "p_ferdinand_pacha_1881": ("cen_1921_cp156_1", 1921, "cp156", "pacha"),
    "p_frantisek_slesinger_1882": ("cen_1921_cp160_4", 1921, "cp160", "slesinger"),
    "p_josef_gruber_1894": ("cen_1921_cp160_7", 1921, "cp160", "gruber"),
}

MATRIKY_BOILERPLATE_RE = re.compile(
    r"a\s+zaps[áa]n\s+byti\s+[žz][áa]d[áa]"
    r"|val[ée]\s+panstv[íi],\s*okresn[íi]\s+ou[řr]ad"
    r"|dorf\s*N="
    r"|\bPfarren\b"
    r"|\bJodesart\b",
    re.IGNORECASE,
)

EXCLUDED_HOMONYM_PATTERNS = [
    r"deutsch\s+petersdorf",
    r"\bpetrovičky\b",
    r"\bvernéřovice\b",
    r"\b547743\b",
    r"\bpetříkovice\b",
    r"\bpetrušov\b",
    r"petrovice\s+u\s+štoků",
    r"petrovice\s+u\s+lanškrouna",
]

GDPR_FORBIDDEN_PATTERNS = [
    ("Barinka_path", re.compile(r"Barinka/", re.IGNORECASE)),
    ("D01_Prvopis", re.compile(r"D01_(?!\*Prvopis)[^\s\"']*Prvopis", re.IGNORECASE)),
    ("Nowakowski", re.compile(r"\bNowakowski\b", re.IGNORECASE)),
    ("Sikora", re.compile(r"\bS[íi]kora\b", re.IGNORECASE)),
    ("Miroslav_Fas", re.compile(r"\bMiroslav\s+Fas\b", re.IGNORECASE)),
    ("Dominik_Duka", re.compile(r"\bDominik\s+Duka\b", re.IGNORECASE)),
    ("Petr_far_kron_026_032", re.compile(r"Petr\.far\.kron\.\s*0?(?:2[6-9]|3[0-2])\b", re.IGNORECASE)),
]


class Suite:
    def __init__(self) -> None:
        self.results: list[tuple[str, bool, str]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.results.append((name, ok, detail))
        tag = "PASS" if ok else "FAIL"
        msg = f"[{tag}] {name}" + (f" — {detail}" if detail else "")
        print(msg)
        return ok


def load_js_vars(files_and_vars: list[tuple[Path, str]]) -> dict:
    """Evaluate one or more JS data files via Node vm and return JSON-parsed globals."""
    spec = [{"path": str(p), "var": v} for p, v in files_and_vars]
    node_code = r"""
const fs = require('fs');
const vm = require('vm');
const items = JSON.parse(process.argv[1]);
const ctx = {};
vm.createContext(ctx);
const out = {};
for (const it of items) {
  if (!fs.existsSync(it.path)) {
    out[it.var] = null;
    continue;
  }
  const code = fs.readFileSync(it.path, 'utf8');
  vm.runInContext(code, ctx, { filename: it.path });
  out[it.var] = vm.runInContext(`typeof ${it.var} !== 'undefined' ? ${it.var} : null`, ctx);
}
process.stdout.write(JSON.stringify(out));
"""
    proc = subprocess.run(
        [NODE_BIN, "-e", node_code, json.dumps(spec)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout)


def strip_diacritics(s: str) -> str:
    import unicodedata

    nfd = unicodedata.normalize("NFD", str(s or "").lower())
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


def test_group_coverage(suite: Suite, js_globals: dict) -> None:
    # 1a. matriky-nove
    matriky_dir = ROOT / "data" / "matriky"
    missing_mat = [f for f in EXPECTED_MATRIKY_FILES if not (matriky_dir / f).is_file()]
    empty_mat = []
    if not missing_mat:
        for f in EXPECTED_MATRIKY_FILES:
            d = json.loads((matriky_dir / f).read_text(encoding="utf-8"))
            if not d.get("entries"):
                empty_mat.append(f)
    suite.check(
        "coverage_matriky_nove_13_volumes",
        len(missing_mat) == 0 and len(empty_mat) == 0,
        f"missing={len(missing_mat)} ({missing_mat[:4]}), empty={len(empty_mat)} ({empty_mat[:4]})",
    )

    arch_src = json.loads((ROOT / "data" / "archival_sources.json").read_text(encoding="utf-8"))
    signs_in_catalog = {v.get("sign") for v in arch_src.get("aron_parish_registers", [])}
    missing_catalog_signs = [s for s in ("83-3", "109-14") if s not in signs_in_catalog]
    suite.check(
        "coverage_archival_sources_catalog",
        len(missing_catalog_signs) == 0,
        f"missing signs in archival_sources.json: {missing_catalog_signs}",
    )

    # 1b. scitani 1869-1900
    scitani_dir = ROOT / "data" / "scitani"
    missing_sci = [f for f in EXPECTED_SCITANI_FILES if not (scitani_dir / f).is_file()]
    empty_sci = []
    if not missing_sci:
        for f in EXPECTED_SCITANI_FILES:
            d = json.loads((scitani_dir / f).read_text(encoding="utf-8"))
            if not d.get("houses"):
                empty_sci.append(f)
    suite.check(
        "coverage_scitani_1869_1900_batches",
        len(missing_sci) == 0 and len(empty_sci) == 0,
        f"missing={len(missing_sci)} ({missing_sci[:4]}), empty={len(empty_sci)} ({empty_sci[:4]})",
    )

    houses = js_globals.get("housesData") or []
    house_years = {c.get("year") for h in houses for c in (h.get("census") or []) if c.get("inhabitants")}
    reg = js_globals.get("censusRegistryData") or []
    reg_years = {r.get("censusYear") for r in reg}
    expected_years = {1869, 1880, 1890, 1900, 1921}
    suite.check(
        "coverage_scitani_integrated_houses_and_registry",
        expected_years.issubset(house_years) and expected_years.issubset(reg_years),
        f"housesYears={sorted(house_years)}, registryYears={sorted(reg_years)}",
    )

    # 1c. kroniky
    kron_files = [
        ROOT / "data" / "kroniky" / "nemecka_kronika.json",
        ROOT / "data" / "kroniky" / "farni_kronika_public.json",
    ]
    kron_ok = all(p.is_file() and bool(json.loads(p.read_text(encoding="utf-8")).get("chapters")) for p in kron_files)
    suite.check(
        "coverage_kroniky_public_json",
        kron_ok,
        "missing or empty: " + ", ".join(p.name for p in kron_files if not p.is_file()),
    )

    # 1d. zamrsk pozemkove
    poz_files = [ROOT / "data" / "pozemkove" / f"zamrsk_p{i}.json" for i in (1, 2, 3)]
    poz_ok = all(
        p.is_file()
        and (
            bool(json.loads(p.read_text(encoding="utf-8")).get("folios"))
            or bool(json.loads(p.read_text(encoding="utf-8")).get("transactions"))
        )
        for p in poz_files
    )
    suite.check(
        "coverage_pozemkove_zamrsk",
        poz_ok,
        "missing or empty: " + ", ".join(p.name for p in poz_files if not p.is_file()),
    )


def test_epistemic_and_traceability(suite: Suite, js_globals: dict) -> None:
    bad_ep = []
    uninspected_doc = []
    global_default_files = []

    # Check data/matriky/*.json
    boilerplate_hits = []
    for p in sorted((ROOT / "data" / "matriky").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        vol = d.get("volume") or {}
        inspected = set(vol.get("inspected_scans") or [])
        for idx, e in enumerate(d.get("entries") or []):
            ep = e.get("epistemic")
            if ep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}[{idx}]:{ep}")
            if ep == "doc" and e.get("scan") not in inspected:
                uninspected_doc.append(f"{p.name}:{e.get('id', idx)} scan={e.get('scan')}")
            if ep == "doc":
                for field, val in e.items():
                    if isinstance(val, str):
                        m = MATRIKY_BOILERPLATE_RE.search(val)
                        if m:
                            boilerplate_hits.append(f"{p.name}:{e.get('id', idx)}.{field}={m.group(0)!r}")

    # Check data/scitani/*.json
    for p in sorted((ROOT / "data" / "scitani").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if "epistemic_default" in d:
            global_default_files.append(p.name)
        inspected = set(d.get("inspected_scans") or [])
        for hkey, hobj in (d.get("houses") or {}).items():
            hep = hobj.get("epistemic")
            if hep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}:house[{hkey}]:{hep}")
            scans_for_house = {
                s for s in (hobj.get("scan_cover"), hobj.get("scan_inside"), hobj.get("scan_end")) if s is not None
            }
            if hep == "doc" and not (scans_for_house & inspected):
                uninspected_doc.append(f"{p.name}:house[{hkey}] scans={sorted(scans_for_house)}")
            for idx, inh in enumerate(hobj.get("inhabitants") or []):
                iep = inh.get("epistemic")
                if iep not in ALLOWED_EPISTEMIC:
                    bad_ep.append(f"{p.name}:house[{hkey}].inh[{idx}]:{iep}")
                if iep == "doc" and not (scans_for_house & inspected):
                    uninspected_doc.append(f"{p.name}:house[{hkey}].inh[{idx}]")

    # Check data/kroniky/*.json
    for p in sorted((ROOT / "data" / "kroniky").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        inspected = set((d.get("meta") or {}).get("inspected_scans") or [])
        for idx, ch in enumerate(d.get("chapters") or []):
            ep = ch.get("epistemic")
            if ep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}:ch[{idx}]:{ep}")
            if ep == "doc":
                s0 = ch.get("scan_start")
                s1 = ch.get("scan_end")
                if s0 is None or s1 is None or not any(s in inspected for s in range(int(s0), int(s1) + 1)):
                    uninspected_doc.append(f"{p.name}:ch[{idx}]")
        for idx, ev in enumerate(d.get("house_events") or []):
            ep = ev.get("epistemic")
            if ep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}:ev[{idx}]:{ep}")
            if ep == "doc" and ev.get("source_scan") not in inspected:
                uninspected_doc.append(f"{p.name}:ev[{idx}]")

    # Check data/pozemkove/*.json
    for p in sorted((ROOT / "data" / "pozemkove").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        inspected = set((d.get("meta") or {}).get("inspected_scans") or [])
        for idx, fol in enumerate(d.get("folios") or []):
            ep = fol.get("epistemic")
            if ep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}:fol[{idx}]:{ep}")
            if ep == "doc" and fol.get("scan_num") not in inspected:
                uninspected_doc.append(f"{p.name}:fol[{idx}]")
        for idx, tr in enumerate(d.get("transactions") or []):
            ep = tr.get("epistemic")
            if ep not in ALLOWED_EPISTEMIC:
                bad_ep.append(f"{p.name}:tr[{idx}]:{ep}")
            if ep == "doc" and tr.get("scan_num") not in inspected:
                uninspected_doc.append(f"{p.name}:tr[{idx}]")

    suite.check(
        "epistemic_per_record_and_inspected_scans",
        len(bad_ep) == 0 and len(uninspected_doc) == 0 and len(global_default_files) == 0,
        f"badEp={len(bad_ep)} ({bad_ep[:3]}), uninspectedDoc={len(uninspected_doc)} ({uninspected_doc[:3]}), globalDefault={global_default_files}",
    )

    # No ocr-draft in cluster_dataset.js or cluster_records_ext.js
    cd = js_globals.get("clusterDataset") or {}
    ext_recs = js_globals.get("clusterRecordsExt") or []
    all_cluster_recs = list(cd.get("records") or []) + list(ext_recs)
    ocr_in_clusters = [
        r.get("id")
        for r in all_cluster_recs
        if r.get("epistemic") == "ocr-draft" or "ocr-draft" in str(r.get("sourceTypeLabel") or "").lower()
    ]
    suite.check(
        "epistemic_no_ocr_draft_in_clusters",
        len(ocr_in_clusters) == 0,
        f"found {len(ocr_in_clusters)} ocr-draft records in cluster dataset ({ocr_in_clusters[:3]})",
    )

    # Parish registers [doc] vs ocr-draft check
    pr_list = []
    for var_name in ("parishRegistersData", "parishRegistersNoveData"):
        val = js_globals.get(var_name)
        if val:
            pr_list.extend(val.get("entries") or [])
    invalid_pr_ep = [e.get("id") for e in pr_list if e.get("epistemic") not in ALLOWED_EPISTEMIC]
    suite.check(
        "epistemic_parish_registers_valid_tags",
        len(invalid_pr_ep) == 0,
        f"invalid epistemic tags in parish_registers*.js: {len(invalid_pr_ep)}",
    )
    suite.check(
        "matriky_doc_no_printed_boilerplate",
        len(boilerplate_hits) == 0,
        f"hits={len(boilerplate_hits)} ({boilerplate_hits[:5]})",
    )


def test_deterministic_ids_and_people_links(suite: Suite, js_globals: dict) -> None:
    reg = js_globals.get("censusRegistryData") or []
    people = js_globals.get("peopleData") or []

    count_1921 = sum(1 for r in reg if r.get("censusYear") == 1921)
    suite.check("registry_1921_count_467", count_1921 == 467, f"got {count_1921}")

    det_re = re.compile(r"^cen_(1869|1880|1890|1900|1921)_[a-zA-Z0-9_]+_\d+$")
    non_det = [r.get("id") for r in reg if not det_re.match(str(r.get("id") or ""))]
    seen_ids = set()
    dup_ids = []
    for r in reg:
        rid = r.get("id")
        if rid in seen_ids:
            dup_ids.append(rid)
        seen_ids.add(rid)

    suite.check(
        "registry_deterministic_unique_ids",
        len(non_det) == 0 and len(dup_ids) == 0 and len(reg) > 0,
        f"nonDeterministic={len(non_det)} ({non_det[:3]}), duplicates={len(dup_ids)}",
    )

    by_id = {r.get("id"): r for r in reg}
    broken_links = []
    mismatched_links = []
    checked_expected = set()
    for p in people:
        pid = p.get("id")
        for cid in p.get("linkedCensusIds") or []:
            rec = by_id.get(cid)
            if not rec:
                broken_links.append(f"{pid}->{cid}")
                continue
            if pid in EXPECTED_LINKED_IDS_MAP:
                checked_expected.add(pid)
                exp_id, exp_year, exp_hid, exp_tok = EXPECTED_LINKED_IDS_MAP[pid]
                if cid != exp_id or rec.get("censusYear") != exp_year or rec.get("houseId") != exp_hid or exp_tok not in strip_diacritics(rec.get("fullName", "")):
                    mismatched_links.append(f"{pid}: got {cid} ({rec.get('censusYear')}, {rec.get('houseId')}, {rec.get('fullName')}), expected {exp_id}")

    missing_expected = sorted(set(EXPECTED_LINKED_IDS_MAP) - checked_expected)
    assert len(checked_expected) == len(EXPECTED_LINKED_IDS_MAP), (
        f"EXPECTED_LINKED_IDS_MAP profiles silently skipped: {missing_expected}"
    )

    suite.check(
        "people_linkedCensusIds_verified",
        len(broken_links) == 0 and len(mismatched_links) == 0 and len(checked_expected) == len(EXPECTED_LINKED_IDS_MAP),
        f"checked={len(checked_expected)}/{len(EXPECTED_LINKED_IDS_MAP)}, broken={broken_links}, mismatched={mismatched_links[:3]}, missing={missing_expected}",
    )


def test_cluster_size_and_coverage(suite: Suite, js_globals: dict) -> None:
    cd_path = ROOT / "data" / "cluster_dataset.js"
    cd_mb = cd_path.stat().st_size / (1024 * 1024)
    suite.check("cluster_dataset_under_4MB", cd_mb < 4.0, f"size={cd_mb:.3f} MB")

    cd = js_globals.get("clusterDataset") or {}
    ext = js_globals.get("clusterRecordsExt") or []
    rec_ids = {r.get("id") for r in (cd.get("records") or []) if r.get("id")}
    rec_ids.update(r.get("id") for r in ext if r.get("id"))

    missing_cluster_recs = []
    for cl in cd.get("identityClusters") or []:
        for rid in cl.get("recordIds") or []:
            if rid not in rec_ids:
                missing_cluster_recs.append(f"{cl.get('id')}:{rid}")

    missing_pair_recs = []
    for pair in cd.get("candidatePairs") or []:
        for k in ("recordIdA", "recordIdB"):
            rid = pair.get(k)
            if rid and rid not in rec_ids:
                missing_pair_recs.append(f"{pair.get('id')}:{rid}")

    suite.check(
        "cluster_100pct_recordIds_coverage",
        len(rec_ids) > 0 and len(missing_cluster_recs) == 0 and len(missing_pair_recs) == 0,
        f"records={len(rec_ids)}, missingInClusters={len(missing_cluster_recs)}, missingInPairs={len(missing_pair_recs)}",
    )


def test_homonym_guard(suite: Suite, js_globals: dict) -> None:
    hom_re = re.compile("|".join(EXCLUDED_HOMONYM_PATTERNS), re.IGNORECASE)
    violations = []

    def check_val(src: str, val: str | None) -> None:
        if not val:
            return
        if hom_re.search(val):
            violations.append(f"{src}: {val}")

    for p in sorted((ROOT / "data" / "matriky").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for e in d.get("entries") or []:
            check_val(f"{p.name}:{e.get('id')}.locality", e.get("locality"))
            check_val(f"{p.name}:{e.get('id')}.village_tag", e.get("village_tag"))

    for var_name in ("parishRegistersData", "parishRegistersNoveData"):
        pr = js_globals.get(var_name)
        if pr:
            for e in pr.get("entries") or []:
                check_val(f"{var_name}:{e.get('id')}.locality", e.get("locality"))
                check_val(f"{var_name}:{e.get('id')}.village_tag", e.get("village_tag"))

    for r in js_globals.get("censusRegistryData") or []:
        check_val(f"census_registry:{r.get('id')}.locality", r.get("locality"))

    suite.check(
        "homonym_exclusion_in_public_records",
        len(violations) == 0,
        f"violations={len(violations)} ({violations[:3]})",
    )


def test_gdpr_and_neverejne(suite: Suite, js_globals: dict) -> None:
    public_files: list[Path] = []
    for sub in ("data", "docs"):
        d = ROOT / sub
        if d.is_dir():
            for p in d.rglob("*"):
                if p.is_file() and p.suffix.lower() in {".js", ".json", ".md", ".txt", ".html"}:
                    public_files.append(p)
    for p in ROOT.glob("*.html"):
        public_files.append(p)
    for name in ("app.js", "cluster_app.js"):
        p = ROOT / name
        if p.is_file():
            public_files.append(p)

    hits = []
    for p in sorted(public_files):
        txt = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(ROOT).as_posix()
        for label, rx in GDPR_FORBIDDEN_PATTERNS:
            if rx.search(txt):
                hits.append(f"{rel}:{label}")

    # Specific check for stale post-1945 chronicle range 1778-2008 in public story/news/vytah
    for rel in ("data/story.js", "data/news.js", "docs/vytah_kroniky_nemecka_a_farni.md"):
        p = ROOT / rel
        if p.is_file():
            txt = p.read_text(encoding="utf-8", errors="replace")
            if re.search(r"1778\s*[–-]\s*2008", txt):
                hits.append(f"{rel}:1778-2008")

    # Statutory parish protection periods: N <= 1925, O <= 1950, Z <= 1995
    limits = {"N": 1925, "O": 1950, "Z": 1995}
    parish_over_limit = []
    for p in sorted((ROOT / "data" / "matriky").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for e in d.get("entries") or []:
            rt = e.get("record_type")
            yr = e.get("year")
            if rt in limits and isinstance(yr, int) and yr > limits[rt]:
                parish_over_limit.append(f"{p.name}:{e.get('id')}({rt} {yr})")
    for var_name in ("parishRegistersData", "parishRegistersNoveData"):
        pr = js_globals.get(var_name)
        if pr:
            for e in pr.get("entries") or []:
                rt = e.get("record_type")
                yr = e.get("year")
                if rt in limits and isinstance(yr, int) and yr > limits[rt]:
                    parish_over_limit.append(f"{var_name}:{e.get('id')}({rt} {yr})")

    suite.check(
        "gdpr_no_forbidden_terms_or_overlimit_parish",
        len(hits) == 0 and len(parish_over_limit) == 0,
        f"forbiddenHits={hits[:5]}, overLimitParish={parish_over_limit[:5]}",
    )

    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").is_file() else ""
    neverejne_ignored = any(line.strip().rstrip("/") == "neverejne" for line in gitignore.splitlines())
    nev_data = ROOT / "neverejne" / "data"
    nev_web_html = ROOT / "neverejne" / "web" / "index.html"
    nev_web_data = ROOT / "neverejne" / "web" / "neverejne_data.js"
    has_nev_data = nev_data.is_dir() and any(nev_data.glob("*.json"))
    suite.check(
        "gdpr_neverejne_ignored_and_populated",
        neverejne_ignored and has_nev_data and nev_web_html.is_file() and nev_web_data.is_file(),
        f"gitignored={neverejne_ignored}, hasData={has_nev_data}, webHtml={nev_web_html.is_file()}, webData={nev_web_data.is_file()}",
    )


def test_git_hygiene_and_runtime(suite: Suite) -> None:
    # 1. git status --short hygiene
    gs = subprocess.run(
        ["git", "status", "--short"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    bad_git = []
    forbidden_prefixes = ("pracovni/", "zdroje/", "vyrezy/", "Barinka/", "neverejne/")
    for line in gs.stdout.splitlines():
        path_part = line[3:].strip().strip('"')
        if any(path_part.startswith(pref) or f"/{pref}" in path_part for pref in forbidden_prefixes):
            bad_git.append(line)
    suite.check("git_hygiene_no_forbidden_paths", len(bad_git) == 0, f"badGit={bad_git[:5]}")

    # 2. node --check on all .js files
    js_files = [
        p
        for p in ROOT.rglob("*.js")
        if "node_modules" not in p.parts and ".git" not in p.parts
    ]
    js_failures = []
    for p in js_files:
        proc = subprocess.run([NODE_BIN, "--check", str(p)], cwd=str(ROOT), capture_output=True, text=True)
        if proc.returncode != 0:
            js_failures.append(p.relative_to(ROOT).as_posix())
    suite.check("node_syntax_check_all_js", len(js_failures) == 0, f"checked={len(js_files)}, failed={js_failures}")

    # 3. serve.js HTTP 200 on all 7 HTML pages
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]

    env = os.environ.copy()
    env["PORT"] = str(port)
    srv = subprocess.Popen(
        [NODE_BIN, str(ROOT / "serve.js")],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    http_errors = []
    try:
        ready = False
        for _ in range(30):
            if srv.poll() is not None:
                break
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/index.html", timeout=2) as resp:
                    if resp.status == 200:
                        ready = True
                        break
            except Exception:
                time.sleep(0.15)
        if not ready:
            http_errors.append("serve.js did not become ready")
        else:
            for page in HTML_PAGES:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/{page}", timeout=5) as resp:
                        if resp.status != 200:
                            http_errors.append(f"{page}:HTTP {resp.status}")
                except Exception as exc:
                    http_errors.append(f"{page}:{exc}")
    finally:
        srv.terminate()
        try:
            srv.wait(timeout=5)
        except subprocess.TimeoutExpired:
            srv.kill()

    suite.check(
        "serve_js_http_200_all_7_pages",
        len(http_errors) == 0,
        f"pages={len(HTML_PAGES)}, errors={http_errors}",
    )


def main() -> int:
    suite = Suite()
    js_globals = load_js_vars(
        [
            (ROOT / "data" / "houses.js", "housesData"),
            (ROOT / "data" / "people.js", "peopleData"),
            (ROOT / "data" / "census_registry.js", "censusRegistryData"),
            (ROOT / "data" / "parish_registers.js", "parishRegistersData"),
            (ROOT / "data" / "parish_registers_nove.js", "parishRegistersNoveData"),
            (ROOT / "data" / "cluster_dataset.js", "clusterDataset"),
            (ROOT / "data" / "cluster_records_ext.js", "clusterRecordsExt"),
        ]
    )

    test_group_coverage(suite, js_globals)
    test_epistemic_and_traceability(suite, js_globals)
    test_deterministic_ids_and_people_links(suite, js_globals)
    test_cluster_size_and_coverage(suite, js_globals)
    test_homonym_guard(suite, js_globals)
    test_gdpr_and_neverejne(suite, js_globals)
    test_git_hygiene_and_runtime(suite)

    passed = sum(1 for _, ok, _ in suite.results if ok)
    failed = sum(1 for _, ok, _ in suite.results if not ok)
    print(f"\nSummary: {passed} passed, {failed} failed (total {len(suite.results)})")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
