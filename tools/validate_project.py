#!/usr/bin/env python3
"""
Komplexní validační skript projektu České Petrovice (SPEC.md §5.2).

Podporuje dva režimy:
  - `--mode stage2` : validuje dosud vytvořené Stage 2 soubory v `data/{matriky,scitani,kroniky,pozemkove}/*.json`,
                      `neverejne/data/*.json` (pokud existují), nebo konkrétní soubory předané přes `--files`,
                      a kontroluje `.gitignore` + git hygienu.
  - `--mode full`   : (výchozí) kompletní akceptační kontrola všech 4 skupin, schémat, epistemické integrity,
                      deterministických ID, cluster_dataset.js < 4.0 MB, homonym, GDPR/ochranných lhůt,
                      `neverejne/web/`, git hygieny, `node --check`, Node `vm` smoke checku a `serve.js` HTTP 200.

Příklady:
  python -X utf8 tools/validate_project.py --mode stage2
  python -X utf8 tools/validate_project.py --mode stage2 --files data/matriky/83_3.json
  python -X utf8 tools/validate_project.py --mode full
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent

VALID_EPISTEMIC = {"doc", "doc_disputed", "ocr-draft", "ed", "inv"}
ALLOWED_MATRIKY_LOCALITIES = {"České Petrovice", "Čihák", "Tschihak"}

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

EXPECTED_KRONIKY_FILES = [
    "nemecka_kronika.json",
    "farni_kronika_public.json",
]

EXPECTED_POZEMKOVE_FILES = [
    "zamrsk_p1.json",
    "zamrsk_p2.json",
    "zamrsk_p3.json",
]

PUBLIC_HTML_PAGES = [
    "index.html",
    "pribeh.html",
    "mapa.html",
    "obyvatele.html",
    "demografie.html",
    "reference.html",
    "cluster.html",
]

EXCLUDED_HOMONYMS_RE = re.compile(
    r"(deutsch\s+petersdorf|německé\s+petrovice|nemecke\s+petrovice|petrovičky|petrovicky|"
    r"vernéřovice|vernerovice|\b547743\b|petříkovice|petrikovice|petrušov|petrusov|"
    r"petrovice\s+u\s+štoků|petrovice\s+u\s+stoku|petrovice\s+u\s+lanškrouna|petrovice\s+u\s+lanskrouna|"
    r"petrovice\s+u\s+dolní\s+čermné)",
    re.IGNORECASE,
)

# GDPR / ochranné lhůty ve veřejných souborech
GDPR_FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Barinka/ link", re.compile(r"Barinka/", re.IGNORECASE)),
    ("D01_*Prvopis*.pdf file/path", re.compile(r"D01_[A-Za-z0-9_.\-]+Prvopis[A-Za-z0-9_.\-]*\.pdf", re.IGNORECASE)),
    ("Prvopis OCR draft file", re.compile(r"narodni_archiv_prvopisy_ocr_draft", re.IGNORECASE)),
    ("Post-1945 protected name: Nowakowski", re.compile(r"\bNowakowski\b", re.IGNORECASE)),
    ("Post-1945 protected name: Síkora", re.compile(r"\bS[ií]kora\b", re.IGNORECASE)),
    ("Post-1945 protected name: Miroslav Fas", re.compile(r"Miroslav\s+Fas\b", re.IGNORECASE)),
    ("Post-1945 protected name: Dominik Duka", re.compile(r"Dominik\s+Duka\b", re.IGNORECASE)),
    ("Post-1945 census list Petr.far.kron. 026-032", re.compile(r"Petr\.far\.kron\.\s*0?(?:2[6-9]|3[0-2])\b", re.IGNORECASE)),
    ("Post-1945 range 1778-2008", re.compile(r"1778\s*[–-]\s*2008")),
]

FORBIDDEN_GIT_PREFIXES = ("pracovni/", "zdroje/", "vyrezy/", "Barinka/", "neverejne/")

CEN_ID_RE = re.compile(r"^cen_(\d+)_(cp\d+[a-z]?|cev\d+|kostel_sv_petra_a_pavla)_(\d+)$")

# Plně chráněné skeny farní kroniky ověřené vizuálně v M10b
# (sn. 180 = historický 1879/1921–1924; sn. 188 a 221 = smíšené hraniční skeny <=1945 vs >=1946)
PROTECTED_FARNI_SCANS = {19} | set(range(26, 33)) | set(range(47, 51)) | set(range(137, 148)) | {176}

# Surové artefakty / formulářové zbytky z TužkaOCR, které nesmí zůstat v ověřených záznamech epistemic="doc"
DOC_OCR_ARTIFACT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("OCR boilerplate 'a zapsán byti žádá'", re.compile(r"a\s+zaps[aá]n\s+byt[ií]\s+[zž][aá]d[aá]", re.IGNORECASE)),
    ("OCR boilerplate 'valé panství, okresní ouřad'", re.compile(r"val[eé]\s+panstv[ií],?\s+okresn[ií]\s+ou[rř]ad", re.IGNORECASE)),
    ("OCR gibberish 'Jodesart'", re.compile(r"\bJodesart\b")),
    ("OCR truncation 'dorf N='", re.compile(r"\bdorf\s+N=", re.IGNORECASE)),
    ("OCR gibberish 'Pferrkirche'", re.compile(r"\bPferrkirche\b", re.IGNORECASE)),
    ("OCR gibberish 'Ptarren'", re.compile(r"\bPtarren\b", re.IGNORECASE)),
    ("Unverified '[ocr-draft' marker inside doc", re.compile(r"\[ocr-draft", re.IGNORECASE)),
]


class ValidationResult:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.passed: list[str] = []

    def ok(self, msg: str) -> None:
        self.passed.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    @property
    def is_success(self) -> bool:
        return len(self.errors) == 0


def strip_accents_lower(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text or "")
    return "".join(ch for ch in norm if not unicodedata.combining(ch)).lower()


def resolve_node_exe(cli_node: str | None) -> str:
    if cli_node and Path(cli_node).exists():
        return cli_node
    win_default = r"C:\Program Files\nodejs\node.exe"
    if Path(win_default).exists():
        return win_default
    found = shutil.which("node")
    if found:
        return found
    return win_default


def load_json_safe(path: Path, res: ValidationResult) -> Any | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        res.err(f"{path.relative_to(ROOT).as_posix()}: neplatný JSON ({exc})")
        return None


def check_homonym_field(value: Any, ctx: str, res: ValidationResult) -> None:
    if not value:
        return
    s = str(value).strip()
    if EXCLUDED_HOMONYMS_RE.search(s):
        res.err(f"Homonym safeguard violation in {ctx}: {s!r}")


def check_protective_matrika_entry(entry: dict[str, Any], ctx: str, res: ValidationResult) -> None:
    rt = str(entry.get("record_type") or "").upper()
    yr = entry.get("year")
    if isinstance(yr, int):
        if rt == "N" and yr > 1925:
            res.err(f"GDPR protective term violation (N > 1925) in {ctx}: year={yr}")
        elif rt == "O" and yr > 1950:
            res.err(f"GDPR protective term violation (O > 1950) in {ctx}: year={yr}")
        elif rt == "Z" and yr > 1995:
            res.err(f"GDPR protective term violation (Z > 1995) in {ctx}: year={yr}")
    myr = entry.get("marginal_year") or entry.get("margin_year")
    if isinstance(myr, int):
        if rt == "N" and myr > 1925:
            res.err(f"GDPR protective term violation (marginal N > 1925) in {ctx}: marginal_year={myr}")
        elif rt == "O" and myr > 1950:
            res.err(f"GDPR protective term violation (marginal O > 1950) in {ctx}: marginal_year={myr}")


def validate_matrika_file(path: Path, res: ValidationResult, is_protected: bool = False) -> None:
    rel = path.relative_to(ROOT).as_posix()
    data = load_json_safe(path, res)
    if data is None:
        return
    if not isinstance(data, dict):
        res.err(f"{rel}: kořenový objekt musí být dict")
        return

    vol = data.get("volume")
    entries = data.get("entries")
    if not isinstance(vol, dict):
        res.err(f"{rel}: chybí objekt 'volume'")
        return
    if not isinstance(entries, list):
        res.err(f"{rel}: chybí pole 'entries'")
        return

    if not is_protected and len(entries) == 0:
        res.err(f"{rel}: pole 'entries' je prázdné")
        return

    for req_v in ("sign", "total_scans", "inspected_scans"):
        if req_v not in vol:
            res.err(f"{rel}: volume postrádá povinné pole '{req_v}'")

    inspected = vol.get("inspected_scans")
    if not isinstance(inspected, list):
        res.err(f"{rel}: volume.inspected_scans musí být list")
        inspected_set: set[int] = set()
    else:
        inspected_set = {int(x) for x in inspected if isinstance(x, int)}

    for idx, e in enumerate(entries):
        ectx = f"{rel}:entries[{idx}]({e.get('id', '?')})"
        if not isinstance(e, dict):
            res.err(f"{ectx}: položka není dict")
            continue

        for req_e in ("id", "sign", "locality", "record_type", "year", "scan", "epistemic"):
            if req_e not in e or e.get(req_e) in (None, ""):
                res.err(f"{ectx}: chybí povinné pole '{req_e}'")

        ep = e.get("epistemic")
        if ep not in VALID_EPISTEMIC:
            res.err(f"{ectx}: neplatná hodnota epistemic={ep!r}")
        elif ep == "doc":
            sc = e.get("scan")
            if not isinstance(sc, int) or sc not in inspected_set:
                res.err(f"{ectx}: epistemic='doc' má scan={sc!r}, který není v volume.inspected_scans")
            for field_name in (
                "subject",
                "father",
                "mother",
                "godparents_or_witnesses",
                "transcription",
                "notes",
                "village_tag",
            ):
                val = e.get(field_name)
                if not val:
                    continue
                val_str = str(val)
                for art_label, art_pat in DOC_OCR_ARTIFACT_PATTERNS:
                    if art_pat.search(val_str):
                        res.err(f"{ectx}: epistemic='doc' obsahuje nevyčištěný OCR artefakt ({art_label}) v poli '{field_name}'")

        loc = str(e.get("locality") or "").strip()
        if loc and loc not in ALLOWED_MATRIKY_LOCALITIES:
            res.err(f"{ectx}: nepovolená locality={loc!r} (povoleno: {sorted(ALLOWED_MATRIKY_LOCALITIES)})")
        check_homonym_field(e.get("locality"), f"{ectx}.locality", res)
        check_homonym_field(e.get("village_tag"), f"{ectx}.village_tag", res)

        yr = e.get("year")
        hn = str(e.get("house_number") or "").strip()
        era = e.get("house_number_era")
        if hn and isinstance(yr, int):
            if 1771 <= yr <= 1805 and era is not None and era != "alte":
                res.err(f"{ectx}: záznam z r. {yr} s čp. {hn!r} musí mít house_number_era='alte', má {era!r}")
            elif yr >= 1806 and era is not None and era != "neue":
                res.err(f"{ectx}: záznam z r. {yr} s čp. {hn!r} musí mít house_number_era='neue', má {era!r}")

        if is_protected:
            if not e.get("protective_reason"):
                res.err(f"{ectx}: chráněný záznam musí obsahovat 'protective_reason'")
        else:
            check_protective_matrika_entry(e, ectx, res)

    res.ok(f"{rel}: {len(entries)} entries, {len(inspected_set)} inspected_scans")


def validate_scitani_file(path: Path, res: ValidationResult) -> None:
    rel = path.relative_to(ROOT).as_posix()
    data = load_json_safe(path, res)
    if data is None:
        return
    if not isinstance(data, dict):
        res.err(f"{rel}: kořenový objekt musí být dict")
        return

    if "epistemic_default" in data:
        res.err(f"{rel}: zakázané pole 'epistemic_default' (každý dům a obyvatel musí mít vlastní 'epistemic')")

    for req in ("year", "part", "scan_range", "inspected_scans", "houses"):
        if req not in data:
            res.err(f"{rel}: chybí povinné pole '{req}'")

    yr = data.get("year")
    if yr not in (1869, 1880, 1890, 1900):
        res.err(f"{rel}: neplatný rok sčítání year={yr!r}")

    inspected = data.get("inspected_scans")
    if not isinstance(inspected, list):
        res.err(f"{rel}: inspected_scans musí být list")
        inspected_set: set[int] = set()
    else:
        inspected_set = {int(x) for x in inspected if isinstance(x, int)}

    houses = data.get("houses")
    if not isinstance(houses, dict) or len(houses) == 0:
        res.err(f"{rel}: pole 'houses' musí být neprázdný dict")
        return

    inh_count = 0
    for hkey, house in houses.items():
        hctx = f"{rel}:houses[{hkey!r}]"
        if not isinstance(house, dict):
            res.err(f"{hctx}: hodnota není dict")
            continue
        ep_h = house.get("epistemic")
        if ep_h not in VALID_EPISTEMIC:
            res.err(f"{hctx}: neplatné epistemic={ep_h!r}")

        scan_ref = house.get("scan_inside") if house.get("scan_inside") is not None else house.get("scan_cover")
        if ep_h == "doc":
            if not isinstance(scan_ref, int) or scan_ref not in inspected_set:
                res.err(f"{hctx}: house epistemic='doc', ale scan_inside/cover={scan_ref!r} není v inspected_scans")

        check_homonym_field(house.get("locality"), f"{hctx}.locality", res)

        inhs = house.get("inhabitants")
        if not isinstance(inhs, list):
            res.err(f"{hctx}: 'inhabitants' musí být list")
            continue

        for i_idx, inh in enumerate(inhs):
            ictx = f"{hctx}.inhabitants[{i_idx}]"
            if not isinstance(inh, dict):
                res.err(f"{ictx}: položka není dict")
                continue
            inh_count += 1
            if not inh.get("name"):
                res.err(f"{ictx}: chybí 'name'")
            ep_i = inh.get("epistemic")
            if ep_i not in VALID_EPISTEMIC:
                res.err(f"{ictx}: neplatné epistemic={ep_i!r}")
            elif ep_i == "doc":
                isc = inh.get("scan") if inh.get("scan") is not None else scan_ref
                if not isinstance(isc, int) or isc not in inspected_set:
                    res.err(f"{ictx}: inhabitant epistemic='doc', ale scan={isc!r} není v inspected_scans")

            if yr == 1869 and inh.get("nationality", "") != "":
                res.err(f"{ictx}: sčítání 1869 nesmí mít vyplněnou národnost (Umgangssprache se tehdy nesčítala), má {inh.get('nationality')!r}")

    res.ok(f"{rel}: {len(houses)} houses, {inh_count} inhabitants, {len(inspected_set)} inspected_scans")


def validate_kronika_file(path: Path, res: ValidationResult, is_protected: bool = False) -> None:
    rel = path.relative_to(ROOT).as_posix()
    data = load_json_safe(path, res)
    if data is None:
        return
    if not isinstance(data, dict):
        res.err(f"{rel}: kořenový objekt musí být dict")
        return

    meta = data.get("meta")
    if not isinstance(meta, dict):
        res.err(f"{rel}: chybí objekt 'meta'")
        return
    for req_m in ("source_book", "total_scans", "inspected_scans"):
        if req_m not in meta:
            res.err(f"{rel}: meta postrádá '{req_m}'")

    inspected_set = {int(x) for x in (meta.get("inspected_scans") or []) if isinstance(x, int)}
    chapters = data.get("chapters")
    house_events = data.get("house_events")
    if not isinstance(chapters, list) or len(chapters) == 0:
        res.err(f"{rel}: 'chapters' musí být neprázdný list")
        return
    if not isinstance(house_events, list):
        res.err(f"{rel}: 'house_events' musí být list")
        return

    is_farni_public = path.name == "farni_kronika_public.json"
    if is_farni_public and "clergy_post1945" in data:
        res.err(f"{rel}: veřejná farní kronika nesmí obsahovat 'clergy_post1945'")
    if is_protected and not data.get("protective_reason"):
        res.err(f"{rel}: chráněná kronika musí obsahovat 'protective_reason'")

    for idx, ch in enumerate(chapters):
        cctx = f"{rel}:chapters[{idx}]({ch.get('id', '?')})"
        ep = ch.get("epistemic")
        if ep not in VALID_EPISTEMIC:
            res.err(f"{cctx}: neplatné epistemic={ep!r}")
        s0, s1 = ch.get("scan_start"), ch.get("scan_end")
        if ep == "doc":
            if not isinstance(s0, int) or not isinstance(s1, int):
                res.err(f"{cctx}: epistemic='doc' vyžaduje celočíselné scan_start a scan_end")
            elif s0 not in inspected_set or s1 not in inspected_set:
                res.err(f"{cctx}: epistemic='doc' má scan_start/end ({s0}, {s1}) mimo meta.inspected_scans")
        if is_farni_public and isinstance(s0, int) and isinstance(s1, int):
            overlap = set(range(s0, s1 + 1)) & PROTECTED_FARNI_SCANS
            if overlap:
                res.err(f"{cctx}: veřejná farní kronika zasahuje do chráněných skenů {sorted(overlap)}")

    for idx, ev in enumerate(house_events):
        ectx = f"{rel}:house_events[{idx}]"
        ep = ev.get("epistemic")
        if ep not in VALID_EPISTEMIC:
            res.err(f"{ectx}: neplatné epistemic={ep!r}")
        sc = ev.get("source_scan")
        if ep == "doc":
            if not isinstance(sc, int) or sc not in inspected_set:
                res.err(f"{ectx}: epistemic='doc' má source_scan={sc!r} mimo meta.inspected_scans")
        if is_farni_public and isinstance(sc, int) and sc in PROTECTED_FARNI_SCANS:
            res.err(f"{ectx}: veřejná farní kronika odkazuje na chráněný scan {sc}")

    res.ok(f"{rel}: {len(chapters)} chapters, {len(house_events)} house_events")


def validate_pozemkove_file(path: Path, res: ValidationResult) -> None:
    rel = path.relative_to(ROOT).as_posix()
    data = load_json_safe(path, res)
    if data is None:
        return
    if not isinstance(data, dict):
        res.err(f"{rel}: kořenový objekt musí být dict")
        return

    meta = data.get("meta")
    if not isinstance(meta, dict):
        res.err(f"{rel}: chybí objekt 'meta'")
        return
    for req_m in ("part", "scan_range", "inspected_scans"):
        if req_m not in meta:
            res.err(f"{rel}: meta postrádá '{req_m}'")

    inspected_set = {int(x) for x in (meta.get("inspected_scans") or []) if isinstance(x, int)}
    folios = data.get("folios")
    txs = data.get("transactions")
    if not isinstance(folios, list) or len(folios) == 0:
        res.err(f"{rel}: 'folios' musí být neprázdný list")
        return
    if not isinstance(txs, list):
        res.err(f"{rel}: 'transactions' musí být list")
        return

    for idx, f in enumerate(folios):
        fctx = f"{rel}:folios[{idx}]({f.get('id', '?')})"
        ep = f.get("epistemic")
        if ep not in VALID_EPISTEMIC:
            res.err(f"{fctx}: neplatné epistemic={ep!r}")
        sc = f.get("scan_num")
        if ep == "doc" and (not isinstance(sc, int) or sc not in inspected_set):
            res.err(f"{fctx}: epistemic='doc' má scan_num={sc!r} mimo meta.inspected_scans")
        check_homonym_field(f.get("village_header"), f"{fctx}.village_header", res)

    for idx, tx in enumerate(txs):
        tctx = f"{rel}:transactions[{idx}]({tx.get('id', '?')})"
        ep = tx.get("epistemic")
        if ep not in VALID_EPISTEMIC:
            res.err(f"{tctx}: neplatné epistemic={ep!r}")
        sc = tx.get("scan_num")
        if ep == "doc" and (not isinstance(sc, int) or sc not in inspected_set):
            res.err(f"{tctx}: epistemic='doc' má scan_num={sc!r} mimo meta.inspected_scans")

    res.ok(f"{rel}: {len(folios)} folios, {len(txs)} transactions")


def validate_gdpr_public_files(res: ValidationResult, target_files: list[Path] | None = None) -> None:
    if target_files is not None:
        files = [p for p in target_files if p.exists() and p.is_file() and "neverejne" not in p.parts]
    else:
        files = []
        for folder in (ROOT / "data", ROOT / "docs"):
            if folder.exists():
                files.extend(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in (".js", ".json", ".md"))
        for html in sorted(ROOT.glob("*.html")):
            files.append(html)
        for js_name in ("app.js", "cluster_app.js"):
            p = ROOT / js_name
            if p.exists():
                files.append(p)

    hits = 0
    for fpath in sorted(set(files)):
        rel = fpath.relative_to(ROOT).as_posix()
        try:
            text = fpath.read_text(encoding="utf-8", errors="replace")
        except Exception as exc:
            res.err(f"{rel}: nelze přečíst ({exc})")
            continue

        for label, pat in GDPR_FORBIDDEN_PATTERNS:
            for m in pat.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                res.err(f"GDPR/Protective violation [{label}] in {rel}:{line_no} -> {m.group(0)!r}")
                hits += 1

        if fpath.suffix.lower() == ".html" and "neverejne/" in text:
            res.err(f"Public HTML {rel} odkazuje na neveřejnou složku 'neverejne/'")
            hits += 1

    if hits == 0:
        res.ok(f"GDPR & protective terms scan clean ({len(files)} public files)")


def validate_git_hygiene(res: ValidationResult) -> None:
    try:
        ig = subprocess.run(
            ["git", "check-ignore", "-q", "neverejne/"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if ig.returncode != 0:
            res.err(".gitignore neignoruje složku 'neverejne/'")
        else:
            res.ok(".gitignore správně ignoruje 'neverejne/'")
    except Exception as exc:
        res.err(f"git check-ignore selhal: {exc}")
        return

    for cmd_args, label in (
        (["git", "status", "--short"], "git status"),
        (["git", "ls-files"], "git ls-files"),
    ):
        proc = subprocess.run(cmd_args, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", check=True)
        for line in proc.stdout.splitlines():
            raw_path = line[3:].strip() if label == "git status" else line.strip()
            norm = raw_path.strip('"').replace("\\", "/")
            for pref in FORBIDDEN_GIT_PREFIXES:
                if norm.startswith(pref) or f"/{pref}" in norm:
                    res.err(f"Git hygiene violation ({label}): zakázaná cesta {norm!r}")

    res.ok("Git hygiene OK (žádné sledované ani neignorované soubory v pracovni/zdroje/vyrezy/Barinka/neverejne)")


def run_node_check(node_exe: str, res: ValidationResult) -> None:
    js_files = sorted(ROOT.glob("*.js")) + sorted((ROOT / "data").glob("*.js"))
    checked = 0
    for jf in js_files:
        proc = subprocess.run(
            [node_exe, "--check", str(jf)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        checked += 1
        if proc.returncode != 0:
            res.err(f"node --check selhal pro {jf.relative_to(ROOT).as_posix()}: {proc.stderr.strip()}")
    if checked:
        res.ok(f"node --check OK ({checked} JS files)")


def run_node_full_inspection(node_exe: str, res: ValidationResult) -> None:
    """Ověří JS moduly, deterministická ID, linkedCensusIds, cluster < 4 MB, 100% recordIds a Node vm smoke check."""
    cluster_js = ROOT / "data" / "cluster_dataset.js"
    cluster_ext_js = ROOT / "data" / "cluster_records_ext.js"
    if not cluster_js.exists():
        res.err("Chybí data/cluster_dataset.js")
        return
    size_mb = cluster_js.stat().st_size / (1024 * 1024)
    if size_mb >= 4.0:
        res.err(f"data/cluster_dataset.js má {size_mb:.2f} MB (limit je < 4.0 MB)")
    else:
        res.ok(f"data/cluster_dataset.js size OK ({size_mb:.2f} MB < 4.0 MB)")

    if not cluster_ext_js.exists():
        res.err("Chybí data/cluster_records_ext.js")
        return

    node_script = r"""
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = process.cwd();
const errors = [];
const info = {};

function makeElem(tag = 'div') {
  const classes = new Set();
  return {
    tagName: tag.toUpperCase(),
    id: '',
    value: '',
    innerHTML: '',
    textContent: '',
    dataset: {},
    style: {},
    classList: {
      add: (...c) => c.forEach(x => classes.add(x)),
      remove: (...c) => c.forEach(x => classes.delete(x)),
      toggle: (c, f) => { if (f === undefined) { classes.has(c) ? classes.delete(c) : classes.add(c); } else if (f) classes.add(c); else classes.delete(c); },
      contains: c => classes.has(c),
    },
    addEventListener: () => {},
    querySelectorAll: () => [],
    querySelector: () => null,
    appendChild: () => {},
    getContext: () => ({
      clearRect: () => {}, save: () => {}, restore: () => {}, translate: () => {}, scale: () => {},
      beginPath: () => {}, arc: () => {}, moveTo: () => {}, lineTo: () => {}, stroke: () => {}, fill: () => {},
      fillText: () => {}, measureText: () => ({ width: 20 }), fillRect: () => {}, strokeRect: () => {},
      setLineDash: () => {}, closePath: () => {}, quadraticCurveTo: () => {}
    }),
    getBoundingClientRect: () => ({ width: 800, height: 500, left: 0, top: 0 }),
  };
}

const elemCache = new Map();
function getEl(id) {
  if (!elemCache.has(id)) {
    const el = makeElem('div');
    el.id = id;
    elemCache.set(id, el);
  }
  return elemCache.get(id);
}

const lsStore = new Map();
const ctx = {
  console,
  setTimeout,
  clearTimeout,
  encodeURIComponent,
  decodeURIComponent,
  URLSearchParams,
  Map,
  Set,
  Math,
  Date,
  JSON,
  Array,
  Object,
  Number,
  String,
  Boolean,
  RegExp,
  Error,
  localStorage: {
    getItem: k => lsStore.has(k) ? lsStore.get(k) : null,
    setItem: (k, v) => lsStore.set(k, String(v)),
    removeItem: k => lsStore.delete(k),
  },
  navigator: { language: 'cs' },
  location: { search: '', hash: '', pathname: '/obyvatele.html' },
  document: {
    getElementById: getEl,
    querySelector: () => null,
    querySelectorAll: () => [],
    createElement: tag => makeElem(tag),
    body: makeElem('body'),
    addEventListener: () => {},
  },
  fetch: () => Promise.resolve({ ok: false }),
};
ctx.window = ctx;
ctx.window.location = ctx.location;
ctx.globalThis = ctx;
vm.createContext(ctx);

const dataFiles = [
  'data/i18n.js',
  'data/news.js',
  'data/guide.js',
  'data/story.js',
  'data/demography.js',
  'data/references.js',
  'data/boundaries.js',
  'data/houses.js',
  'data/people.js',
  'data/census_registry.js',
  'data/census_links.js',
  'data/parish_registers.js',
  'data/parish_registers_nove.js',
  'data/cluster_dataset.js',
  'data/cluster_records_ext.js',
];

for (const rel of dataFiles) {
  const full = path.join(root, rel);
  if (fs.existsSync(full)) {
    const code = fs.readFileSync(full, 'utf-8');
    vm.runInContext(code, ctx, { filename: rel });
  }
}

// 1. Verify housesData coverage
const houses = vm.runInContext('typeof housesData !== "undefined" ? housesData : []', ctx);
info.housesCount = houses.length;
const censusYearsInHouses = new Set();
let hasKronikyInHouses = false;
let hasPozemkoveInHouses = false;
for (const h of houses) {
  for (const c of (h.census || [])) censusYearsInHouses.add(Number(c.year));
  for (const t of (h.timeline || [])) {
    const src = `${t.source || ''} ${t.event || ''} ${t.owner || ''}`.toLowerCase();
    if (src.includes('kronik')) hasKronikyInHouses = true;
    if (src.includes('zámrsk') || src.includes('zamrsk') || src.includes('pozemkov')) hasPozemkoveInHouses = true;
  }
  for (const d of (h.documents || [])) {
    const src = `${d.source || ''} ${d.type || ''} ${d.title || ''}`.toLowerCase();
    if (src.includes('kronik')) hasKronikyInHouses = true;
    if (src.includes('zámrsk') || src.includes('zamrsk') || src.includes('pozemkov')) hasPozemkoveInHouses = true;
  }
}
for (const yr of [1869, 1880, 1890, 1900, 1921]) {
  if (!censusYearsInHouses.has(yr)) errors.push(`housesData neobsahuje sčítání roku ${yr}`);
}
if (!hasKronikyInHouses) errors.push('housesData neobsahuje integrované události kronik');
if (!hasPozemkoveInHouses) errors.push('housesData neobsahuje integrované záznamy pozemkových knih Zámrsk');

// 2. Verify censusRegistryData deterministic IDs & years & peopleData linkedCensusIds
const reg = vm.runInContext('typeof censusRegistryData !== "undefined" ? censusRegistryData : []', ctx);
info.registryCount = reg.length;
const regYears = new Set(reg.map(r => r.censusYear));
for (const yr of [1869, 1880, 1890, 1900, 1921]) {
  if (!regYears.has(yr)) errors.push(`censusRegistryData neobsahuje ročník ${yr}`);
}
const count1921 = reg.filter(r => r.censusYear === 1921).length;
if (count1921 !== 467) errors.push(`censusRegistryData 1921 count=${count1921}, expected 467`);
const idRe = /^cen_(\d+)_(cp\d+[a-z]?|cev\d+|kostel_sv_petra_a_pavla)_(\d+)$/;
const regById = new Map();
for (const r of reg) {
  if (regById.has(r.id)) errors.push(`Duplicitní ID v censusRegistryData: ${r.id}`);
  regById.set(r.id, r);
  const m = idRe.exec(r.id || '');
  if (!m) {
    errors.push(`Nedeterministické ID v censusRegistryData: ${r.id}`);
  } else {
    if (Number(m[1]) !== Number(r.censusYear) || m[2] !== r.houseId) {
      errors.push(`ID ${r.id} neodpovídá (${r.censusYear}, ${r.houseId})`);
    }
  }
  const loc = `${r.locality || ''}`;
  if (/deutsch\s+petersdorf|petrovičky|vernéřovice|547743|petříkovice|petrušov/i.test(loc)) {
    errors.push(`Homonym locality v censusRegistryData: ${r.id} -> ${loc}`);
  }
}

function normTok(s) {
  return (s || '').toString().toLowerCase().replace(/ß/g, 'ss').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}
const people = vm.runInContext('typeof peopleData !== "undefined" ? peopleData : []', ctx);
let linkedChecked = 0;
for (const p of people) {
  for (const cid of (p.linkedCensusIds || [])) {
    linkedChecked++;
    const rec = regById.get(cid);
    if (!rec) {
      errors.push(`Broken linkedCensusId v peopleData (${p.id}): ${cid}`);
      continue;
    }
    if (p.houseId && rec.houseId !== p.houseId) {
      errors.push(`linkedCensusId ${cid} (${p.id}) má houseId=${rec.houseId}, očekáváno ${p.houseId}`);
    }
    const pText = normTok(`${p.name} ${(p.aliases || []).join(' ')}`);
    const rToks = normTok(rec.fullName).split(/[^a-z]+/).filter(t => t.length >= 3);
    const matched = rToks.some(rt => pText.includes(rt.replace(/(ova|owa)$/, '')));
    if (!matched) {
      errors.push(`linkedCensusId ${cid} (${p.id}) selhalo ověření příjmení: ${rec.fullName} vs ${p.name}`);
    }
  }
}
info.linkedChecked = linkedChecked;

// 3. Verify parish_registers*.js
for (const varName of ['parishRegistersData', 'parishRegistersNoveData']) {
  const pr = vm.runInContext(`typeof ${varName} !== "undefined" ? ${varName} : null`, ctx);
  if (!pr) continue;
  for (const e of (pr.entries || [])) {
    if (e.epistemic === 'ocr-draft' && /^\[doc\]/i.test(e.transcription || '')) {
      errors.push(`${varName} záznam ${e.id} má epistemic='ocr-draft', ale transcription začíná [doc]`);
    }
    if (/deutsch\s+petersdorf|petrovičky|vernéřovice|547743|petříkovice|petrušov/i.test(`${e.locality || ''} ${e.village_tag || ''}`)) {
      errors.push(`${varName} záznam ${e.id} má vyloučené homonymum: ${e.locality} / ${e.village_tag}`);
    }
    if (e.record_type === 'N' && Number(e.year) > 1925) errors.push(`${varName} ${e.id}: N > 1925 (${e.year})`);
    if (e.record_type === 'O' && Number(e.year) > 1950) errors.push(`${varName} ${e.id}: O > 1950 (${e.year})`);
    if (e.record_type === 'Z' && Number(e.year) > 1995) errors.push(`${varName} ${e.id}: Z > 1995 (${e.year})`);
  }
  const docEntries = (pr.entries || []).filter(e => e.epistemic === 'doc');
  if ((pr.entries || []).length > 0 && docEntries.length === 0) {
    errors.push(`${varName} neobsahuje žádné záznamy s epistemic='doc'`);
  }
  const ocrArtifactRe = /a\s+zaps[aá]n\s+byt[ií]\s+[zž][aá]d[aá]|val[eé]\s+panstv[ií],?\s+okresn[ií]\s+ou[rř]ad|\bJodesart\b|\bdorf\s+N=|\bPferrkirche\b|\bPtarren\b|\[ocr-draft/i;
  for (const e of docEntries) {
    if (!e.scan) {
      errors.push(`${varName} [doc] záznam ${e.id} postrádá číslo snímku (scan)`);
    }
    const blob = `${e.subject || ''} ${e.father || ''} ${e.mother || ''} ${e.godparents_or_witnesses || ''} ${e.transcription || ''} ${e.notes || ''} ${e.village_tag || ''}`;
    if (ocrArtifactRe.test(blob)) {
      errors.push(`${varName} [doc] záznam ${e.id} obsahuje nevyčištěný OCR artefakt`);
    }
  }
}

// 4. Verify clusterDataset + clusterRecordsExt
const cd = vm.runInContext('typeof clusterDataset !== "undefined" ? clusterDataset : null', ctx);
const ext = vm.runInContext('typeof clusterRecordsExt !== "undefined" ? clusterRecordsExt : []', ctx);
if (!cd) {
  errors.push('clusterDataset není definován');
} else {
  const allClusterRecs = (cd.records || []).concat(ext || []);
  const recMap = new Map();
  for (const r of allClusterRecs) {
    recMap.set(r.id, r);
    if (r.epistemic === 'ocr-draft') {
      errors.push(`Cluster records obsahují zakázané epistemic='ocr-draft': ${r.id}`);
    }
    if (r.recordKind === 'pozemkova' || /^zamrsk_/i.test(r.id || '')) {
      errors.push(`Pozemkové knihy Zámrsk nesmí vstupovat do clusterDataset: ${r.id}`);
    }
  }
  const cdYears = new Set(allClusterRecs.filter(r => r.recordKind === 'census').map(r => Number(r.year)));
  for (const yr of [1869, 1880, 1890, 1900, 1921]) {
    if (!cdYears.has(yr)) errors.push(`clusterDataset neobsahuje sčítání roku ${yr}`);
  }
  let missingRecIds = 0;
  for (const cl of (cd.identityClusters || [])) {
    for (const rid of (cl.recordIds || [])) {
      if (!recMap.has(rid)) missingRecIds++;
    }
  }
  if (missingRecIds > 0) errors.push(`${missingRecIds} recordIds v identityClusters chybí v recordsById`);
  info.clusterRecords = recMap.size;
  info.clusters = (cd.identityClusters || []).length;
}

// 5. Node vm runtime smoke check: app.js + cluster_app.js
for (const appFile of ['app.js', 'cluster_app.js']) {
  const code = fs.readFileSync(path.join(root, appFile), 'utf-8');
  vm.runInContext(code, ctx, { filename: appFile });
}
try {
  vm.runInContext('initInhabitantsPage()', ctx);
  vm.runInContext('renderHouseDetailCard(housesData[0])', ctx);
  vm.runInContext('renderParishRegistersTable()', ctx);
  vm.runInContext('initClusterApp()', ctx);
  info.smokeOk = true;
} catch (err) {
  errors.push(`Node vm runtime smoke check selhal: ${err.name}: ${err.message}`);
}

console.log(JSON.stringify({ errors, info }));
process.exit(errors.length ? 1 : 0);
"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
        tf.write(node_script)
        tf_path = Path(tf.name)
    try:
        proc = subprocess.run(
            [node_exe, str(tf_path)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    finally:
        tf_path.unlink(missing_ok=True)

    raw_out = proc.stdout.strip().splitlines()
    if raw_out:
        try:
            payload = json.loads(raw_out[-1])
            for e in payload.get("errors", []):
                res.err(e)
            if proc.returncode == 0:
                info = payload.get("info", {})
                res.ok(
                    f"JS & Node vm smoke check OK (houses={info.get('housesCount')}, "
                    f"registry={info.get('registryCount')}, linked={info.get('linkedChecked')}, "
                    f"clusterRecords={info.get('clusterRecords')}, clusters={info.get('clusters')})"
                )
            return
        except Exception:
            pass

    if proc.returncode != 0:
        res.err(f"Node inspection script failed (exit {proc.returncode}): {proc.stderr.strip()} {proc.stdout.strip()}")


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def run_http_smoke_check(node_exe: str, res: ValidationResult) -> None:
    serve_js = ROOT / "serve.js"
    if not serve_js.exists():
        res.err("Chybí serve.js pro HTTP smoke check")
        return

    port = find_free_port()
    env = os.environ.copy()
    env["PORT"] = str(port)
    proc = subprocess.Popen(
        [node_exe, str(serve_js)],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        # Wait until server responds
        ready = False
        for _ in range(30):
            if proc.poll() is not None:
                break
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/index.html", timeout=1.5) as r:
                    if r.status == 200:
                        ready = True
                        break
            except Exception:
                time.sleep(0.15)
        if not ready:
            res.err(f"serve.js neodpověděl na portu {port}")
            return

        for page in PUBLIC_HTML_PAGES:
            url = f"http://127.0.0.1:{port}/{page}"
            try:
                with urllib.request.urlopen(url, timeout=3.0) as resp:
                    body = resp.read()
                    if resp.status != 200 or len(body) < 100:
                        res.err(f"HTTP {page}: status={resp.status}, len={len(body)}")
            except urllib.error.URLError as exc:
                res.err(f"HTTP GET {page} selhal: {exc}")
        res.ok(f"serve.js HTTP 200 OK na všech {len(PUBLIC_HTML_PAGES)} HTML stránkách")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


def validate_neverejne_full(res: ValidationResult) -> None:
    nev_data = ROOT / "neverejne" / "data"
    nev_web = ROOT / "neverejne" / "web"
    farni_prot = nev_data / "farni_kronika_protected.json"
    if not farni_prot.exists():
        res.err("Chybí neverejne/data/farni_kronika_protected.json")
    else:
        validate_kronika_file(farni_prot, res, is_protected=True)

    for mp in sorted(nev_data.glob("matriky_*_protected.json")):
        validate_matrika_file(mp, res, is_protected=True)

    idx_html = nev_web / "index.html"
    data_js = nev_web / "neverejne_data.js"
    if not idx_html.exists() or idx_html.stat().st_size == 0:
        res.err("Chybí nebo je prázdný neverejne/web/index.html")
    else:
        txt = idx_html.read_text(encoding="utf-8", errors="replace")
        if "neverejne_data.js" not in txt:
            res.err("neverejne/web/index.html nenačítá neverejne_data.js")
        if re.search(r"\bfetch\s*\(", txt):
            res.err("neverejne/web/index.html obsahuje fetch(), což selže pod file://")
    if not data_js.exists() or data_js.stat().st_size == 0:
        res.err("Chybí nebo je prázdný neverejne/web/neverejne_data.js")

    if idx_html.exists() and data_js.exists():
        res.ok("neverejne/web/ (file:// offline verze) OK")


def validate_stage2_files(res: ValidationResult, explicit_files: list[str] | None, require_all: bool) -> None:
    if explicit_files:
        for raw in explicit_files:
            p = (ROOT / raw).resolve() if not Path(raw).is_absolute() else Path(raw).resolve()
            if not p.exists():
                res.err(f"Soubor neexistuje: {raw}")
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel.startswith("data/matriky/"):
                validate_matrika_file(p, res, is_protected=False)
            elif rel.startswith("data/scitani/"):
                validate_scitani_file(p, res)
            elif rel.startswith("data/kroniky/"):
                validate_kronika_file(p, res, is_protected=False)
            elif rel.startswith("data/pozemkove/"):
                validate_pozemkove_file(p, res)
            elif rel.startswith("neverejne/data/") and "matriky_" in p.name:
                validate_matrika_file(p, res, is_protected=True)
            elif rel.startswith("neverejne/data/") and "farni_kronika" in p.name:
                validate_kronika_file(p, res, is_protected=True)
            elif rel.endswith(".md"):
                validate_gdpr_public_files(res, [p])
            else:
                res.warn(f"Neznámý typ souboru pro stage2 validaci: {rel}")
        validate_gdpr_public_files(
            res,
            [
                ((ROOT / f).resolve() if not Path(f).is_absolute() else Path(f).resolve())
                for f in explicit_files
            ],
        )
        return

    # 1. Matriky
    mat_dir = ROOT / "data" / "matriky"
    if require_all:
        for fname in EXPECTED_MATRIKY_FILES:
            fp = mat_dir / fname
            if not fp.exists():
                res.err(f"Chybí povinný soubor data/matriky/{fname}")
            else:
                validate_matrika_file(fp, res, is_protected=False)
    elif mat_dir.exists():
        for fp in sorted(mat_dir.glob("*.json")):
            validate_matrika_file(fp, res, is_protected=False)

    # 2. Scitani
    sci_dir = ROOT / "data" / "scitani"
    if require_all:
        for fname in EXPECTED_SCITANI_FILES:
            fp = sci_dir / fname
            if not fp.exists():
                res.err(f"Chybí povinný soubor data/scitani/{fname}")
            else:
                validate_scitani_file(fp, res)
    elif sci_dir.exists():
        for fp in sorted(sci_dir.glob("*.json")):
            validate_scitani_file(fp, res)

    # 3. Kroniky
    kro_dir = ROOT / "data" / "kroniky"
    if require_all:
        for fname in EXPECTED_KRONIKY_FILES:
            fp = kro_dir / fname
            if not fp.exists():
                res.err(f"Chybí povinný soubor data/kroniky/{fname}")
            else:
                validate_kronika_file(fp, res, is_protected=False)
    elif kro_dir.exists():
        for fp in sorted(kro_dir.glob("*.json")):
            validate_kronika_file(fp, res, is_protected=False)

    # 4. Pozemkove
    poz_dir = ROOT / "data" / "pozemkove"
    if require_all:
        for fname in EXPECTED_POZEMKOVE_FILES:
            fp = poz_dir / fname
            if not fp.exists():
                res.err(f"Chybí povinný soubor data/pozemkove/{fname}")
            else:
                validate_pozemkove_file(fp, res)
    elif poz_dir.exists():
        for fp in sorted(poz_dir.glob("*.json")):
            validate_pozemkove_file(fp, res)

    # 5. Protected neverejne/data JSONs if present during stage2
    if not require_all:
        nev_data = ROOT / "neverejne" / "data"
        if nev_data.exists():
            for fp in sorted(nev_data.glob("*.json")):
                if "matriky_" in fp.name:
                    validate_matrika_file(fp, res, is_protected=True)
                elif "farni_kronika" in fp.name:
                    validate_kronika_file(fp, res, is_protected=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validátor projektu České Petrovice")
    parser.add_argument(
        "--mode",
        choices=("full", "stage2"),
        default="full",
        help="Režim validace: 'stage2' (jednotlivé/dílčí dávky) nebo 'full' (kompletní integrace)",
    )
    parser.add_argument(
        "--files",
        nargs="*",
        help="Volitelný seznam konkrétních souborů k validaci (pro režim stage2)",
    )
    parser.add_argument(
        "--no-http",
        action="store_true",
        help="Přeskočí spuštění serve.js HTTP 200 testu v režimu full",
    )
    parser.add_argument(
        "--node",
        default=None,
        help="Cesta k node.exe",
    )
    args = parser.parse_args(argv)

    res = ValidationResult()
    node_exe = resolve_node_exe(args.node)

    validate_git_hygiene(res)

    if args.mode == "stage2":
        validate_stage2_files(res, args.files, require_all=False)
        if not args.files:
            # Scan stage2 dirs + docs/vytah_kroniky_nemecka_a_farni.md if modified?
            # Only scan newly produced Stage 2 public files unless full mode is requested
            stage2_files: list[Path] = []
            for sub in ("data/matriky", "data/scitani", "data/kroniky", "data/pozemkove"):
                d = ROOT / sub
                if d.exists():
                    stage2_files.extend(sorted(d.glob("*.json")))
            validate_gdpr_public_files(res, stage2_files)
    else:
        validate_stage2_files(res, None, require_all=True)
        validate_neverejne_full(res)
        validate_gdpr_public_files(res, None)

        for doc_rel in (
            "docs/vytah_kroniky_nemecka_a_farni.md",
            "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md",
        ):
            dp = ROOT / doc_rel
            if not dp.exists() or dp.stat().st_size == 0:
                res.err(f"Chybí nebo je prázdná studie {doc_rel}")

        run_node_check(node_exe, res)
        run_node_full_inspection(node_exe, res)
        if not args.no_http:
            run_http_smoke_check(node_exe, res)

    print(f"=== validate_project.py (mode={args.mode}) ===")
    for msg in res.passed:
        print(f"[PASS] {msg}")
    for msg in res.warnings:
        print(f"[WARN] {msg}")
    for msg in res.errors:
        print(f"[FAIL] {msg}", file=sys.stderr)

    print(
        f"Summary: {len(res.passed)} passed, {len(res.warnings)} warnings, {len(res.errors)} errors"
    )
    return 0 if res.is_success else 1


if __name__ == "__main__":
    raise SystemExit(main())
