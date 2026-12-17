#!/usr/bin/env python3
"""
Generátor datových JS modulů pro web České Petrovice (Böhmisch Petersdorf):
  1) data/houses.js      (const housesData = [...], 170 mapových objektů vč. 467 obyv. 1921)
  2) data/boundaries.js  (const villageBoundariesData = {...}, katastrální polygon, CENIA_POLY2, pohledy)
  3) data/references.js  (const referencesData = {...}, ČSN ISO 690 katalog, ke stažení, citace projektu)

Vstupy:
  - data/domy_1771_1921.json
  - data/archival_sources.json
  - pracovni/ruian_622702.json
  - pracovni/s1869_sampled.json
  - pracovni/s1910_complete.json
  - pracovni/s1921_slice_1.json
  - pracovni/s1921_slice_2.json
  - pracovni/s1921_slice_145_216.json
  - pracovni/s1921_prepis_217_286.md
  - Soudni pre/data/mza_nalezy.json
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent


def resolve_pracovni_dir() -> Path:
    """Vrátí složku pracovni/ (v běžném repu ROOT/pracovni, v git worktree z hlavního repa)."""
    local = ROOT / "pracovni"
    if local.exists():
        return local
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--git-common-dir"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        git_common = Path(res.stdout.strip())
        if not git_common.is_absolute():
            git_common = (ROOT / git_common).resolve()
        else:
            git_common = git_common.resolve()
        if git_common.name == ".git":
            candidate = git_common.parent / "pracovni"
            if candidate.exists():
                return candidate
            return candidate
    except Exception:
        pass
    return local
ARON_1921_URL = "https://aron.vychodoceskearchivy.cz/apu/f60944b0-189c-4af2-a4c9-705055a84f4e"
ARON_1910_PO_URL = "https://aron.vychodoceskearchivy.cz/apu/01a84c3a-5bb8-407e-965f-59ab75ff1a6e"
ARON_1910_PZ_URL = "https://aron.vychodoceskearchivy.cz/apu/0c1f8359-afa0-4db0-aa04-6ce26478596c"
ARON_1869_URL = "https://aron.vychodoceskearchivy.cz/apu/197cb94c-11c1-46db-958e-17538da057dc"
ARON_M23_1_URL = "https://aron.vychodoceskearchivy.cz/apu/1fe9c209-25bf-47d8-99b3-22adea3d960c"
ARON_M23_6334_URL = "https://aron.vychodoceskearchivy.cz/apu/1f59fa32-e5b6-45ae-9230-e48356a6ed6f"
ARON_M109_1_URL = "https://aron.vychodoceskearchivy.cz/apu/fd865aa0-64b3-40ab-b855-2d914eb6e360"
ARON_CIVIL_6376_URL = "https://aron.vychodoceskearchivy.cz/apu/a863ff07-39ab-4fa9-806d-3f803a35b72d"
ARON_CIVIL_8272_URL = "https://aron.vychodoceskearchivy.cz/apu/4ea680df-ad99-48b9-adbc-0a244f641f6d"
NPU_KOSTEL_URL = "https://www.pamatkovykatalog.cz/kostel-sv-petra-a-pavla-1000146326_0001"
MZA_ZDO_URL = "https://www.mza.cz/aron/apu/dcce1f8a-e89b-4a97-b5f0-8e4aebae219d"

# Ověřené optimalizované náhledy v assets/archives/ podle čp. / typu
ARCHIVE_SCANS_1921 = {
    1: ("assets/archives/scitani_1921_cp1_umlauf.jpg", "Sčítání 1921 – čp. 1 (Umlaufovi, sn. 1)"),
    7: ("assets/archives/scitani_1921_cp7_koth.jpg", "Sčítání 1921 – čp. 7 (Kothovi, sn. 13)"),
    21: ("assets/archives/scitani_1921_cp21_schroller.jpg", "Sčítání 1921 – čp. 21 (Schrollerovi, sn. 40)"),
    25: ("assets/archives/scitani_1921_cp25_fara.jpg", "Sčítání 1921 – čp. 25 (Fara, P. František Chládek, sn. 48)"),
    27: ("assets/archives/scitani_1921_cp27_skola.jpg", "Sčítání 1921 – čp. 27 (Německá škola, sn. 51–52)"),
    152: ("assets/archives/scitani_1921_cp152_mlyn.jpg", "Sčítání 1921 – čp. 152 (Scholzův vodní mlýn, sn. 269)"),
    156: ("assets/archives/scitani_1921_cp156_hostinec.jpg", "Sčítání 1921 – čp. 156 (Hostinec Pacha, sn. 277)"),
    160: ("assets/archives/scitani_1921_cp160_straz.jpg", "Sčítání 1921 – čp. 160 (Finanční stráž & učitel Gruber, sn. 285)"),
}

ARCHIVE_SCANS_1869 = {
    1: ("assets/archives/scitani_1869_cp1_umlauf.jpg", "Sčítání 1869 – čp. 1 (Umlaufovi, vložka křestní)"),
    25: ("assets/archives/scitani_1869_cp25_fara.jpg", "Sčítání 1869 – čp. 25 (Fara, P. Sabata, sn. 71)"),
    27: ("assets/archives/scitani_1869_cp27_skola.jpg", "Sčítání 1869 – čp. 27 (Obecná škola, sn. 75–76)"),
    152: ("assets/archives/scitani_1869_cp152_mlyn.jpg", "Sčítání 1869 – čp. 152 (Mlýn – prázdný po rozpisu, sn. 342)"),
}

PUBLIC_HOUSE_META = {
    1: ("Usedlost čp. 1 (Umlauf / Schroller)", "Usedlost / Starý grunt"),
    7: ("Usedlost čp. 7 (Kothovi)", "Usedlost / Rodinné stavení (vazba F. Bařinky 1938–1939)"),
    21: ("Usedlost čp. 21 (Schroller)", "Selský grunt"),
    25: ("Fara čp. 25", "Fara (římskokatolická)"),
    27: ("Bývalá obecná škola čp. 27", "Obecná škola (1869–1938)"),
    36: ("Státní kasárna finanční stráže čp. 36", "Státní kasárna finanční stráže"),
    40: ("Kostelníkova chalupa čp. 40 (st. čp. 25)", "Chalupa / Kostelník (1921 Gustav Hensel)"),
    67: ("Hostinec & obchod čp. 67 (Hensel)", "Hostinec & obchod (J. Hensel)"),
    83: ("Chalupa čp. 83 (Adlerovi – porodní asistentka)", "Chalupa (porodní asistentka F. Adlerová)"),
    145: ("Usedlost čp. 145 (Effenberger / Voksa)", "Usedlost (český starousedlík J. Voksa)"),
    152: ("Scholzův vodní mlýn čp. 152", "Vodní mlýn (na Orlici / potoce)"),
    156: ("Hostinec čp. 156 (Pacha)", "Hostinec & sál"),
    158: ("Bývalý obecní chudobinec čp. 158", "Obecní chudobinec (1921)"),
    160: ("Finanční stráž & menšinová škola čp. 160", "Celní / finanční stráž & menšinová škola (1920–1921)"),
}


def load_json(rel: str):
    norm_rel = rel.replace("\\", "/")
    if norm_rel.startswith("pracovni/"):
        path = resolve_pracovni_dir() / norm_rel[len("pracovni/"):]
    else:
        path = ROOT / rel
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def parse_birth_year(raw: str | None) -> int | None:
    if not raw:
        return None
    m = re.search(r"\b(1[789]\d{2})\b", str(raw))
    return int(m.group(1)) if m else None


def norm_nationality(val: str | None) -> str:
    if not val:
        return ""
    s = str(val).lower().strip()
    if "česk" in s or "čes." in s or "boehm" in s or s == "cs":
        return "česká"
    if "něm" in s or "deutsch" in s or s == "de":
        return "německá"
    return str(val).strip()


def infer_sex(name: str, rel: str, raw_sex: str = "") -> str:
    s = (raw_sex or "").lower().strip()
    if s.startswith("m"):
        return "M"
    if s.startswith("ž") or s.startswith("z") or s.startswith("f"):
        return "Ž"
    r = (rel or "").lower()
    if any(k in r for k in ["manželka", "dcera", "matka", "vnučka", "vdova", "majitelka", "babička", "sestra", "teta", "schovanka", "služebná", "družka", "švakrová"]):
        return "Ž"
    if any(k in r for k in ["syn", "manžel", "otec", "vnuk", "bratr", "strýc", "děd", "schovanec", "učedník", "pomocník"]):
        return "M"
    first_tok = (name or "").split()[0].lower() if name else ""
    if first_tok.endswith("ová") or first_tok.endswith("á"):
        return "Ž"
    return "M"


def parse_slice1_resident(text: str) -> dict:
    """Rozebere formát Slice 1: 'Příjmení Jméno (*datum, poměr, stav, ..., č. N)'."""
    s = text.strip()
    seq = None
    m_seq = re.search(r";\s*č\.\s*(\d+)\)?$", s)
    if m_seq:
        seq = int(m_seq.group(1))
    m_head = re.match(r"^([^\(]+?)\s*\((.*)\)\s*$", s)
    if not m_head:
        return {"name": s, "seq": seq}
    name = m_head.group(1).strip()
    inner = re.sub(r";\s*č\.\s*\d+\s*$", "", m_head.group(2)).strip()
    parts = [p.strip() for p in inner.split(",") if p.strip()]
    birth_date = ""
    rel = ""
    marital = ""
    nat = ""
    occ_parts = []
    notes_parts = []
    for i, p in enumerate(parts):
        pl = p.lower()
        if i == 0 and p.startswith("*"):
            birth_date = p.lstrip("*").strip()
        elif "v obci od" in pl or "návštěv" in pl or "roztrž" in pl or "částeč" in pl:
            notes_parts.append(p)
        elif pl in ("něm.", "něm", "německá", "němec", "čes.", "čes", "česká", "cizinec", "německá (cizinec)", "něm. (ciz.)"):
            nat = norm_nationality(p)
        elif "něm." in pl or "česká" in pl:
            if not nat:
                nat = norm_nationality(p)
            notes_parts.append(p)
        elif pl in ("svob.", "svobodný", "svobodná", "ženatý", "vdaná", "vdova", "vdovec", "ovdovělý", "ovdovělá", "rozvedený", "rozvedená"):
            marital = p
        elif i <= 2 and not rel and not any(k in pl for k in ["zemědělství", "tkalcov", "zedn", "hostin", "mlynář", "lesnictv", "truhlář", "obuv", "obchod"]):
            rel = p
        else:
            occ_parts.append(p)
    return {
        "name": name,
        "relation": rel,
        "sex": infer_sex(name, rel),
        "maritalStatus": marital,
        "birthDate": birth_date,
        "birthYear": parse_birth_year(birth_date),
        "birthPlace": "",
        "inVillageSince": "",
        "domovska": "",
        "nationality": nat,
        "religion": "římskokatolické",
        "literacy": "",
        "occupation": ", ".join(occ_parts),
        "employer": "",
        "occupation1914": "",
        "seq": seq,
        "notes": "; ".join(notes_parts) if notes_parts else "",
    }


def parse_slice2_resident(text: str) -> dict:
    """Rozebere formát Slice 2: '#98 Příjmení Jméno (poměr, rok/datum, něm., povolání);'."""
    s = re.sub(r"[;\.]+\s*$", "", text.strip())
    m = re.match(r"^#(\d+)\s+([^\(]+?)\s*\((.*)\)\s*$", s)
    if not m:
        return {"name": s}
    seq = int(m.group(1))
    name = m.group(2).strip()
    inner = m.group(3).strip()
    parts = [p.strip() for p in inner.split(",") if p.strip()]
    rel = ""
    marital = ""
    birth_date = ""
    birth_place = ""
    domovska = ""
    nat = ""
    occ_parts = []
    for p in parts:
        pl = p.lower()
        if not rel and not re.search(r"\b1[89]\d{2}\b", p) and pl not in ("něm.", "čes.", "německá", "česká"):
            rel = p
        elif re.search(r"^(?:\d{1,2}\.(?:/\d{1,2}\.)?\d{1,2}\.|(?:\d{1,2}\.\s*\d{1,2}\.\s*)?)1[789]\d{2}$", p) or re.match(r"^\d+\.\s*(?:[a-záčďéěíňóřšťúůýž]+\s+)?1[789]\d{2}$", pl):
            birth_date = p
        elif pl in ("svob.", "svobodný", "svobodná", "ženatý", "vdaná", "vdova", "vdovec", "ovdovělý", "ovdovělá"):
            marital = p
        elif "dom./státní" in pl or "dom." in pl:
            domovska = re.sub(r"^dom\.(?:/státní\s+příslušnost)?\s*", "", p, flags=re.I).strip()
        elif "mateřský jazyk" in pl or pl in ("něm.", "něm", "čes.", "čes", "německá", "česká"):
            nat = norm_nationality(p.replace("mateřský jazyk", "").strip())
        elif any(k in pl for k in ["německo", "čechy", "morava", "rothfloss", "králíky", "žamberk", "mezilesí"]) and not any(k in pl for k in ["dělník", "tkadl", "zedn", "hostin", "mlyn"]):
            birth_place = p
        else:
            occ_parts.append(p)
    return {
        "name": name,
        "relation": rel,
        "sex": infer_sex(name, rel),
        "maritalStatus": marital,
        "birthDate": birth_date,
        "birthYear": parse_birth_year(birth_date),
        "birthPlace": birth_place,
        "inVillageSince": "",
        "domovska": domovska,
        "nationality": nat,
        "religion": "římskokatolické",
        "literacy": "",
        "occupation": ", ".join(occ_parts),
        "employer": "",
        "occupation1914": "",
        "seq": seq,
        "notes": "",
    }


def parse_slice3_person(p: dict, sheet_owner: str = "") -> dict:
    """Převede položku z s1921_slice_145_216.json."""
    full = f"{p.get('prijmeni_2') or ''} {p.get('jmeno_3') or ''}".strip()
    dob = (p.get("datum_narozeni_7") or "").strip()
    bp = ", ".join(x for x in [p.get("rodiciste_obec_8a"), p.get("rodiciste_okres_8b"), p.get("rodiciste_zeme_8c")] if x and x != "-")
    hp = ", ".join(x for x in [p.get("domovska_obec_10a"), p.get("domovska_okres_10b"), p.get("domovska_zeme_10c")] if x and x != "-")
    occ_main = (p.get("povolani_1921_14") or "").strip()
    pos_main = (p.get("postaveni_1921_15") or "").strip()
    occ = " – ".join(x for x in [occ_main, pos_main] if x and x not in ("-", '"'))
    emp = (p.get("zavod_1921_16") or "").strip()
    if emp in ("-", '"'):
        emp = ""
    occ14 = " / ".join(x for x in [p.get("povolani_1914_18"), p.get("postaveni_1914_19")] if x and x not in ("-", '"'))
    rel = (p.get("pomer_k_majiteli_4") or "").strip()
    byt = (p.get("cislo_bytu_1a") or "").strip()
    if byt:
        rel = f"Byt {byt}: {rel}" if rel else f"Byt {byt}"
    return {
        "name": full,
        "relation": rel,
        "sex": infer_sex(full, rel, p.get("pohlavi_5") or ""),
        "maritalStatus": (p.get("rodinny_stav_6") or "").strip(),
        "birthDate": dob,
        "birthYear": parse_birth_year(dob),
        "birthPlace": bp,
        "inVillageSince": (p.get("v_obci_od_9") or "").strip(),
        "domovska": hp,
        "nationality": norm_nationality(p.get("narodnost_11")),
        "religion": (p.get("vyznani_12") or "").strip(),
        "literacy": (p.get("znalost_cteni_a_psani_13") or "").strip(),
        "occupation": occ,
        "employer": emp,
        "occupation1914": occ14,
        "seq": p.get("poznamka_poradove_cislo_20"),
        "notes": (p.get("kriticka_poznamka") or p.get("poznamka_text_20") or "").strip(),
    }


def parse_slice4_markdown() -> dict[int, dict]:
    """Parsuje všech 35 archů (čp. 120–160) a všech 133 osob (#335–#467) z pracovni/s1921_prepis_217_286.md."""
    md_path = resolve_pracovni_dir() / "s1921_prepis_217_286.md"
    lines = md_path.read_text(encoding="utf-8").splitlines()

    sheets: dict[int, dict] = {}
    cur_cp: int | None = None
    cur_byt: str = ""
    last_bp: str = ""
    last_dom: str = ""
    last_relig: str = ""

    for ln in lines[73:]:
        m_h = re.match(r"^###\s+čp\.\s+(\d+)\s+\((.*?)\)(.*)$", ln)
        if m_h:
            cur_cp = int(m_h.group(1))
            meta_txt = m_h.group(2)
            tail_txt = m_h.group(3).strip(" —-")
            m_sn = re.search(r"sn\.\s*(\d+)", meta_txt)
            scan_order = int(m_sn.group(1)) if m_sn else None
            sheets[cur_cp] = {
                "cp": cur_cp,
                "scan_order": scan_order,
                "meta_raw": meta_txt,
                "subtitle": tail_txt,
                "house_owner": "",
                "households_count": 1,
                "inhabitants": [],
                "summary_note": "",
            }
            cur_byt = ""
            last_bp = ""
            last_dom = ""
            last_relig = ""
            continue

        if cur_cp is None:
            continue

        m_own = re.match(r"^-\s+\*\*Majitel domu:\*\*\s*`([^`]*)`(.*)$", ln)
        if m_own:
            sheets[cur_cp]["house_owner"] = m_own.group(1).strip()
            sheets[cur_cp]["summary_note"] = m_own.group(2).strip(" |.")
            m_hh = re.search(r"ve\s+(\d+)\s+bytech|v\s+(\d+)\s+bytech", m_own.group(2))
            if m_hh:
                sheets[cur_cp]["households_count"] = int(m_hh.group(1) or m_hh.group(2))
            continue

        m_byt = re.match(r"^-\s+\*\*Byt\s+(\d+)[^:]*:\*\*", ln)
        if m_byt:
            cur_byt = f"Byt {m_byt.group(1)}"
            continue

        m_p = re.match(r"^\s*\d+\.\s+(.*)$", ln)
        if m_p:
            body = m_p.group(1).strip()
            # Oddělí jméno před ' — '
            if " — " in body:
                name_part, rest = body.split(" — ", 1)
            else:
                name_part, rest = body, ""

            # Očistí poznámky *(sn. 234, ř. 9)*, *(Byt 1)*, *(sic)*, **tučné**
            clean_name = re.sub(r"\*\([^)]+\)\*", "", name_part)
            clean_name = re.sub(r"\*\*|\*", "", clean_name)
            clean_name = re.sub(r"\s+", " ", clean_name).strip()

            # Rozdělí středníky
            segs = [x.strip() for x in rest.split(";") if x.strip()]
            rel = re.sub(r"`|\*[^*]+\*", "", segs[0]).strip() if len(segs) > 0 else ""
            if cur_byt and cur_byt.lower() not in rel.lower():
                rel = f"{cur_byt}: {rel}" if rel else cur_byt
            m_bnote = re.search(r"\*\((Byt\s+\d+)\)\*", name_part)
            if m_bnote and m_bnote.group(1).lower() not in rel.lower():
                rel = f"{m_bnote.group(1)}: {rel}" if rel else m_bnote.group(1)

            raw_sex = ""
            marital = ""
            dob = ""
            bp = ""
            in_since = ""
            dom = ""
            nat = ""
            relig = ""
            lit = ""
            occ = ""
            emp = ""
            occ14 = ""
            seq = None

            m_seq = re.search(r"pozn\.\s*`[^`]*?\b(\d+)\s*`", rest)
            if m_seq:
                seq = int(m_seq.group(1))

            for seg in segs[1:]:
                sl = seg.lower()
                if seg.startswith("M") or seg.startswith("Ž"):
                    raw_sex = seg[0]
                elif any(sl.startswith(k) for k in ("svob", "ženat", "vdan", "ovdov", "rozved", "vdov")):
                    marital = seg.split("*")[0].strip()
                elif sl.startswith("nar."):
                    ticks = re.findall(r"`([^`]+)`", seg)
                    if ticks:
                        dob = ticks[0].strip()
                    if len(ticks) >= 2:
                        bp_raw = ticks[1].strip()
                        bp = last_bp if bp_raw == '"' else bp_raw
                        if bp:
                            last_bp = bp
                elif sl.startswith("v obci"):
                    m_t = re.search(r"`([^`]+)`", seg)
                    if m_t:
                        in_since = m_t.group(1).strip()
                elif sl.startswith("dom."):
                    m_t = re.search(r"`([^`]+)`", seg)
                    if m_t:
                        dom_raw = m_t.group(1).strip()
                        dom = last_dom if dom_raw == '"' else dom_raw
                        if dom:
                            last_dom = dom
                elif "německá" in sl or "česká" in sl or "polská" in sl or "maďarská" in sl:
                    if not nat and ("`německá`" in sl or "`česká`" in sl or seg.startswith("`")):
                        m_t = re.search(r"`([^`]+)`", seg)
                        if m_t:
                            nat = norm_nationality(m_t.group(1))
                elif "katol" in sl or "evang" in sl or "bez vyznání" in sl or "vyzn" in sl:
                    m_t = re.search(r"`([^`]+)`", seg)
                    if m_t:
                        r_raw = m_t.group(1).strip()
                        relig = "římskokatolické" if "katol" in r_raw.lower() else r_raw
                        last_relig = relig
                elif seg == '`"`' or seg.startswith('`"` ('):
                    if not relig and last_relig:
                        relig = last_relig
                    elif not lit:
                        lit = "čísti i psáti"
                elif "čísti" in sl or seg.strip("` ") in ("(3)", "(15)", "(16)", "čísti i psáti", "čísti a psáti"):
                    lit = seg.strip("` ")
                elif sl.startswith("1914:"):
                    ticks = re.findall(r"`([^`]+)`", seg)
                    occ14 = " / ".join(t for t in ticks if t not in ('"', "-", "–"))
                elif sl.startswith("pozn."):
                    continue
                elif "/" in seg and not sl.startswith("nar."):
                    ticks = re.findall(r"`([^`]+)`", seg)
                    if ticks:
                        p_occ = ticks[0].strip()
                        p_pos = ticks[1].strip() if len(ticks) > 1 else ""
                        p_emp = ticks[2].strip() if len(ticks) > 2 else ""
                        if p_occ not in ('"', "-", "–"):
                            occ = p_occ + (f" ({p_pos})" if p_pos and p_pos not in ('"', "-", "–") else "")
                        elif p_pos and p_pos not in ('"', "-", "–"):
                            occ = p_pos
                        if p_emp and p_emp not in ('"', "-", "–"):
                            emp = p_emp

            sheets[cur_cp]["inhabitants"].append({
                "name": clean_name,
                "relation": rel,
                "sex": infer_sex(clean_name, rel, raw_sex),
                "maritalStatus": marital,
                "birthDate": dob,
                "birthYear": parse_birth_year(dob),
                "birthPlace": bp,
                "inVillageSince": in_since,
                "domovska": dom,
                "nationality": nat,
                "religion": relig or last_relig or "římskokatolické",
                "literacy": lit,
                "occupation": occ,
                "employer": emp,
                "occupation1914": occ14,
                "seq": seq,
                "notes": "",
            })

    return sheets


def load_all_1921_sheets() -> dict[int, dict]:
    """Načte a sloučí všechny 4 disjunktní úseky sčítání 1921 a ověří součet 467 osob / 143 archů."""
    by_cp: dict[int, dict] = {}

    # Úsek 1: čp. 1–38 (pracovni/s1921_slice_1.json)
    s1 = load_json("pracovni/s1921_slice_1.json")
    for sh in s1:
        cp = int(sh["cp"])
        inh = [parse_slice1_resident(r) for r in (sh.get("residents_summary") or [])]
        by_cp[cp] = {
            "cp": cp,
            "scan_order": sh.get("scan_order"),
            "house_owner": sh.get("house_owner") or "",
            "inhabited": bool(sh.get("inhabited")),
            "households_count": sh.get("households_count") or (1 if inh else 0),
            "inhabitants": inh,
            "notes": sh.get("notes") or "",
        }

    # Úsek 2: čp. 39–76 (pracovni/s1921_slice_2.json, vč. sn. 114 čp. 61 a sn. 141 čp. 45)
    s2 = load_json("pracovni/s1921_slice_2.json")
    for sc in s2["scans"]:
        if sc.get("sheet_type") == "back_blank":
            continue
        cp = int(sc["cp"])
        txt = (sc.get("residents_summary") or "").strip()
        inh_new = []
        if txt:
            for part in re.split(r"(?=#\d+\s)", txt):
                part = part.strip()
                if part.startswith("#"):
                    inh_new.append(parse_slice2_resident(part))
        if cp not in by_cp:
            by_cp[cp] = {
                "cp": cp,
                "scan_order": sc.get("scan_order"),
                "house_owner": sc.get("house_owner") or "",
                "inhabited": bool(sc.get("inhabited")),
                "households_count": sc.get("households_count") or (1 if inh_new else 0),
                "inhabitants": inh_new,
                "notes": sc.get("notes") or "",
            }
        else:
            # Rubová strana pokračování (např. čp. 61 sn. 114)
            by_cp[cp]["inhabitants"].extend(inh_new)
            if sc.get("notes"):
                by_cp[cp]["notes"] = (by_cp[cp]["notes"] + " " + sc["notes"]).strip()

    # Úsek 3: čp. 77–119 (pracovni/s1921_slice_145_216.json)
    s3 = load_json("pracovni/s1921_slice_145_216.json")
    for sh in s3["sheets"]:
        cp = int(sh["cislo_orientacni_cp"])
        owner = sh.get("majitel_domu") or ""
        persons = sh.get("persons") or []
        inh = [parse_slice3_person(p, owner) for p in persons]
        byt_nums = set(str(p.get("cislo_bytu_1a") or "1").strip() or "1" for p in persons)
        by_cp[cp] = {
            "cp": cp,
            "scan_order": sh.get("scan_front"),
            "house_owner": owner,
            "inhabited": len(inh) > 0,
            "households_count": len(byt_nums) if inh else 0,
            "inhabitants": inh,
            "notes": (sh.get("house_note") or sh.get("hlavicka_poznamka") or "").strip(),
        }

    # Úsek 4: čp. 120–160 (pracovni/s1921_prepis_217_286.md)
    s4 = parse_slice4_markdown()
    for cp, sh in s4.items():
        by_cp[cp] = {
            "cp": cp,
            "scan_order": sh.get("scan_order"),
            "house_owner": sh.get("house_owner") or "",
            "inhabited": len(sh["inhabitants"]) > 0,
            "households_count": sh.get("households_count") or (1 if sh["inhabitants"] else 0),
            "inhabitants": sh["inhabitants"],
            "notes": (sh.get("subtitle") + (" | " + sh["summary_note"] if sh.get("summary_note") else "")).strip(" |"),
        }

    total_sheets = len(by_cp)
    total_inh = sum(len(v["inhabitants"]) for v in by_cp.values())
    assert total_sheets == 143, f"Očekáváno 143 archů 1921, zjištěno {total_sheets}"
    assert total_inh == 467, f"Očekáváno 467 obyvatel 1921, zjištěno {total_inh}"
    print(f"OK 1921 sčítání: {total_sheets} archů, {total_inh} obyvatel (97 + 119 + 118 + 133)")
    return by_cp


def parse_1869_resident(raw: str) -> dict:
    """Převede položku z pracovni/s1869_sampled.json do čitelného záznamu obyvatele."""
    s = raw.strip()
    m_star = re.search(r"\(\*(?:ca\.\s*)?(\d{4})([^)]*)\)", s)
    byear = int(m_star.group(1)) if m_star else None
    name_part = s.split("(")[0].strip().rstrip(",")
    # Zachová poctivé čtení i u zakrytých archů bez vymýšlení jmen
    occ = ""
    rel = "Obyvatel (vzorek 1869)"
    if ":" in s and not s.startswith("Sabata") and ("řádky zakryty" in s.lower() or "zakryt" in s.lower() or "strana" in s.lower()):
        occ = s
    elif m_star:
        tail = [x.strip() for x in m_star.group(2).split(",") if x.strip()]
        if tail:
            occ = ", ".join(tail)
    elif ":" in name_part:
        name_part, occ = [x.strip() for x in name_part.split(":", 1)]
    return {
        "name": name_part or "Záznam 1869",
        "relation": rel,
        "sex": infer_sex(name_part, occ),
        "maritalStatus": "",
        "birthDate": str(byear) if byear else "",
        "birthYear": byear,
        "birthPlace": "",
        "inVillageSince": "",
        "domovska": "",
        "nationality": "",
        "religion": "římskokatolické",
        "literacy": "",
        "occupation": occ or s,
        "employer": "",
        "occupation1914": "",
        "notes": "Výběrový přepis ze sčítání lidu 1869 (SOkA Ústí nad Orlicí / ARON SOA HK)",
    }


def classify_sector(lat: float, lon: float) -> str:
    if lat >= 50.1255 or lon >= 16.615:
        return "Hřeben / Adam & hranice"
    if lon < 16.5935:
        return "Západní díl (k Mladkovu)"
    if 16.5935 <= lon <= 16.5975 and 50.1205 <= lat <= 50.1245:
        return "Jádro u kostela a fary"
    if lon <= 16.605:
        return "Střední díl"
    return "Východní díl (k Čiháku)"


def compute_approx_coords(cp: int, ruian_by_cp: dict[int, tuple[float, float]]) -> tuple[float, float]:
    """Interpoluje orientační souřadnici pro zaniklá čp. mezi nejbližšími dochovanými sousedními čp."""
    existing_cps = sorted(ruian_by_cp.keys())
    lowers = [c for c in existing_cps if c < cp]
    uppers = [c for c in existing_cps if c > cp]
    if lowers and uppers:
        c1, c2 = lowers[-1], uppers[0]
        t = (cp - c1) / (c2 - c1)
        lat1, lon1 = ruian_by_cp[c1]
        lat2, lon2 = ruian_by_cp[c2]
        lat = lat1 + t * (lat2 - lat1)
        lon = lon1 + t * (lon2 - lon1)
    elif uppers:
        lat, lon = ruian_by_cp[uppers[0]]
    else:
        lat, lon = ruian_by_cp[lowers[-1]]
    # Jemný deterministický rozestup (~16 m), aby se značky zaniklých domů nepřekrývaly
    angle = ((cp * 137.5) % 360) * math.pi / 180.0
    lat += 0.00014 * math.sin(angle)
    lon += 0.00022 * math.cos(angle)
    return (round(lat, 6), round(lon, 6))


def fit_poly2_3857_to_5514(ruian_buildings: list[dict]) -> dict:
    """Načte všechny body (lat, lon) <-> (sjtsk_x, sjtsk_y) a spočítá 2. řád polynomu metodou nejmenších čtverců."""
    R = 6378137.0
    pts = []
    for b in ruian_buildings:
        lat, lon = b.get("lat"), b.get("lon")
        sx_t, sy_t = b.get("sjtsk_x"), b.get("sjtsk_y")
        if lat and lon and sx_t and sy_t:
            mx = R * math.radians(lon)
            my = R * math.log(math.tan(math.pi / 4.0 + math.radians(lat) / 2.0))
            pts.append((mx, my, sx_t, sy_t))

    n = len(pts)
    assert n >= 20, f"Příliš málo bodů pro CENIA_POLY2: {n}"
    cx = sum(p[0] for p in pts) / n
    cy = sum(p[1] for p in pts) / n
    sx = math.sqrt(sum((p[0] - cx) ** 2 for p in pts) / n)
    sy = math.sqrt(sum((p[1] - cy) ** 2 for p in pts) / n)

    A_rows = []
    bx_vec = []
    by_vec = []
    for mx, my, tx, ty in pts:
        u = (mx - cx) / sx
        v = (my - cy) / sy
        A_rows.append([1.0, u, v, u * u, u * v, v * v])
        bx_vec.append(tx)
        by_vec.append(ty)

    def solve_lsq(A, b):
        m = 6
        ATA = [[sum(A[k][i] * A[k][j] for k in range(len(A))) for j in range(m)] for i in range(m)]
        ATb = [sum(A[k][i] * b[k] for k in range(len(A))) for i in range(m)]
        aug = [ATA[i] + [ATb[i]] for i in range(m)]
        for col in range(m):
            piv = max(range(col, m), key=lambda r: abs(aug[r][col]))
            aug[col], aug[piv] = aug[piv], aug[col]
            div = aug[col][col]
            for j in range(col, m + 1):
                aug[col][j] /= div
            for r in range(m):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    for j in range(col, m + 1):
                        aug[r][j] -= fac * aug[col][j]
        return [aug[i][m] for i in range(m)]

    kx = solve_lsq(A_rows, bx_vec)
    ky = solve_lsq(A_rows, by_vec)

    sq_err = 0.0
    for row, tx, ty in zip(A_rows, bx_vec, by_vec):
        px = sum(kx[i] * row[i] for i in range(6))
        py = sum(ky[i] * row[i] for i in range(6))
        sq_err += (px - tx) ** 2 + (py - ty) ** 2
    rmse = math.sqrt(sq_err / n)
    assert rmse < 0.1, f"CENIA_POLY2 RMSE {rmse:.4f} m překračuje limit 0.1 m"
    print(f"OK CENIA_POLY2 z {n} bodů RÚIAN: RMSE = {rmse:.4f} m")
    return {
        "cx": round(cx, 6),
        "cy": round(cy, 6),
        "sx": round(sx, 6),
        "sy": round(sy, 6),
        "kx": [round(v, 8) for v in kx],
        "ky": [round(v, 8) for v in ky],
        "rmseM": round(rmse, 4),
        "pointCount": n,
    }


def fetch_ruian_boundary_and_church() -> tuple[list[list[float]], bool, tuple[float, float]]:
    """Pokusí se načíst hranici k. ú. 622702 a kostel st. p. 57 z ČÚZK RÚIAN s krátkým timeoutem."""
    ku_rings = []
    church_coords = (50.12256, 16.59488)
    is_approx = True

    try:
        q = urllib.parse.urlencode({"where": "kod=622702", "outFields": "kod,nazev", "f": "geojson", "outSR": "4326"})
        url = f"https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/Vyhledavaci_sluzba_na_data_RUIAN/MapServer/7/query?{q}"
        req = urllib.request.Request(url, headers={"User-Agent": "CeskePetroviceWeb/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            gj = json.loads(resp.read().decode("utf-8"))
        feats = gj.get("features") or []
        if feats:
            geom = feats[0]["geometry"]
            coords = geom["coordinates"]
            if geom["type"] == "Polygon":
                for ring in coords:
                    ku_rings.append([[round(pt[1], 6), round(pt[0], 6)] for pt in ring])
                is_approx = False
            elif geom["type"] == "MultiPolygon":
                for poly in coords:
                    for ring in poly:
                        ku_rings.append([[round(pt[1], 6), round(pt[0], 6)] for pt in ring])
                is_approx = False
            print(f"OK Živá hranice k.ú. 622702 z ČÚZK ({len(ku_rings)} prstence)")
    except Exception as ex:
        print(f"INFO Živá hranice k.ú. 622702 nedostupná ({ex}) -> použit záložní polygon z ruian_622702.json")

    try:
        q0 = urllib.parse.urlencode({"where": "katastralniuzemi=622702 AND cisloparcely='57'", "outFields": "cisloparcely,vymeraparcely", "f": "geojson", "outSR": "4326"})
        url0 = f"https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/Vyhledavaci_sluzba_na_data_RUIAN/MapServer/0/query?{q0}"
        req0 = urllib.request.Request(url0, headers={"User-Agent": "CeskePetroviceWeb/1.0"})
        with urllib.request.urlopen(req0, timeout=8) as resp0:
            gj0 = json.loads(resp0.read().decode("utf-8"))
        feats0 = gj0.get("features") or []
        if feats0 and feats0[0].get("geometry"):
            ring0 = feats0[0]["geometry"]["coordinates"][0]
            if isinstance(ring0[0][0], list):
                ring0 = ring0[0]
            lat_c = sum(p[1] for p in ring0) / len(ring0)
            lon_c = sum(p[0] for p in ring0) / len(ring0)
            church_coords = (round(lat_c, 6), round(lon_c, 6))
            print(f"OK Živá parcela kostela st. p. 57: {church_coords}")
    except Exception:
        pass

    return ku_rings, is_approx, church_coords


def convex_hull_wgs84(points: list[tuple[float, float]]) -> list[list[float]]:
    """Jednoduchá konvexní obálka v (lat, lon) s mírným okrajem jako čistý fallback."""
    pts = sorted(set(points))
    if len(pts) < 3:
        return [[p[0], p[1]] for p in pts]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    c_lat = sum(p[0] for p in hull) / len(hull)
    c_lon = sum(p[1] for p in hull) / len(hull)
    padded = []
    for lat, lon in hull:
        padded.append([round(c_lat + 1.12 * (lat - c_lat), 6), round(c_lon + 1.12 * (lon - c_lon), 6)])
    padded.append(padded[0])
    return padded


def build_houses(c21_by_cp: dict[int, dict], church_coords: tuple[float, float]) -> list[dict]:
    domy = load_json("data/domy_1771_1921.json")
    s69_sampled = load_json("pracovni/s1869_sampled.json")["houses"]
    s10 = load_json("pracovni/s1910_complete.json")
    ruian_raw = load_json("pracovni/ruian_622702.json")

    # Načtení sloučených sčítání 1869–1900 (data/scitani/*.json)
    scitani_by_year: dict[int, dict[str, dict]] = {}
    scitani_meta_by_year: dict[int, dict] = {}
    CENSUS_META = {
        1869: ("31. 12. 1869", "SOkA Ústí nad Orlicí (OÚ Žamberk)", ARON_1869_URL),
        1880: ("31. 12. 1880", "SOkA Ústí nad Orlicí (OÚ Žamberk)", "https://aron.vychodoceskearchivy.cz/apu/2160547c-5880-4444-b4ea-66af44ece0b7"),
        1890: ("31. 12. 1890", "SOkA Ústí nad Orlicí (OÚ Žamberk)", "https://aron.vychodoceskearchivy.cz/apu/d1817bb5-927a-42ec-b38e-ca5b7509cc5b"),
        1900: ("31. 12. 1900", "SOkA Ústí nad Orlicí (OÚ Žamberk)", "https://aron.vychodoceskearchivy.cz/apu/649d7dba-1d81-4216-8ba3-f6d8e298c8f9"),
    }
    for yr in (1869, 1880, 1890, 1900):
        scitani_by_year[yr] = {}
        for p in sorted((ROOT / "data" / "scitani").glob(f"{yr}_*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            scitani_meta_by_year.setdefault(yr, d.get("permalink") or CENSUS_META[yr][2])
            for k, h in (d.get("houses") or {}).items():
                hc = dict(h)
                hc["_permalink"] = d.get("permalink") or CENSUS_META[yr][2]
                scitani_by_year[yr][str(k)] = hc

    # Načtení událostí z kronik (data/kroniky/*.json)
    kronika_by_cp: dict[int, list[dict]] = {}
    for kp, klabel in (
        ("data/kroniky/nemecka_kronika.json", "Německá obecní pamětní kniha"),
        ("data/kroniky/farni_kronika_public.json", "Farní kronika České Petrovice"),
    ):
        kpath = ROOT / kp
        if kpath.exists():
            kd = json.loads(kpath.read_text(encoding="utf-8"))
            for ev in (kd.get("house_events") or []):
                m_cp = re.match(r"^(?:cp)?(\d+)$", str(ev.get("cp") or "").strip(), re.I)
                if m_cp:
                    ev_c = dict(ev)
                    ev_c["_source_label"] = klabel
                    kronika_by_cp.setdefault(int(m_cp.group(1)), []).append(ev_c)

    # Načtení zmapovaných transakcí z pozemkových knih Zámrsk (data/pozemkove/zamrsk_p*.json)
    zamrsk_by_cp: dict[int, list[dict]] = {}
    for zp in sorted((ROOT / "data" / "pozemkove").glob("zamrsk_p*.json")):
        zd = json.loads(zp.read_text(encoding="utf-8"))
        part_name = (zd.get("meta") or {}).get("part") or zp.stem
        for tx in (zd.get("transactions") or []):
            mcp = str(tx.get("mapped_cp") or "").strip()
            if not mcp:
                continue
            m_cp = re.match(r"^(?:cp)?(\d+)$", mcp, re.I)
            if m_cp:
                tx_c = dict(tx)
                tx_c["_part"] = part_name
                zamrsk_by_cp.setdefault(int(m_cp.group(1)), []).append(tx_c)

    def compact_inh(inh: dict) -> dict:
        out = {"name": inh.get("name") or ""}
        for k, v in inh.items():
            if k == "name":
                continue
            if v is None or v == "" or v == []:
                continue
            out[k] = v
        return out

    s10_po_by_cp = {str(r["cp"]): r for r in s10["population"]["rows"]}
    s10_pz_by_cp = {str(r["cp"]): r for r in s10["livestock"]["rows"]}
    s10_hilf_by_cp = {str(r["cp"]): r for r in s10["hilfsausweis"]["rows"]}

    ruian_by_cp: dict[int, tuple[float, float]] = {}
    for b in ruian_raw["buildings"]:
        if b.get("typ_kod") == 1 and str(b.get("cislodomovni") or "").isdigit():
            cnum = int(b["cislodomovni"])
            if 1 <= cnum <= 160 and b.get("lat") and b.get("lon"):
                ruian_by_cp[cnum] = (b["lat"], b["lon"])

    houses_out: list[dict] = []

    for rec in domy["houses"]:
        cp = int(rec["cp"])
        r_cur = rec.get("ruian_current") or {}
        exists_2026 = bool(r_cur.get("exists_2026") and r_cur.get("lat") and r_cur.get("lon"))

        if exists_2026:
            lat, lon = float(r_cur["lat"]), float(r_cur["lon"])
            precision = "ruian_verified"
            parcel_txt = r_cur.get("parcela_cislo") or ""
            area_m2 = r_cur.get("zastavena_plocha_m2")
            loc_source = f"ČÚZK RÚIAN (SO {r_cur.get('so_kod')}, {parcel_txt}, {area_m2} m²)"
            ruian_code = r_cur.get("so_kod")
        else:
            lat, lon = compute_approx_coords(cp, ruian_by_cp)
            precision = "approx_vanished"
            parcel_txt = "nedochováno v RÚIAN"
            area_m2 = None
            loc_source = "Orientační poloha interpolovaná z řady sousedních čp. v RÚIAN (stavení zaniklé po r. 1921)"
            ruian_code = None

        sector = classify_sector(lat, lon)
        custom_meta = PUBLIC_HOUSE_META.get(cp)
        c21 = c21_by_cp.get(cp)
        c69_old = s69_sampled.get(str(cp))
        c10_po = s10_po_by_cp.get(str(cp))
        c10_pz = s10_pz_by_cp.get(str(cp))
        e71 = rec.get("earliest_1771_1784") or {}
        subs10 = rec.get("sub_houses_1910") or []

        if custom_meta:
            local_name, htype = custom_meta
        elif not exists_2026:
            owner_hint = c21["house_owner"] if c21 and c21.get("house_owner") else ""
            local_name = f"Zaniklé stavení čp. {cp}" + (f" ({owner_hint})" if owner_hint else "")
            htype = "Zaniklé stavení"
        else:
            owner_hint = c21["house_owner"] if c21 and c21.get("house_owner") else ""
            local_name = f"Stavení čp. {cp}" + (f" ({owner_hint})" if owner_hint else "")
            htype = "Usedlost / Rodinný dům"

        # Popis domu
        desc_parts = [f"Historické číslo popisné {cp} v Českých Petrovicích (Böhmisch Petersdorf), sektor {sector}."]
        if exists_2026:
            desc_parts.append(f"Objekt v RÚIAN 2026 evidován na stavební parcele {parcel_txt} (zastavěná plocha {area_m2} m²).")
        else:
            desc_parts.append("Stavení zaniklo v průběhu 20. století (chybí v aktuální evidenci RÚIAN 2026; bod na mapě má orientační polohu).")

        conc_notes = []
        for c in (e71.get("repertorium_from_alte") or []):
            conc_notes.append(f"přijalo nové čp. {cp} po starém č. {c.get('alte')} (rod {c.get('sample_family')})")
        for c in (e71.get("repertorium_to_neue") or []):
            conc_notes.append(f"staré č. {cp} (1771–1784, rod {c.get('sample_family')}) přečíslováno 1805/1806 na čp. {c.get('neue')}")
        if conc_notes:
            desc_parts.append("Konkordance Repertoria 23-1 (1771–1806): " + "; ".join(conc_notes) + ".")

        # Timeline
        timeline = []
        alte_entries = e71.get("as_alte_entries") or []
        neue_entries = e71.get("repertorium_entries_for_neue") or []
        if alte_entries or neue_entries or conc_notes:
            sample_e = (alte_entries or neue_entries)[0] if (alte_entries or neue_entries) else None
            ev_txt = "; ".join(conc_notes) if conc_notes else f"{len(alte_entries)} matričních zápisů (1771–1784)"
            if sample_e:
                f_str = sample_e.get("father") or sample_e.get("mother") or "rodina"
                ev_txt += f". První zachycený zápis: {sample_e.get('date')} – {f_str}, dítě {sample_e.get('child')} ({sample_e.get('status') or 'obyvatel'})."
            timeline.append({
                "year": "1771–1806",
                "owner": sample_e.get("father") or "Repertorium 23-1" if sample_e else "Repertorium 23-1",
                "event": ev_txt,
                "source": "SOA Hradec Králové, Sbírka matrik Východočeského kraje, sign. 23-1 (1770–1784) & Repertorium (F. L. Kožischek?).",
                "sourceType": "verified",
                "epistemic": "doc",
                "scanFile": "assets/archives/matrika_23_1_repertorium_s35.jpg" if conc_notes else "assets/archives/matrika_23_1_1771_cp.jpg",
                "archiveUrl": ARON_M23_1_URL,
            })

        # Census záznamy [1869, 1880, 1890, 1900, 1921]
        censuses = []
        for yr in (1869, 1880, 1890, 1900):
            cy = scitani_by_year[yr].get(str(cp))
            if not cy:
                continue
            c_date, c_arch, c_def_url = CENSUS_META[yr]
            c_ep = cy.get("epistemic") or "doc"
            c_inh = [compact_inh(i) for i in (cy.get("inhabitants") or [])]
            s69_scan = ARCHIVE_SCANS_1869.get(cp) if yr == 1869 else None
            scan_num = cy.get("scan_inside") or cy.get("scan_cover") or "-"
            orig_url = (
                (c69_old.get("aron_permalink_inside") if yr == 1869 and c69_old else None)
                or cy.get("_permalink")
                or c_def_url
            )
            censuses.append({
                "year": yr,
                "date": c_date,
                "archiveSource": c_arch,
                "source": f"Sčítání lidu {yr}, České Petrovice čp. {cp} (ARON SOA HK, sn. {scan_num})",
                "originalUrl": orig_url,
                "scanFile": s69_scan[0] if s69_scan else "",
                "scanTitle": s69_scan[1] if s69_scan else f"Sčítání {yr} – čp. {cp} (sn. {scan_num})",
                "inhabited": bool(cy.get("inhabited")),
                "householdsCount": cy.get("households_count") or (1 if cy.get("inhabited") else 0),
                "isSample": False,
                "houseOwner": cy.get("house_owner") or "",
                "epistemic": c_ep,
                "note": cy.get("notes") or f"Přítomných {cy.get('present_count', 0)}, nepřítomných {cy.get('absent_count', 0)}.",
                "livestock": cy.get("livestock"),
                "inhabitants": c_inh,
            })
            timeline.append({
                "year": str(yr),
                "owner": cy.get("house_owner") or f"Obyvatelé čp. {cp}",
                "event": (
                    f"Sčítání lidu {yr}: {cy.get('present_count', 0)} přítomných / {cy.get('absent_count', 0)} nepřítomných osob ({len(c_inh)} zapsaných v archu)."
                    if cy.get("inhabited") or c_inh
                    else f"Sčítací arch {yr}: stavení zapsáno jako neobydlené (0 osob)."
                ),
                "source": f"SOkA Ústí nad Orlicí, OÚ Žamberk – Sčítání lidu {yr} (sn. {scan_num}).",
                "sourceType": "verified" if c_ep == "doc" else "ocr-draft",
                "epistemic": c_ep,
                "scanFile": s69_scan[0] if s69_scan else "",
                "archiveUrl": orig_url,
            })

        census_1910_meta = None
        if c10_po or c10_pz:
            de_cnt = int(c10_po.get("sprache_deutsch", 0)) if c10_po else 0
            cs_cnt = int(c10_po.get("sprache_boehmisch", 0)) if c10_po else 0
            pres_cnt = int(c10_po.get("anwesend_gesamt", 0)) if c10_po else 0
            abs_cnt = int(c10_po.get("abwesend_gesamt", 0)) if c10_po else 0
            fremde_cnt = int(c10_po.get("fremde_staaten", 0)) if c10_po else 0
            lv10 = None
            if c10_pz:
                lv10 = {
                    "horses": c10_pz.get("pferde_gesamt", 0),
                    "cattle": c10_pz.get("rinder_gesamt", 0),
                    "goats": c10_pz.get("ziegen", 0),
                    "pigs": c10_pz.get("schweine_gesamt_actual", 0),
                    "poultry": c10_pz.get("gefluegel_gesamt", 0),
                    "beehives": c10_pz.get("bienenstoecke_gesamt", 0),
                }
            census_1910_meta = {
                "present": pres_cnt,
                "de": de_cnt,
                "cs": cs_cnt,
                "fremde": fremde_cnt,
                "absent": abs_cnt,
                "inhabitants_households": c10_po.get("wohnparteien", 0) if c10_po else 0,
                "inhabited": bool(c10_po.get("bewohnt")) if c10_po else False,
                "hilfsausweis": s10_hilf_by_cp.get(str(cp)),
                "livestock": lv10,
                "subHouses": [
                    {
                        "cp": sh.get("cp"),
                        "present": (sh.get("population") or {}).get("anwesend_gesamt", 0),
                        "de": (sh.get("population") or {}).get("sprache_deutsch", 0),
                        "cs": (sh.get("population") or {}).get("sprache_boehmisch", 0),
                        "livestock": {
                            "horses": (sh.get("livestock") or {}).get("pferde_gesamt", 0),
                            "cattle": (sh.get("livestock") or {}).get("rinder_gesamt", 0),
                            "goats": (sh.get("livestock") or {}).get("ziegen", 0),
                            "pigs": (sh.get("livestock") or {}).get("schweine_gesamt_actual", 0),
                            "poultry": (sh.get("livestock") or {}).get("gefluegel_gesamt", 0),
                        } if sh.get("livestock") else None,
                    }
                    for sh in subs10
                ],
                "scanFile": "assets/archives/scitani_1910_po_s10.jpg" if cp == 160 else "assets/archives/scitani_1910_po_s02.jpg",
                "livestockScanFile": "assets/archives/scitani_1910_pz_s08.jpg" if (c10_pz and c10_pz.get("sheet") == "s1910_pz_08") else "assets/archives/scitani_1910_pz_s02.jpg",
            }
            ev10 = f"Součet 1910 (PO/PZ): {pres_cnt} přítomných osob ({de_cnt} něm., {cs_cnt} čes." + (f", {fremde_cnt} ciz." if fremde_cnt else "") + f"; {abs_cnt} nepřítomných)."
            if lv10 and (lv10["cattle"] or lv10["horses"] or lv10["goats"]):
                ev10 += f" Zvířectvo: {lv10['horses']} koní, {lv10['cattle']} skotu, {lv10['goats']} koz, {lv10['pigs']} prasat."
            timeline.append({
                "year": "1910",
                "owner": f"Sčítací sumář 1910 (čp. {cp})",
                "event": ev10,
                "source": "SOkA Ústí nad Orlicí, OÚ Žamberk – Sčítání 1910 (Přehled obyvatelstva & Přehled zvířectva).",
                "sourceType": "verified",
                "epistemic": "doc",
                "scanFile": census_1910_meta["scanFile"],
                "archiveUrl": ARON_1910_PO_URL,
            })

        if c21:
            s21_scan = ARCHIVE_SCANS_1921.get(cp)
            c21_inh = [compact_inh({**i, "epistemic": "doc"}) for i in c21["inhabitants"]]
            censuses.append({
                "year": 1921,
                "date": "15. 2. 1921",
                "archiveSource": "SOkA Ústí nad Orlicí (OÚ Žamberk, s. o. Králíky)",
                "source": f"Sčítání lidu 1921, České Petrovice čp. {cp} (ARON SOA HK, sn. {c21.get('scan_order') or '-'})",
                "originalUrl": ARON_1921_URL,
                "scanFile": s21_scan[0] if s21_scan else "",
                "scanTitle": s21_scan[1] if s21_scan else f"Sčítání 1921 – čp. {cp} (sn. {c21.get('scan_order')})",
                "inhabited": c21["inhabited"],
                "householdsCount": c21["households_count"],
                "isSample": False,
                "houseOwner": c21["house_owner"],
                "epistemic": "doc",
                "note": c21.get("notes") or "",
                "inhabitants": c21_inh,
            })
            timeline.append({
                "year": "1921",
                "owner": c21.get("house_owner") or f"Majitel čp. {cp}",
                "event": (
                    f"Sčítání lidu 15. 2. 1921: {len(c21['inhabitants'])} přítomných osob v {c21['households_count'] or 1} domácnosti."
                    if c21["inhabitants"] else "Sčítací arch 1921 dochován jako neobydlené stavení (0 osob)."
                ),
                "source": f"SOkA Ústí nad Orlicí, OÚ Žamberk – Sčítání lidu 1921, sn. {c21.get('scan_order') or '-'}.",
                "sourceType": "verified",
                "epistemic": "doc",
                "scanFile": s21_scan[0] if s21_scan else "",
                "archiveUrl": ARON_1921_URL,
            })

        # Specifické dokumenty podle čp.
        docs = []
        if cp == 7:
            docs.append({
                "type": "Matrika & Paměť",
                "year": "1919–1945",
                "title": "Rodina Kothova (sňatek 10. 6. 1919) a pobyty Františka Bařinky (1938–1939)",
                "description": "Dům manželů Josefa Kotha a Emilie roz. Krauseové (sňatek v matrice 23-6334 dne 10. 6. 1919). V letech 1938–1939 měl s jejich dcerou Marthou vztah obchodní příručí František Bařinka (*5. 1. 1911 Valašské Klobouky – †3. 5. 1945 SS Thielbek, pohřben v dánském Sandby).",
                "source": "SOA HK matrika O 23-6334 (10. 6. 1919); SOkA Zlín (Ohlašovací kniha Valašské Klobouky inv. č. 63, spis M 2/45); KZ Dachau & Neuengamme.",
                "epistemic": "doc",
                "scanFile": "assets/archives/matrika_23_6334_1919_koth.jpg",
                "originalUrl": ARON_M23_6334_URL,
            })
        elif cp == 83:
            docs.append({
                "type": "Civilní matrika",
                "year": "1894–1924",
                "title": "Filomena Adlerová – 7× doložená porodní asistentka v civilní matrice OÚ Žamberk",
                "description": "Porodní asistentka Filomena Adlerová (*1. 8. 1877 Jedlina) z čp. 83 je 7× zapsána u porodů v okolní Jedlině a Klášterci v civilní matrice OÚ Žamberk sign. 6376 (83 sn., 1894–1924).",
                "source": "SOA HK, OÚ Žamberk, civilní matrika sign. 6376 (83 sn.); Sčítání 1921 sn. 155.",
                "epistemic": "doc",
                "scanFile": "assets/archives/civil_6376_petrovice.jpg",
                "originalUrl": ARON_CIVIL_6376_URL,
            })
        elif cp == 160:
            docs.append({
                "type": "Menšinová škola & Stráž",
                "year": "1920–1923",
                "title": "Česká menšinová škola, Finanční stráž & František Šlesinger",
                "description": "V čp. 160 bydlelo v únoru 1921 v 6 bytech 7 osob: německá majitelka Emilie Kalousová a 6 Čechů — 4 příslušníci finanční stráže (vrchní strážmistr František Šlesinger, Josef Pavel, Rudolf Štehover, Bohuslav Prchlík), manželka Marie Pavlová a učitel I. tř. Josef Gruber (sčítací komisař). Dobový tisk Naše menšiny (30. 5. 1923, s. 84–85) popisuje případ přeložení F. Šlesingra a spor o českou menšinovou školu.",
                "source": "Naše menšiny, 30. 5. 1923, s. 84–85; Sčítání 1921 sn. 285.",
                "epistemic": "ed",
                "scanFile": "assets/archives/tisk_1923_nase_mensiny_p84.jpg",
                "originalUrl": "https://kramerius.svkhk.cz/view/uuid:58aaa454-85cf-11e4-a5ec-00155d010f03",
            })

        # Události z obecní a farní kroniky pro toto čp.
        for ev in sorted(kronika_by_cp.get(cp) or [], key=lambda x: (x.get("year") or 0, x.get("source_scan") or 0)):
            ev_ep = ev.get("epistemic") or "ocr-draft"
            if ev_ep not in ("doc", "ocr-draft", "ed"):
                ev_ep = "ocr-draft"
            page_info = f", {ev['book_page']}" if ev.get("book_page") else ""
            timeline.append({
                "year": str(ev.get("year") or ev.get("date_raw") or ""),
                "owner": ev.get("title") or ev.get("category") or "Kronika",
                "event": ev.get("description") or ev.get("title") or "",
                "source": f"{ev['_source_label']} (sn. {ev.get('source_scan') or '-'}{page_info})",
                "sourceType": "verified" if ev_ep == "doc" else "ocr-draft",
                "epistemic": ev_ep,
                "scanFile": "",
                "archiveUrl": "",
            })

        # Převody z pozemkových knih Zámrsk pro toto čp.
        z_txs = sorted(zamrsk_by_cp.get(cp) or [], key=lambda x: (x.get("year") or 0, x.get("scan_num") or 0))
        for tx in z_txs:
            tx_ep = tx.get("epistemic") or "ocr-draft"
            if tx_ep not in ("doc", "ocr-draft", "ed"):
                tx_ep = "ocr-draft"
            price_str = f" | cena: {tx['price_raw']}" if tx.get("price_raw") else ""
            inst_str = f" | {tx['installments_summary']}" if tx.get("installments_summary") else ""
            timeline.append({
                "year": str(tx.get("year") or tx.get("date_raw") or ""),
                "owner": f"Pozemková kniha Zámrsk: {tx.get('buyer') or '-'} ← {tx.get('seller') or '-'}",
                "event": f"[{tx.get('property_type') or 'usedlost'}] {tx.get('date_raw') or ''}{price_str}{inst_str}".strip(),
                "source": f"SOA Zámrsk – Pozemkové knihy České Petrovice ({tx['_part']}, {tx.get('img_file') or ''}, sn. {tx.get('scan_num') or '-'})",
                "sourceType": "verified" if tx_ep == "doc" else "ocr-draft",
                "epistemic": tx_ep,
                "scanFile": "",
                "archiveUrl": "",
            })
        if z_txs:
            first_yr = min((t.get("year") or 9999) for t in z_txs)
            last_yr = max((t.get("year") or 0) for t in z_txs)
            has_doc_tx = any(t.get("epistemic") == "doc" for t in z_txs)
            docs.append({
                "type": "Pozemková kniha Zámrsk",
                "year": f"{first_yr}–{last_yr}" if first_yr != last_yr else str(first_yr),
                "title": f"Pozemková kniha SOA Zámrsk ({len(z_txs)} zmapovaných převodů gruntu/chalupy)",
                "description": "; ".join(f"{t.get('year')}: {t.get('buyer')} od {t.get('seller')} ({t.get('price_raw') or '-'})" for t in z_txs[:5]),
                "source": "SOA Zámrsk – Pozemkové knihy České Petrovice (1589–1847).",
                "epistemic": "doc" if has_doc_tx else "ocr-draft",
                "scanFile": "",
                "originalUrl": "",
            })

        houses_out.append({
            "id": f"cp{cp}",
            "number": str(cp),
            "localName": local_name,
            "type": htype,
            "isHeritage": cp in (25, 27, 152, 160),
            "exists2026": exists_2026,
            "sector": sector,
            "location": {
                "lat": lat,
                "lng": lon,
                "precision": precision,
                "cadastralParcel": parcel_txt,
                "areaM2": area_m2,
                "ruianCode": ruian_code,
                "source": loc_source,
            },
            "description": " ".join(desc_parts),
            "statusStableCadastre": "K. ú. 622702 České Petrovice (RÚIAN 2026: 629,83 ha / 1 777 parcel; 1921/1949: 627 ha). Grafické otisky Stabilního katastru 1840 (ÚAZK) vyžadují badatelské stažení.",
            "cadastreSource": "ČÚZK RÚIAN 2026 & Stabilní katastr 1840 (k.ú. 622702 České Petrovice).",
            "earliest1771": {
                "alteEntries": e71.get("as_alte_entries") or [],
                "neueEntries": e71.get("repertorium_entries_for_neue") or [],
                "fromAlte": e71.get("repertorium_from_alte") or [],
                "toNeue": e71.get("repertorium_to_neue") or [],
            },
            "census1910Meta": census_1910_meta,
            "timeline": timeline,
            "census": censuses,
            "documents": docs,
        })

    # Post-1921 domy čp. 161, 162, 163
    for p21 in domy["metadata"]["post_1921_and_evidencni"]["post_1921_cp"]:
        cnum = int(p21["cislo"])
        lat, lon = float(p21["lat"]), float(p21["lon"])
        p21_tl = []
        for ev in sorted(kronika_by_cp.get(cnum) or [], key=lambda x: (x.get("year") or 0, x.get("source_scan") or 0)):
            ev_ep = ev.get("epistemic") or "ocr-draft"
            if ev_ep not in ("doc", "ocr-draft", "ed"):
                ev_ep = "ocr-draft"
            p21_tl.append({
                "year": str(ev.get("year") or ev.get("date_raw") or ""),
                "owner": ev.get("title") or ev.get("category") or "Kronika",
                "event": ev.get("description") or ev.get("title") or "",
                "source": f"{ev['_source_label']} (sn. {ev.get('source_scan') or '-'})",
                "sourceType": "verified" if ev_ep == "doc" else "ocr-draft",
                "epistemic": ev_ep,
                "scanFile": "",
                "archiveUrl": "",
            })
        houses_out.append({
            "id": f"cp{cnum}",
            "number": str(cnum),
            "localName": f"Novější objekt čp. {cnum} (po r. 1921)",
            "type": "Objekt po r. 1921",
            "isHeritage": False,
            "exists2026": True,
            "isPost1921": True,
            "sector": classify_sector(lat, lon),
            "location": {
                "lat": lat,
                "lng": lon,
                "precision": "ruian_verified",
                "cadastralParcel": p21.get("parcela_cislo") or "",
                "areaM2": p21.get("zastavena_plocha_m2"),
                "ruianCode": p21.get("so_kod"),
                "source": f"ČÚZK RÚIAN 2026 (SO {p21.get('so_kod')}, {p21.get('parcela_cislo')})",
            },
            "description": f"Novostavba či dostavba čp. {cnum} vzniklá po sčítání lidu z 15. 2. 1921 (chybí v řadě archů 1921 čp. 1–160).",
            "statusStableCadastre": "Postaveno po r. 1921.",
            "cadastreSource": "ČÚZK RÚIAN 2026",
            "timeline": p21_tl,
            "census": [],
            "documents": [],
        })

    # Rekreační objekty č. ev. 32, 82, 99, 107, 111, 117
    for cev in domy["metadata"]["post_1921_and_evidencni"]["evidencni_cev"]:
        cnum = int(cev["cislo"])
        lat, lon = float(cev["lat"]), float(cev["lon"])
        houses_out.append({
            "id": f"cev{cnum}",
            "number": f"ev. {cnum}",
            "localName": f"Rekreační objekt č. ev. {cnum}",
            "type": "Chata / Rekreační objekt (č. ev.)",
            "isHeritage": False,
            "exists2026": True,
            "isEvidencni": True,
            "sector": classify_sector(lat, lon),
            "location": {
                "lat": lat,
                "lng": lon,
                "precision": "ruian_verified",
                "cadastralParcel": cev.get("parcela_cislo") or "",
                "areaM2": cev.get("zastavena_plocha_m2"),
                "ruianCode": cev.get("so_kod"),
                "source": f"ČÚZK RÚIAN 2026 (SO {cev.get('so_kod')}, {cev.get('parcela_cislo')})",
            },
            "description": f"Objekt individuální rekreace č. ev. {cnum} v katastru Českých Petrovic ({cev.get('zastavena_plocha_m2')} m²).",
            "statusStableCadastre": "Rekreační zástavba z 2. poloviny 20. století.",
            "cadastreSource": "ČÚZK RÚIAN 2026",
            "timeline": [],
            "census": [],
            "documents": [],
        })

    # Památkový objekt: Kostel sv. Petra a Pavla (ÚSKP rejstř. č. 34598/6-4044, kat. č. 1000146326_0001)
    houses_out.append({
        "id": "kostel_sv_petra_a_pavla",
        "number": "st. p. 57",
        "localName": "Kostel sv. Petra a Pavla",
        "type": "Kulturní památka (sakrální architektura)",
        "isHeritage": True,
        "exists2026": True,
        "uskpNumber": "1000146326_0001 (rejstř. č. ÚSKP 34598/6-4044)",
        "npuDirectUrl": NPU_KOSTEL_URL,
        "heritageDescription": "Barokní farní kostel sv. Petra a Pavla dostavěný místními obyvateli r. 1734 (dle Sommera 1836; filiální kostel sv. Petra a Pavla uveden již v matrice Nekoř 109-1 r. 1705). Samostatná lokálie zřízena v květnu 1784, farnost r. 1857.",
        "heritageSource": "NPÚ Památkový katalog – kat. č. 1000146326_0001 (ÚSKP 34598/6-4044)",
        "sector": "Jádro u kostela a fary",
        "location": {
            "lat": church_coords[0],
            "lng": church_coords[1],
            "precision": "historic_church",
            "cadastralParcel": "st. 57",
            "areaM2": None,
            "source": "Stavební parcela st. 57 v jádru obce mezi farou čp. 25 a školou čp. 27; ÚSKP 34598/6-4044",
        },
        "description": "Ústřední sakrální dominanta Českých Petrovic doložená již na titulním listu matriky Nekoř 109-1 r. 1705 ('filiales Ecclesias: Sanctorum Aplorum Petri, & Pauli Petersdorffii') a v nynější barokní podobě vystavěná obyvateli v l. 1732–1734. Od května 1784 samostatná lokálie a od r. 1857 farnost.",
        "statusStableCadastre": "Zděný farní kostel sv. Petra a Pavla v centru jádra obce na st. p. 57.",
        "cadastreSource": "NPÚ ÚSKP 34598/6-4044 (1000146326_0001) & matrika Nekoř 109-1 (1705).",
        "timeline": [
            {
                "year": "1705 / 1734",
                "owner": "Panství Kyšperk / místní obec",
                "event": "Titulní list matriky Nekoř 109-1 (1705) uvádí filiální kostel sv. Petra a Pavla v Petrovicích; podle Sommera (1836) stávající chrám postavili obyvatelé r. 1734.",
                "source": "SOA HK, matrika sign. 109-1 (1705); J. G. Sommer (1836); NPÚ Památkový katalog 1000146326_0001.",
                "sourceType": "verified",
                "epistemic": "doc",
                "scanFile": "assets/archives/matrika_109_1_1734_petersdorf.jpg",
                "archiveUrl": ARON_M109_1_URL,
            },
            {
                "year": "5/1784 (1857)",
                "owner": "Lokálie České Petrovice (od 5/1784; farnost 1857)",
                "event": "Zřízení samostatné josefínské lokálie v květnu 1784 pod patronátem velkostatku Kyšperk (Letohrad); samostatná duchovní správa vedla matriky 23-2 až 23-8990 (po křestní knize 23-1 od r. 1770).",
                "source": "SOA HK, farní úřad České Petrovice; Repertorium 23-1 (F. L. Kožischek?).",
                "sourceType": "verified",
                "epistemic": "doc",
                "scanFile": "assets/archives/matrika_23_1_1770_s05.jpg",
                "archiveUrl": ARON_M23_1_URL,
            },
        ],
        "census": [],
        "documents": [
            {
                "type": "Kulturní památka",
                "year": "1705 / 1734",
                "title": "Farnost Nekoř (109-1) a barokní kostel sv. Petra a Pavla",
                "description": "Matrika Nekoř 109-1 (1705–1753) zachycuje petrovické křty před zřízením lokálie (5/1784); chrám je chráněn pod rejstř. č. ÚSKP 34598/6-4044.",
                "source": "SOA HK, sign. 109-1; NPÚ ÚSKP 34598/6-4044 (1000146326_0001).",
                "epistemic": "doc",
                "scanFile": "assets/archives/matrika_109_1_1734_petersdorf.jpg",
                "originalUrl": NPU_KOSTEL_URL,
            }
        ],
    })

    assert len(houses_out) == 170, f"Očekáváno 170 mapových objektů, získáno {len(houses_out)}"
    print(f"OK housesData: {len(houses_out)} mapových objektů (160 čp. 1–160 + 3 novější + 6 č.ev. + 1 kostel)")
    return houses_out


def build_boundaries(ku_rings: list[list[float]], is_approx: bool, church_coords: tuple[float, float]) -> dict:
    ruian_raw = load_json("pracovni/ruian_622702.json")
    poly2 = fit_poly2_3857_to_5514(ruian_raw["buildings"])
    if is_approx or not ku_rings:
        pts = [(b["lat"], b["lon"]) for b in ruian_raw["buildings"] if b.get("lat") and b.get("lon")]
        ku_rings = [convex_hull_wgs84(pts)]
    final_church = church_coords

    return {
        "kuCode": "622702",
        "obecCode": "580066",
        "municipalityName": "České Petrovice",
        "germanName": "Böhmisch Petersdorf",
        "ceniaPoly2": poly2,
        "coverageBounds": [[50.05, 16.50], [50.20, 16.72]],
        "cadastralPolygons": {
            "ceske_petrovice": {
                "code": "622702",
                "name": "České Petrovice",
                "isApproximate": is_approx,
                "rings": ku_rings,
            }
        },
        "localityViews": {
            "katastr": {"label": "Celý katastr", "center": [50.1210, 16.6010], "zoom": 14},
            "zapad": {"label": "Západní díl (Umlauf čp. 1, Koth čp. 7)", "center": [50.1212, 16.5915], "zoom": 17},
            "jadro": {"label": "Jádro (Kostel, fara čp. 25, škola čp. 27)", "center": [50.1223, 16.5952], "zoom": 17},
            "stred": {"label": "Střední díl", "center": [50.1200, 16.5990], "zoom": 16},
            "vychod": {"label": "Východní díl (k Čiháku & Kašparova chata)", "center": [50.1190, 16.6120], "zoom": 15},
            "adam": {"label": "Hřeben Adam / Pomezí 1938", "center": [50.1095, 16.6010], "zoom": 15},
        },
        "landmarks": {
            "kostel": {"label": "Kostel sv. Petra a Pavla (st. p. 57)", "lat": final_church[0], "lng": final_church[1]},
            "fara_25": {"label": "Fara čp. 25", "lat": 50.122581, "lng": 16.594409},
            "skola_27": {"label": "Obecná škola čp. 27", "lat": 50.122381, "lng": 16.595121},
            "fin_straz_160": {"label": "Finanční stráž čp. 160", "lat": 50.121784, "lng": 16.595463},
            "mlyn_152": {"label": "Scholzův vodní mlýn čp. 152", "lat": 50.118689, "lng": 16.590890},
            "adam_762": {"label": "Vrch Adam (762 m / tvrz)", "lat": 50.1128, "lng": 16.6075},
            "zemska_brana": {"label": "Zemská brána (Divoká Orlice)", "lat": 50.1380, "lng": 16.5640},
            "kamienczyk": {"label": "Kamieńczyk (hranice PL)", "lat": 50.1288, "lng": 16.6250},
        },
    }


def load_matriky_nove_volumes_and_entries() -> tuple[list[dict], list[dict]]:
    """Načte a sloučí všechny soubory data/matriky/*.json (13 nových svazků, 23_3310_p1+p2 sloučeny)."""
    mat_dir = ROOT / "data" / "matriky"
    if not mat_dir.exists():
        return [], []
    by_sign: dict[str, dict] = {}
    entries_all: list[dict] = []
    vol_order: list[str] = []
    for p in sorted(mat_dir.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        v = dict(d.get("volume") or {})
        sign = str(v.get("sign") or p.stem)
        es = d.get("entries") or []
        entries_all.extend(es)
        if sign not in by_sign:
            vol_order.append(sign)
            by_sign[sign] = dict(v)
            by_sign[sign]["inspected_scans"] = sorted(set(x for x in (v.get("inspected_scans") or []) if isinstance(x, int)))
            by_sign[sign]["verified_count"] = sum(1 for e in es if e.get("epistemic") == "doc")
            by_sign[sign]["disputed_count"] = sum(1 for e in es if e.get("epistemic") == "doc_disputed")
            by_sign[sign]["ocr_draft_only_count"] = sum(1 for e in es if e.get("epistemic") == "ocr-draft")
            by_sign[sign]["protected_excluded_count"] = int(v.get("protected_excluded_count") or 0)
        else:
            cur = by_sign[sign]
            insp = set(cur.get("inspected_scans") or [])
            insp.update(x for x in (v.get("inspected_scans") or []) if isinstance(x, int))
            cur["inspected_scans"] = sorted(insp)
            sr0 = cur.get("scan_range") or [1, cur.get("total_scans") or 1]
            sr1 = v.get("scan_range") or [1, v.get("total_scans") or 1]
            cur["scan_range"] = [min(sr0[0], sr1[0]), max(sr0[1], sr1[1])]
            cur["verified_count"] += sum(1 for e in es if e.get("epistemic") == "doc")
            cur["disputed_count"] += sum(1 for e in es if e.get("epistemic") == "doc_disputed")
            cur["ocr_draft_only_count"] += sum(1 for e in es if e.get("epistemic") == "ocr-draft")
            cur["protected_excluded_count"] += int(v.get("protected_excluded_count") or 0)
            if v.get("inspected_scans_summary"):
                cur["inspected_scans_summary"] = (
                    (cur.get("inspected_scans_summary") or "") + " | " + v["inspected_scans_summary"]
                ).strip(" |")
            if v.get("notes"):
                cur["notes"] = ((cur.get("notes") or "") + " | " + v["notes"]).strip(" |")

    # Seřadit chronologicky: přifařené 83-3, 109-8/13/14/15, pak petrovické 23-2..23-8990
    preferred = ["83-3", "109-8", "109-13", "109-14", "109-15", "23-2", "23-3", "23-3310", "23-6333", "23-4", "23-6334", "23-5", "23-8990"]
    rank = {s: i for i, s in enumerate(preferred)}
    vols = [by_sign[s] for s in sorted(vol_order, key=lambda x: (rank.get(x, 99), x))]
    return vols, entries_all


def build_parish_registers() -> dict:
    path = ROOT / "data" / "matriky_1591_1784.json"
    if not path.exists():
        base = {"metadata": {}, "volumes": [], "surname_continuity": [], "entries": []}
    else:
        base = load_json("data/matriky_1591_1784.json")
    nove_vols, _ = load_matriky_nove_volumes_and_entries()
    base_vols = list(base.get("volumes") or [])
    seen_signs = {v.get("sign") for v in base_vols}
    for nv in nove_vols:
        if nv.get("sign") not in seen_signs:
            # Kompaktní metadata pro přehled všech 18 svazků v parishRegistersData.volumes
            nv_compact = {k: v for k, v in nv.items() if k != "inspected_scans"}
            base_vols.append(nv_compact)
            seen_signs.add(nv.get("sign"))
    base["volumes"] = base_vols
    meta = dict(base.get("metadata") or {})
    meta["total_catalog_volumes"] = len(base_vols)
    base["metadata"] = meta
    return base


def build_parish_registers_nove() -> dict:
    nove_vols, nove_entries = load_matriky_nove_volumes_and_entries()
    vols_compact = [{k: v for k, v in nv.items() if k != "inspected_scans"} for nv in nove_vols]
    return {
        "metadata": {
            "project": "Nově vytěžené matriky Českých Petrovic a přifařených farností (1703–1942)",
            "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "total_volumes": len(vols_compact),
            "total_entries": len(nove_entries),
            "verified_entries": sum(1 for e in nove_entries if e.get("epistemic") == "doc"),
            "disputed_entries": sum(1 for e in nove_entries if e.get("epistemic") == "doc_disputed"),
            "ocr_draft_entries": sum(1 for e in nove_entries if e.get("epistemic") == "ocr-draft"),
        },
        "volumes": vols_compact,
        "entries": nove_entries,
    }


def build_neverejne_data() -> dict | None:
    nev_data = ROOT / "neverejne" / "data"
    farni_path = nev_data / "farni_kronika_protected.json"
    if not farni_path.exists():
        return None
    farni_prot = json.loads(farni_path.read_text(encoding="utf-8"))
    matriky_prot = []
    for sign_slug in ("23_6333", "23_6334", "23_8990"):
        mp = nev_data / f"matriky_{sign_slug}_protected.json"
        if mp.exists():
            matriky_prot.append(json.loads(mp.read_text(encoding="utf-8")))
    return {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "farniKronikaProtected": farni_prot,
        "matrikyProtected": matriky_prot,
    }


def build_references() -> dict:
    src = load_json("data/archival_sources.json")
    mza = load_json("Soudni pre/data/mza_nalezy.json")
    parish = build_parish_registers()
    parish_meta = parish.get("metadata") or {}
    parish_verified = int(parish_meta.get("total_verified_entries") or 0)
    parish_completed = parish_meta.get("completed_volumes") or []
    parish_note_addon = (
        f" Vytěženo předfarních zápisů (1591–1784): {parish_verified} ověřených zápisů ({', '.join(parish_completed)})."
        if parish_completed else ""
    )

    items = [
        {
            "id": "ref_aron_matriky_cp",
            "category": "archivy",
            "typeLabel": "Matriční sbírka (N/O/Z)",
            "typeLabelEn": "Parish Vital Registers (B/M/D)",
            "typeLabelDe": "Kirchenbücher / Matriken (G/T/S)",
            "year": "1591–1942",
            "title": "Římskokatolické matriky Českých Petrovic (farnosti Bartošovice, Lukavice, Nekoř & České Petrovice)",
            "titleEn": "Roman Catholic Parish Registers for České Petrovice (1591–1942)",
            "titleDe": "Röm.-kath. Matriken für Böhmisch Petersdorf (1591–1942)",
            "institution": "SOA v Hradci Králové (sbírka matrik Východočeského kraje – ARON)",
            "institutionEn": "State Regional Archives in Hradec Králové (ARON)",
            "institutionDe": "Staatliches Gebietsarchiv Königgrätz (ARON)",
            "signature": "Bartošovice 2-8336 (1591–1624, sporné 1591 / jisté 1596–1597); Lukavice 83-1, 83-2 (1646–1702); Nekoř 109-1..15 (10.1705–4.1784); České Petrovice 23-1..23-8990 & index 23-3317 (1770–1942)",
            "description": "Kompletní 18svazková posloupnost dochovaných farních matrik pokrývající území Českých Petrovic (panství Kyšperk) od prvních dokladů v bartošovické matrice po rok 1942 (vlastní lokálie od 5/1784, farnost od 1857)." + parish_note_addon,
            "descriptionEn": f"Complete 18-volume succession of surviving parish registers covering České Petrovice from 1591/1596 (Bartošovice 2-8336) to 1942 (23-8990). Verified pre-1784 entries: {parish_verified}.",
            "descriptionDe": f"Vollständige 18-bändige Matrikenfolge von 1591/1596 (Bartošovice 2-8336) bis 1942. Verifizierte Einträge vor 1784: {parish_verified}.",
            "url": ARON_M23_1_URL,
            "citationIso690": "STÁTNÍ OBLASTNÍ ARCHIV V HRADCI KRÁLOVÉ. Sbírka matrik Východočeského kraje: Farní úřad České Petrovice (sign. 23-1 až 23-8990, index 23-3317), Nekoř (109-1..15), Lukavice (83-1..2) a Bartošovice (2-8336), 1591–1942 [online]. ARON SOA HK.",
        },
        {
            "id": "ref_aron_civilni_matriky",
            "category": "archivy",
            "typeLabel": "Civilní matriky (OÚ Žamberk)",
            "typeLabelEn": "Civil Registers (District Office Žamberk)",
            "typeLabelDe": "Zivilmatriken (Bezirksamt Senftenberg)",
            "year": "1894–1935",
            "title": "Civilní matriky Okresního úřadu Žamberk (sign. 6376 a 8272)",
            "titleEn": "Civil Registers of District Office Žamberk (sign. 6376 & 8272, 1894–1935)",
            "titleDe": "Zivilmatriken Bezirksamt Senftenberg (Sign. 6376 & 8272, 1894–1935)",
            "institution": "SOA v Hradci Králové – Sbírka civilních matrik (ARON)",
            "institutionEn": "SOA Hradec Králové – Civil Registers",
            "institutionDe": "SGA Königgrätz – Zivilmatriken",
            "signature": "Sign. 6376 (N 1894–1924, O 1901–1922, Z 1902–1923 + ohlášky, 83 sn.); sign. 8272 (O 1923–1935, ohlášky 1923–1929, 273 sn.)",
            "description": "Civilní knihy OÚ Žamberk zachycující obyvatele bez vyznání (sňatky J. Dolečka 1922 a J. Schrollera 1923; 7× doložena porodní asistentka Filomena Adlerová z čp. 83 v Jedlině/Klášterci).",
            "descriptionEn": "Civil registers of Žamberk District Office (non-denominational marriages 1922/1923 and 7 midwife records of Filomena Adlerová from No. 83).",
            "descriptionDe": "Zivilbücher des Bezirksamts Senftenberg (Zivilehen 1922/1923 sowie 7 Hebammeneinträge von Filomena Adlerová aus Nr. 83).",
            "url": ARON_CIVIL_6376_URL,
            "citationIso690": "STÁTNÍ OBLASTNÍ ARCHIV V HRADCI KRÁLOVÉ. Okresní úřad Žamberk – civilní matriky, sign. 6376 (N/O/Z 1894–1924, 83 sn.) a sign. 8272 (O 1923–1935, 273 sn.) [online]. ARON SOA HK.",
        },
        {
            "id": "ref_aron_scitani_1869_1921",
            "category": "archivy",
            "typeLabel": "Sčítání lidu 1869–1921",
            "typeLabelEn": "Population Censuses 1869–1921",
            "typeLabelDe": "Volkszählungen 1869–1921",
            "year": "1869–1921",
            "title": "Sčítací operáty obce České Petrovice (1869, 1880, 1890, 1900, 1910 PO/PZ, 1921)",
            "titleEn": "Census Records of České Petrovice (1869–1921)",
            "titleDe": "Volkszählungsoperaten Böhmisch Petersdorf (1869–1921)",
            "institution": "SOkA Ústí nad Orlicí (fond Okresní úřad Žamberk – ARON SOA HK)",
            "institutionEn": "State District Archives Ústí nad Orlicí (District Office Žamberk)",
            "institutionDe": "Staatliches Bezirksarchiv Ústí nad Orlicí (Bezirksamt Senftenberg)",
            "signature": "8 digitalizovaných svazků v ARON: 1869 (2 sv., 437 sn.: 139 + 298), 1880 (424 sn.), 1890 (431 sn.), 1900 (353 sn.), 1910 PO (11 sn.) & PZ (8 sn.), 1921 (286 sn., 143 archů, 467 přít. osob)",
            "description": "Kompletně přepsána jmenná sčítání 1869 (1 021 záp.), 1880 (1 115 záp.), 1890 (918 záp.), 1900 (714 záp.), 1910 PO/PZ (148 domů, 531 přítomných, 272 skotu) a 1921 (všech 143 domovních archů, 467 osob).",
            "descriptionEn": "Transcribed nominal censuses 1869 (1,021), 1880 (1,115), 1890 (918), 1900 (714), 1910 PO/PZ (531 present), and 1921 (143 sheets, 467 residents).",
            "descriptionDe": "Transkribierte Zählungen 1869 (1.021), 1880 (1.115), 1890 (918), 1900 (714), 1910 (531 Einw.) und 1921 (143 Bögen, 467 Einw.).",
            "url": ARON_1921_URL,
            "citationIso690": "STÁTNÍ OKRESNÍ ARCHIV ÚSTÍ NAD ORLICÍ. Fond Okresní úřad Žamberk: Sčítání lidu obce České Petrovice 1869, 1880, 1890, 1900, 1910 (PO inv. č. 529, PZ inv. č. 607) a 1921 (inv. č. 970) [online]. ARON SOA HK.",
        },
        {
            "id": "ref_mza_hranice_16st",
            "category": "archivy",
            "typeLabel": "Zemské desky & Soudní pře",
            "typeLabelEn": "Moravian Land Tables & Border Lawsuits",
            "typeLabelDe": "Mährische Landtafel & Grenzstreitigkeiten",
            "year": "1511–1633",
            "title": "Hraniční soudní pře na pomezí Kladska, Čech a severní Moravy (Mittelwalde, Králíky, Šilperk, Kolštejn)",
            "titleEn": "16th-Century Border Lawsuits at the Glatz–Bohemia–Moravia Tri-Border (MZA Brno)",
            "titleDe": "Grenzprozesse im 16. Jh. am Dreiländereck Glatz–Böhmen–Mähren (MZA Brünn)",
            "institution": "Moravský zemský archiv v Brně (MZA A 3, B 10, G 154, G 10/11)",
            "institutionEn": "Moravian Provincial Archives in Brno",
            "institutionDe": "Mährisches Landesarchiv in Brünn",
            "signature": "MZA A 3 Stavovské rukopisy (ZDO olomoucké, Kniha půhonná inv. č. 709 – mf, Kopiář 1579–1601); ed. MZD II (1511 č. 79, 1531 ZDO XXIII fol. 7 / s. 268 č. 40); B 10 kt. 79 (Z Tschirnhausu); G 154 kt. 4 inv. č. 76 (Mittelwalde)",
            "description": "Edičně i archivně ověřené spisy ke sporům mezi kladským Mezilesím (rod von Tschirnhaus), Králíky (Žampachové / Zdeněk z Valdštejna) a severomoravskými panstvími Šilperk (Žalkovský), Šumperk, Kolštejn a Ruda n. M.",
            "descriptionEn": "Archival and edited records covering 16th-century disputes among Mittelwalde (von Tschirnhaus), Králíky (Žampach / Valdštejn), Šilperk (Žalkovský), Šumperk, Kolštejn and Ruda.",
            "descriptionDe": "Archiv- und Editionsbefunde zu Grenzstreitigkeiten zwischen Mittelwalde, Grulich, Schildberg, Schönberg und Goldenstein im 16. Jh.",
            "url": MZA_ZDO_URL,
            "citationIso690": "MORAVSKÝ ZEMSKÝ ARCHIV V BRNĚ. Fondy A 3 Stavovské rukopisy, B 10 (Tschirnhaus), G 154 (Mittelwalde) a edice Moravské zemské desky II (1480–1566) [online]. MZA ARON.",
        },
        {
            "id": "ref_mapy_16_20_stol",
            "category": "kartografie",
            "typeLabel": "Historická kartografie",
            "typeLabelEn": "Historical Cartography",
            "typeLabelDe": "Historische Kartografie",
            "year": "1561–1938",
            "title": "Historické mapy regionu 1561–1938 (Helwig, Fabricius, Komenský, Speciální mapa Senftenberg 1894 & Žamberk VZÚ 1938)",
            "titleEn": "Historical Maps 1561–1938 (Helwig, Fabricius, Comenius, 3rd Military Survey 1894, VZÚ 1938)",
            "titleDe": "Historische Karten 1561–1938 (Helwig, Fabricius, Comenius, Spezialkarte 1894 & VZÚ 1938)",
            "institution": "Moravská zemská knihovna v Brně (Mollova sbírka & Digitální knihovna Kramerius), ÚAZK ČÚZK",
            "institutionEn": "Moravian Library Brno (Kramerius & Moll Collection) & ČÚZK Archive",
            "institutionDe": "Mährische Landesbibliothek Brünn & ČÚZK Zentralarchiv",
            "signature": "MZK Kramerius: Helwig [1579], Fabricius 1569/1573, Komenský [1633], Boehmen Blatt 16; Specialkarte Senftenberg 1:75 000 (1894, uuid:040b17b7...) & VZÚ Žamberk 1938 (uuid:a20b56d8...)",
            "description": "Přímé IIIF skeny z MZK Brno zachycující trojmezí, prusko-českou hranici, nadmořskou výšku Adamu (762 m) i národnostní podíl r. 1930.",
            "descriptionEn": "Direct IIIF scans from MZK Brno documenting the tri-border, Mt. Adam (762 m), and 1930 census proportions on the 1938 map.",
            "descriptionDe": "IIIF-Scans der MZK Brünn zum Grenzgebiet, dem Adamsberg (762 m) und der VZÚ-Ausgabe 1938.",
            "url": "https://www.digitalniknihovna.cz/mzk/view/uuid:a20b56d8-c8c1-4435-846f-9c10df886cf0",
            "citationIso690": "MORAVSKÁ ZEMSKÁ KNIHOVNA V BRNĚ. Digitální knihovna Kramerius: Mapy Moravy, Slezska a Králicka (1561–1938) [online]. Dostupné z: https://www.digitalniknihovna.cz/mzk/",
        },
        {
            "id": "ref_gis_cuzk_cenia",
            "category": "kartografie",
            "typeLabel": "GIS & Letecké snímky WMS",
            "typeLabelEn": "GIS & Aerial WMS Orthophotos",
            "typeLabelDe": "GIS & Historische Orthofotos WMS",
            "year": "1953–2026",
            "title": "ČÚZK RÚIAN (629,83 ha / 1 777 parcel), Katastrální mapa KN, WMS-ORTOARCHIV (2000–2022) & CENIA 1953–1954",
            "titleEn": "ČÚZK RÚIAN (629.83 ha), Cadastral WMS, Archival Orthophotos (2000–2022) & CENIA 1953–1954",
            "titleDe": "ČÚZK RÚIAN (629,83 ha), Kataster-WMS, Archiv-Orthofotos (2000–2022) & CENIA 1953–1954",
            "institution": "Český úřad zeměměřický a katastrální (ČÚZK) & CENIA",
            "institutionEn": "Czech Office for Surveying, Mapping and Cadastre & CENIA",
            "institutionDe": "Tschechisches Vermessungs- und Katasteramt (ČÚZK) & CENIA",
            "signature": "k.ú. 622702 České Petrovice (1 777 parcel, 629,83 ha); ZÚJ 580066; 114 budov v RÚIAN; EPSG:5514 -> 3857 polynomiální projekce (RMSE = 0,037 m)",
            "description": "Živé mapové a ortofoto vrstvy ve webové mapě s přesnou transformací leteckého snímkování 1953 a aktuální bilancí druhů pozemků v RÚIAN 2026.",
            "descriptionEn": "Live WMS/XYZ map layers integrated into the portal with sub-decimeter transformation for 1953 orthophotos and exact 2026 RÚIAN parcel totals.",
            "descriptionDe": "Live-WMS/XYZ-Ebenen inkl. Transformation des Luftbildes 1953 (RMSE 0,037 m) und der RÚIAN-Nutzungsarten 2026.",
            "url": "https://geoportal.cuzk.gov.cz/",
            "citationIso690": "ČESKÝ ÚŘAD ZEMĚMĚŘICKÝ A KATASTRÁLNÍ & CENIA. RÚIAN (k.ú. 622702), Katastr nemovitostí, WMS-ORTOARCHIV (2000–2022) a Historická ortofotomapa ČR 1953–1954 [online]. Praha: ČÚZK / CENIA, 2026.",
        },
        {
            "id": "ref_npu_rekos_csu",
            "category": "statistika_pamatky",
            "typeLabel": "Památky, heraldika & ČSÚ",
            "typeLabelEn": "Heritage, Heraldry & Statistics",
            "typeLabelDe": "Denkmäler, Heraldik & Statistik",
            "year": "1654–2026",
            "title": "Kostel sv. Petra a Pavla (NPÚ ÚSKP), Znak obce (REKOS 5727) & Historický lexikon obcí ČSÚ (1836–2026)",
            "titleEn": "Church Heritage Record (NPÚ), Municipal Coat of Arms (REKOS 5727) & ČSÚ Historical Statistics",
            "titleDe": "Kirchen-Denkmalregister (NPÚ), Gemeindewappen (REKOS 5727) & ČSÚ-Statistik",
            "institution": "Národní památkový ústav, Poslanecká sněmovna PČR (REKOS), Český statistický úřad",
            "institutionEn": "National Heritage Institute, Chamber of Deputies (REKOS), Czech Statistical Office",
            "institutionDe": "Nationales Denkmalamt (NPÚ), Abgeordnetenhaus (REKOS), Tschechisches Statistikamt",
            "signature": "ÚSKP rejstř. č. 34598/6-4044 (kat. č. 1000146326_0001); REKOS id 5727 (rozhodnutí č. 52 ze dne 25. 3. 2005); ČSÚ Historický lexikon 1869–2011, SLDB 2021 & Počet obyvatel k 1. 1. 2026",
            "description": "Úřední blazon znaku Českých Petrovic, památková ochrana barokního kostela a ověřená časová řada obyvatel (maximum 882 obyv. v r. 1880; 157 obyv. k 1. 1. 2026).",
            "descriptionEn": "Official blazon of the municipal coat of arms, baroque church listing, and verified population series (peak 882 in 1880; 157 as of 1 Jan 2026).",
            "descriptionDe": "Offizielle Wappenbeschreibung, Denkmalschutz der Barockkirche und geprüfte Zeitreihe (Max. 882 im Jahr 1880; 157 am 1. 1. 2026).",
            "url": NPU_KOSTEL_URL,
            "citationIso690": "NÁRODNÍ PAMÁTKOVÝ ÚSTAV; POSLANECKÁ SNĚMOVNA PČR; ČSÚ. Památkový katalog (ÚSKP 34598/6-4044), Registr komunálních symbolů REKOS (č. 5727) a Historický lexikon obcí ČR [online]. 2005–2026.",
        },
        {
            "id": "ref_kramerius_tisk_1898_1946",
            "category": "literatura",
            "typeLabel": "Dobový tisk & vlastivěda",
            "typeLabelEn": "Historical Press & Regional Studies",
            "typeLabelDe": "Historische Presse & Heimatkunde",
            "year": "1898–1946",
            "title": "Führer durch das Adler-Gebirge (1898), Naše menšiny (1923, 1935), Turistický Hradeček (1936) & Sokolské zprávy (1946)",
            "titleEn": "Regional Press & Tourism Guides 1898–1946 (MZK & SVK Hradec Králové Kramerius)",
            "titleDe": "Heimatpresse & Reiseführer 1898–1946 (MZK & SVK Königgrätz Kramerius)",
            "institution": "Studijní a vědecká knihovna v Hradci Králové & Moravská zemská knihovna (Kramerius)",
            "institutionEn": "Research Library Hradec Králové & Moravian Library (Kramerius)",
            "institutionDe": "Wissenschaftliche Bibliothek Königgrätz & Mährische Landesbibliothek",
            "signature": "7 příloh SVK HK (Führer 1898, Jazykové předlohy 1909, Naše menšiny 1923 & 1935, Turistický Hradeček 1936, Catalogus cleri 1938, Sokolské zprávy 1946) & MZK Lexikon 1924 (s. 92)",
            "description": "Digitalizované tisky dokumentující rozhovor k 85. narozeninám MUDr. Josefa Moravce (1935), spor o menšinovou školu a přeložení vrchního strážmistra Šlesingra (1923), otevření Kašparovy chaty na Adamu (21. 6. 1936) a založení Sokola (1946).",
            "descriptionEn": "Digitized periodicals documenting the 85th-birthday interview with Dr. Josef Moravec (1935), 1923 school/guard controversy, Kašparova chata opening (1936), and 1946 Sokol founding.",
            "descriptionDe": "Digitalisierte Periodika zu Dr. Josef Moravec (85. Geburtstag 1935), Minderheitenschule 1923, Kašpar-Baude 1936 und Sokol 1946.",
            "url": "https://kramerius.svkhk.cz/view/uuid:58aaa454-85cf-11e4-a5ec-00155d010f03",
            "citationIso690": "SVK HRADEC KRÁLOVÉ & MZK BRNO. Digitální knihovna Kramerius: Dobový tisk k historii Českých Petrovic (1898–1946) [online]. Dostupné z: https://kramerius.svkhk.cz/",
        },
        {
            "id": "ref_barinka_archiv_1945",
            "category": "statistika_pamatky",
            "typeLabel": "Odboj & osud 1939–1945",
            "typeLabelEn": "WWII Memorial & Archival File",
            "typeLabelDe": "Zeitgeschichte & KZ-Opferdokumentation",
            "year": "1911–1946",
            "title": "Biografická rekonstrukce Františka Bařinky (*5. 1. 1911 Valašské Klobouky – †3. 5. 1945 SS Thielbek)",
            "titleEn": "Biographical Reconstruction of František Bařinka (1911–1945, SS Thielbek / Sandby)",
            "titleDe": "Biographische Rekonstruktion von František Bařinka (1911–1945, Thielbek / Sandby)",
            "institution": "SOkA Zlín (čj. MZA 20188/2026), SOA HK (23-6334), KZ-Gedenkstätte Dachau & Neuengamme, hřbitov Sandby (Dánsko)",
            "institutionEn": "SOkA Zlín, SOA HK, Dachau & Neuengamme Memorials, Sandby Cemetery",
            "institutionDe": "SOkA Zlín, SGA Königgrätz, KZ-Gedenkstätten Dachau & Neuengamme, Sandby",
            "signature": "SOkA Zlín: Ohlašovací kniha Valašské Klobouky inv. č. 63 & spis M 2/45; Dachau #21743; Neuengamme #4230; Čs. válečný kříž 1939 in memoriam (OV MNO č. 71/1946); NomadBarinka.pdf",
            "description": "Doložený životní příběh obchodního příručího a vojína v záloze p. p. 5 narozeného ve Valašských Kloboukách čp. 476: pobyty Vrchlabí–Mladkov (1936)–Dobrošov–Zlín (1937), pobyt v Českých Petrovicích (1938–1939, vztah s Marthou Kothovou z čp. 7), zatčení v Braunschweigu 25. 3. 1940 (Heimtückegesetz), KZ Dachau a Neuengamme a smrt 3. 5. 1945 na vězeňské lodi Thielbek.",
            "descriptionEn": "Documented biography of commercial clerk and Army Reserve private František Bařinka (*1911 Valašské Klobouky): 1938–1939 stay in České Petrovice (relationship with Martha Kothová of No. 7), 1940 Gestapo arrest in Braunschweig, Dachau/Neuengamme, and death aboard SS Thielbek on 3 May 1945.",
            "descriptionDe": "Belegte Biographie des Handlungsgehilfen František Bařinka (*1911 Valašské Klobouky): 1938–1939 in Böhmisch Petersdorf (Beziehung mit Martha Koth Nr. 7), Verhaftung 1940, KZ Dachau/Neuengamme, Tod am 3. 5. 1945 auf der Thielbek.",
            "url": "obyvatele.html#person=p_frantisek_barinka_1911",
            "citationIso690": "BERKA, Karel a kol. Biografická rekonstrukce Františka Bařinky (1911–1945) dle SOkA Zlín (inv. č. 63, spis M 2/45), KZ Dachau/Neuengamme a rodinné dokumentace (NomadBarinka.pdf) [online]. 2026.",
        },
        {
            "id": "ref_nedigitalizovane_fondy",
            "category": "archivy",
            "typeLabel": "Archivní rešeršní agenda",
            "typeLabelEn": "Non-Digitized Archival Agenda",
            "typeLabelDe": "Nicht digitalisierte Bestände",
            "year": "1654–1950",
            "title": "Soupis dosud nedigitalizovaných fondů k badatelské návštěvě (Berní rula, Josefský a Stabilní katastr, MNV, školní kroniky)",
            "titleEn": "Inventory of Unscanned Archival Units for On-Site Research (NA Praha, AO Zámrsk, SOkA ÚO)",
            "titleDe": "Übersicht nicht digitalisierter Bestände für Archivbesuche",
            "institution": "Národní archiv Praha, SOkA Ústí nad Orlicí, Státní archiv Zámrsk, ÚAZK, AP Wrocław",
            "institutionEn": "National Archives Prague, SOkA Ústí n. O., SOA Zámrsk, ÚAZK, AP Wrocław",
            "institutionDe": "Nationalarchiv Prag, SOkA Ústí n. O., StA Zámrsk, ÚAZK, AP Breslau",
            "signature": "20 archivních jednotek (mj. Velkostatek Kyšperk / Letohrad, MNV České Petrovice, Školní kronika, Císařské povinné otisky 1840)",
            "description": "Přesné badatelské žádosti pro doplnění chybějících pozemkových knih panství Kyšperk, otisků stabilního katastru 1840 a poválečných kronik.",
            "descriptionEn": "Target archival requests for Kyšperk estate land books, 1840 Stable Cadastre imperial imprints, and post-war chronicles.",
            "descriptionDe": "Forschungsagenda für Grundbücher der Herrschaft Geiersberg/Kyšperk, Stabiles Kataster 1840 und Nachkriegschroniken.",
            "url": "docs/archivni_dotazy.md",
            "citationIso690": "CESKE PETROVICE ARCHIVE PROJECT. Přehled archivních dotazů k nedigitalizovaným fondům (docs/archivni_dotazy.md) [online]. 2026.",
        },
        {
            "id": "ref_soupis_1651",
            "category": "archivy",
            "typeLabel": "Berní & církevní soupis",
            "typeLabelEn": "1651 Religious Census",
            "typeLabelDe": "Untertanenverzeichnis 1651",
            "year": "1651",
            "title": "Soupis poddaných podle víry z roku 1651 – Hradecko-Bydžovsko (PETROVICE ČESKÝ, str. 538–542)",
            "titleEn": "Register of Subjects According to Religion 1651 – Hradec & Bydžov Regions (PETROVICE ČESKÝ)",
            "titleDe": "Verzeichnis der Untertanen nach dem Glauben 1651 – Königgrätzer Kreis (Böhmisch Petersdorf)",
            "institution": "Národní archiv Praha (Státní ústřední archiv, edice SÚA)",
            "institutionEn": "National Archives Prague (SÚA Edition)",
            "institutionDe": "Nationalarchiv Prag (SÚA-Edition)",
            "signature": "SÚA Praha: Soupis poddaných podle víry z r. 1651 – Hradecko-Bydžovsko, díl II, str. 538–542 (21v–26r), č. 79–212 (86 domácností, 212 poddaných)",
            "description": "Kompletní seznam 212 poddaných Českých Petrovic nad cca 11 let (100 % katolíci) s věkem, stavem a provázáním 45 příjmení na předfarní matriky 1591–1784.",
            "descriptionEn": "Complete register of 212 subjects (all Catholics, aged 11–75) in 86 households linked to the 1591–1784 parish registers.",
            "descriptionDe": "Vollständiges Verzeichnis von 212 Untertanen (100 % katholisch, 11–75 Jahre) in 86 Haushalten, verknüpft mit den Matriken 1591–1784.",
            "url": "docs/sonda_soupis_1651.md",
            "citationIso690": "ZAHRADNÍKOVÁ, Marie; ŠTREJNOVÁ, Eva (ed.). Soupis poddaných podle víry z roku 1651. Hradecko-Bydžovsko. Praha: Státní ústřední archiv, 2000, s. 538–542.",
        },
        {
            "id": "ref_desky_zemske_kutna_hora",
            "category": "archivy",
            "typeLabel": "Zemské desky & královské listiny",
            "typeLabelEn": "Bohemian Land Tablets & Royal Charters",
            "typeLabelDe": "Böhmische Landtafel & Königliche Urkunden",
            "year": "1357–1601",
            "title": "Desky zemské větší (1357–1601), hraniční pře AČ 30 (1557) & mincmistrovské akty Kutné Hory (1513)",
            "titleEn": "Bohemian Land Tablets (1357–1601), 1557 Boundary Suit & Kutná Hora Mintmaster File (1513)",
            "titleDe": "Böhmische Landtafel (1357–1601), Grenzstreit 1557 & Kuttenberger Münzmeister-Akten (1513)",
            "institution": "Národní archiv Praha & SOkA Kutná Hora",
            "institutionEn": "National Archives Prague & District Archives Kutná Hora",
            "institutionDe": "Nationalarchiv Prag & Bezirksarchiv Kuttenberg",
            "signature": "DZV 2, 3, 6, 19, 42, 43, 45, 47, 62, 84, 130 (G31: „wes Petrowicze czeske“ 1601), 176; AČ 30 (1557); Kutná Hora (listiny 1513, 1536)",
            "description": "Raně novověké převody panství Žampach a Kyšperk od pánů z Potštejna přes Valdštejny ke Stubenbergům a nejstarší výslovná zmínka vsi v Deskách zemských r. 1601.",
            "descriptionEn": "Early modern Land Tablet entries tracing Žampach and Kyšperk estates from the Potštejn/Žampach lords to Waldstein and Stubenberg (1601 sale naming 'wes Petrowicze czeske').",
            "descriptionDe": "Landtafeleinträge zu den Herrschaften Žampach und Geiersberg inkl. des Verkaufs von 1601 mit expliziter Nennung von ‚wes Petrowicze czeske‘.",
            "url": "docs/sonda_desky_zemske_a_kutna_hora_1357_1601.md",
            "citationIso690": "NÁRODNÍ ARCHIV PRAHA; SOkA KUTNÁ HORA. Fond Desky zemské větší (DZV 2–176) & Archiv města Kutná Hora (listiny 1513–1536) [rukopis/kopie].",
        },
        {
            "id": "ref_zamrsk_pozemkove_knihy",
            "category": "archivy",
            "typeLabel": "Pozemkové knihy",
            "typeLabelEn": "Manorial Land Books",
            "typeLabelDe": "Grundbücher (Herrschaft Geiersberg)",
            "year": "1589–1847",
            "title": "Pozemkové knihy pro České Petrovice (SOA v Hradci Králové – pracoviště Zámrsk, 509 skenů)",
            "titleEn": "Land Ownership Registers for České Petrovice (Zámrsk Archives, 1589–1847, 509 scans)",
            "titleDe": "Grundbücher für Böhmisch Petersdorf (Archiv Zámrsk, 1589–1847, 509 Aufnahmen)",
            "institution": "SOA v Hradci Králové / pracoviště Zámrsk",
            "institutionEn": "State Regional Archives Zámrsk",
            "institutionDe": "Staatliches Gebietsarchiv Zámrsk",
            "signature": "Zámrsk archív / Pozemkové knihy (509 skenů; 277 folií, 577 transakcí převážně česky vedených gruntovních zápisů 1589–1739)",
            "description": "Knihy kupních smluv a splátek selských gruntů, mlýnů a chalup ve vsi Petrovice České (od r. 1589/1594: Wopnar, Pögl, Wagner, Adler, Schroller, Rapuda).",
            "descriptionEn": "Farmstead, mill and cottage purchase ledgers (277 folios, 577 transactions predominantly in Czech, 1589–1739) indexed with TužkaOCR and visually verified.",
            "descriptionDe": "Überwiegend tschechisch geführte Grundbücher (277 Folien, 577 Transaktionen, 1589–1739) über Käufe von Bauerngütern, Mühlen und Chaluppen.",
            "url": "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md",
            "citationIso690": "STÁTNÍ OBLASTNÍ ARCHIV V ZÁMRSKU. Velkostatek Kyšperk – Pozemkové knihy pro ves Petrovice České (1589–1847) [rukopis, 509 skenů].",
        },
        {
            "id": "ref_kroniky_a_recepty_petrovice",
            "category": "archivy",
            "typeLabel": "Kroniky, receptář & mapy",
            "typeLabelEn": "Municipal & Parish Chronicles, Recipes, Maps",
            "typeLabelDe": "Gemeinde- & Pfarrchronik, Rezeptbuch & Pläne",
            "year": "1706–1945",
            "title": "Německá obecní pamětní kniha (164 str.), historická část Farní kroniky (≤ 1945), Německé recepty (108 str.) & Dolečkova mapa 1930/1945",
            "titleEn": "German Municipal Chronicle (164 pp.), Parish Chronicle (≤ 1945 section), Recipe Book (108 pp.) & Doleček House Plans 1930/1945",
            "titleDe": "Gemeindegedenkbuch (164 S.), Pfarrgedenkbuch (bis 1945), Rezeptbuch (108 S.) & Häuserpläne W. Doleček 1930/1945",
            "institution": "SOkA Ústí nad Orlicí, Farní úřad České Petrovice & soukromé archivní předlohy",
            "institutionEn": "District Archives Ústí nad Orlicí, Local Parish & Private Archival Copies",
            "institutionDe": "Bezirksarchiv Ústí nad Orlicí, Pfarramt & Privatsammlungen",
            "signature": "N.kr. 001–164 (kronikář J. Schubert 1929–1932); Petr.far.kron. (historická část do r. 1945); REC. německy 001–108; Mapa W. E. Doleček 1930/1945",
            "description": "Kronikářská svědectví o historii obce, pomníku padlých v 1. sv. válce (32 jmen), duchovních (1778–1945), učitelích (1706–1936), adresáři 1931 (454 obyv.) i lidové kultuře.",
            "descriptionEn": "Primary village chronicles recording the WWI memorial (32 names), parish priests (1778–1945), teachers (1706–1936), 1931 house directory (454 residents) and local cuisine.",
            "descriptionDe": "Primärchroniken zu den Gefallenen des 1. Weltkriegs (32 Namen), Seelsorgern (1778–1945), Lehrern (1706–1936), Häuserverzeichnis 1931 (454 Ew.) und Alltagskultur.",
            "url": "docs/vytah_kroniky_nemecka_a_farni.md",
            "citationIso690": "OBECNÍ ÚŘAD & FARNÍ ÚŘAD ČESKÉ PETROVICE. Německá obecní pamětní kniha (1929–1932) a Pamětní kniha lokálie/fary Böhmisch Petersdorf (historická část 1838–1945) [rukopis].",
        },
        {
            "id": "ref_tistena_bohemika_kysperk",
            "category": "literatura",
            "typeLabel": "Edice, schematismy & tisk",
            "typeLabelEn": "Historical Topography, Schematisms & Press",
            "typeLabelDe": "Topographien, Schematismen & Schulpresse",
            "year": "1848–1946",
            "title": "F. Palacký (Popis Král. českého 1848), Příruční kniha 1850, Schematismus velkostatků 1893 & Freie Schul-Zeitung",
            "titleEn": "Palacký Topography 1848, Judicial Guide 1850, Estate Schematism 1893 & Freie Schul-Zeitung",
            "titleDe": "Palacký Topographie 1848, Gerichtshandbuch 1850, Großgrundbesitz-Schematismus 1893 & Freie Schul-Zeitung",
            "institution": "Národní digitální knihovna (NDK)",
            "institutionEn": "Czech National Digital Library (NDK)",
            "institutionDe": "Tschechische Digitale Nationalbibliothek (NDK)",
            "signature": "Palacký 1848 (s. 155: 154 domů / 910 obyv.); Příruční kniha 1850 (okr. Králíky); Schematismus 1893 (s. 719–720); Freie Schul-Zeitung (str. 17)",
            "description": "Tištěné statistické, správní a vlastivědné opory k panství Kyšperk a dvojtřídní německé škole v Českých Petrovicích.",
            "descriptionEn": "Printed 19th-century statistical, judicial, estate and educational references for the Kyšperk domain and České Petrovice.",
            "descriptionDe": "Gedruckte Quellen des 19. Jahrhunderts zur Herrschaft Geiersberg und zur zweiklassigen Volksschule in Böhmisch Petersdorf.",
            "url": "docs/inventar_zdroju_2026_tuzkaocr.md",
            "citationIso690": "PALACKÝ, František. Popis Králowstwí Českého. Praha: J. G. Kalve, 1848, s. 155; TITTL, Hynek. Schematismus velkostatků v království Českém. Praha, 1894, s. 719–720.",
        },
        {
            "id": "ref_velkostatek_kysperk_nad352",
            "category": "archivy",
            "typeLabel": "Archivní pomůcka & fond",
            "typeLabelEn": "Estate Inventory & Domain Fonds",
            "typeLabelDe": "Herrschaftsinventar & Archivbestand",
            "year": "1568–1946",
            "title": "Velkostatek Kyšperk (Letohrad) 1568–1946 – inventář AP 531 (NAD 352, 4 sv., 1 279 str.)",
            "titleEn": "Kyšperk (Geiersberg) Estate 1568–1946 – Archival Inventory No. 531 (NAD 352, 4 vols., 1,279 pp.)",
            "titleDe": "Großgrundbesitz Geiersberg 1568–1946 – Archivinventar Nr. 531 (NAD 352, 4 Bde., 1.279 S.)",
            "institution": "SOA v Hradci Králové / pracoviště Zámrsk",
            "institutionEn": "State Regional Archives Zámrsk",
            "institutionDe": "Staatliches Gebietsarchiv Zámrsk",
            "signature": "NAD 352, AP 531 (sv. I–IV); mj. inv. č. 15133 (1606–1685), 15146 (1686–1738), 1711–1712 (AI 970–971, 1738–1883), 1727 (svatební smlouvy 1818–1846), 14270–14272 (kostelní účty 1728–1920), 5673 (hraniční kordon 1831)",
            "description": "Kompletně indexovaný 4svazkový inventář panství Kyšperk odhalující návazné gruntovní knihy po r. 1738, robotní rejstříky, účty farního kostela a kartonové spisy Českých Petrovic i Čiháku.",
            "descriptionEn": "Full 4-volume estate inventory OCR-indexed and visually checked for České Petrovice and Čihák, bridging pre-1739 land books to 1883 and cataloging parish, tax, border cordon (1831) and court files.",
            "descriptionDe": "Vollständig indexiertes 4-bändiges Herrschaftsinventar für Böhmisch Petersdorf und Čihák: Anschluss-Grundbücher 1738–1883, Eheverträge, Kirchenrechnungen, Grenzkordon 1831 und Amtsakten.",
            "url": "docs/sonda_velkostatek_kysperk_nad352.md",
            "citationIso690": "STÁTNÍ OBLASTNÍ ARCHIV V ZÁMRSKU. Velkostatek Kyšperk (Letohrad) 1568–1946, NAD 352, archivní pomůcka č. 531, sv. I–IV (inventář, 1966).",
        },
    ]

    return {
        "categories": [
            {"key": "all", "label": "Všechny prameny", "labelEn": "All Sources", "labelDe": "Alle Quellen", "icon": "📚"},
            {"key": "archivy", "label": "Archivní fondy & matriky", "labelEn": "Archives & Registers", "labelDe": "Archive & Matriken", "icon": "🗄️"},
            {"key": "kartografie", "label": "Historické mapy & GIS", "labelEn": "Maps & GIS", "labelDe": "Karten & GIS", "icon": "🗺️"},
            {"key": "statistika_pamatky", "label": "Statistika, památky & odboj", "labelEn": "Statistics, Heritage & Resistance", "labelDe": "Statistik, Denkmäler & Geschichte", "icon": "🏛️"},
            {"key": "literatura", "label": "Dobový tisk & literatura", "labelEn": "Historical Press & Literature", "labelDe": "Presse & Heimatkunde", "icon": "📖"},
        ],
        "projectCitation": {
            "author": "BERKA, Karel a přispěvatelé projektu České Petrovice",
            "title": "České Petrovice (Böhmisch Petersdorf): Historická kronika, sčítání lidu 1869–1921, matriky 1591–1942 a interaktivní mapa",
            "url": "https://karelberka.github.io/CeskePetrovice/",
            "repoUrl": "https://github.com/KarelBerka/CeskePetrovice",
            "licenseNote": "Dvojí licence: zdrojový kód aplikace pod licencí MIT, strukturované přepisy a texty pod CC BY-SA 4.0 (s uvedením primárního archivu SOA HK / SOkA ÚO / ČÚZK / MZA a odkazu na projekt). Archivní skeny podléhají podmínkám příslušných archivů.",
            "licenseNoteEn": "Dual license: code under MIT License; transcriptions, metadata and texts under CC BY-SA 4.0 (crediting SOA HK / SOkA ÚO / ČÚZK / MZA and this project).",
            "licenseNoteDe": "Doppellizenz: Quellcode unter MIT-Lizenz; Transkriptionen und Texte unter CC BY-SA 4.0 (mit Quellenangabe SOA HK / SOkA ÚO / ČÚZK / MZA).",
            "iso690Template": "BERKA, Karel a kol. České Petrovice (Böhmisch Petersdorf): Historická kronika, sčítání lidu 1869–1921, matriky a interaktivní mapa [online]. GitHub Pages, 2026 [cit. {TODAY}]. Dostupné z: https://karelberka.github.io/CeskePetrovice/",
            "bibtexTemplate": "@misc{berka_ceske_petrovice_2026,\n  author = {Berka, Karel},\n  title = {České Petrovice (Böhmisch Petersdorf): Historický archivní portál a sčítání lidu 1869–1921},\n  year = {2026},\n  url = {https://github.com/KarelBerka/CeskePetrovice}\n}",
            "acknowledgment": "Výzkum, datová konsolidace a vývoj webového portálu vznikly s pomocí nástroje Google Antigravity.",
        },
        "downloadableWorks": {
            "badge": "Studie, monografie a strojově čitelné datové soubory",
            "badgeEn": "Research Studies & Machine-Readable Datasets",
            "badgeDe": "Forschungsstudien & Maschinenlesbare Datensätze",
            "title": "📥 Badatelské studie a datové korpusy ke stažení",
            "titleEn": "📥 Downloadable Studies & Archival Datasets",
            "titleDe": "📥 Studien & Archivdatensätze zum Download",
            "subtitle": "Všechny syntetické studie (.md) i strukturovaná JSON data použitá pro vybudování webu jsou veřejně přístupná přímo v repozitáři projektu.",
            "subtitleEn": "All historical synthesis studies (.md) and structured JSON datasets generated by this research project.",
            "subtitleDe": "Alle historischen Studien (.md) und strukturierten JSON-Datensätze dieses Forschungsprojekts.",
            "groups": [
                {
                    "title": "Syntetické studie a místopis (.md)",
                    "items": [
                        {"title": "Historie Českých Petrovic (8 kapitol, 1591–2026)", "url": "docs/historie_ceskych_petrovic.md", "note": "Hlavní syntetická studie s úplnou citací pramenů"},
                        {"title": "Historická demografie a sčítání 1654–2026", "url": "docs/demografie_a_scitani_1654_2026.md", "note": "Vč. třívrstvé revize sčítání 1910 a úpravy Lexikonu 1924"},
                        {"title": "Demografická sonda ze sčítání lidu (1869–1921)", "url": "docs/sonda_demografie_scitani_1869_1921.md", "note": "Válečný propad porodnosti (−49,4 %), deficit mužů, 11letý rozdíl CS/DE, Hilfsausweis 1910 a pyramida 137 domů"},
                        {"title": "Rody, demografie a civilní matriky (1591–1942)", "url": "docs/rody_demografie_a_civilni_matriky.md", "note": "114 rodových linií napříč 5 předfarními knihami, přečíslování 1805/1806 a krize úmrtnosti"},
                        {"title": "Badatelská sonda: kuriozity, vojáci, celníci a přípisy lit. dat (1591–1944)", "url": "docs/sonda_predfarni_matriky_1591_1784.md", "note": "6 mikrohistorických kapitol z 2 659 předfarních zápisů"},
                        {"title": "Místopis a historie všech 160 domů (čp. 1–160)", "url": "docs/mistopis_domu_cp1_160.md", "note": "Konkordance Alte/Neue, 1869, 1910, 1921, RÚIAN 2026"},
                        {"title": "Stabilní katastr 1840 a využití půdy RÚIAN 2026 (629,83 ha)", "url": "docs/stabilni_katastr_1840.md", "note": "1 777 parcel RÚIAN 2026, sektory zástavby a archivní výměry"},
                        {"title": "Regionální tisk a turistika (1898–1946)", "url": "docs/regionalni_tisk_a_turistika.md", "note": "MUDr. J. Moravec, menšinová škola 1923, Kašparova chata 1936"},
                        {"title": "Hraniční soudní pře 16. stol. na trojmezí (MZA Brno)", "url": "Soudni pre/README_Soudni_pre_o_hranice_16_stoleti_MZA.md", "note": "Trojmezí Čech, Moravy a Kladska, Helwig 1561, ZDO 1511/1531"},
                        {"title": "Badatelský průvodce & seznam nedigitalizovaných fondů", "url": "docs/badatelsky_pruvodce_ceske_petrovice.md", "note": "Přímé ARON odkazy, glosář a pojistka proti homonymům"},
                        {"title": "Inventář nových archivních zdrojů 2026 & TužkaOCR předzpracování", "url": "docs/inventar_zdroju_2026_tuzkaocr.md", "note": "Přehled 6 045 souborů (12,3 GB) a metodika práce s [ocr-draft]"},
                        {"title": "Sonda: Soupis poddaných podle víry 1651 (212 poddaných)", "url": "docs/sonda_soupis_1651.md", "note": "86 domácností, věk 11–75 let a kontinuita 45 příjmení"},
                        {"title": "Výtah: Německá obecní kronika (164 str.) a Farní kronika (≤ 1945)", "url": "docs/vytah_kroniky_nemecka_a_farni.md", "note": "Padlí 1914–1918, duchovní do r. 1945, učitelé i adresář domů r. 1931"},
                        {"title": "Sonda: Pozemkové knihy SOA Zámrsk (1589–1847, 509 str.)", "url": "docs/sonda_pozemkove_knihy_zamrsk_1589_1739.md", "note": "Grunty od r. 1589/1594 (Jíra Wopnar, Pögl, Ruth, Šroller, Adler)"},
                        {"title": "Sonda: Desky zemské (1357–1601) a Kutná Hora (1513)", "url": "docs/sonda_desky_zemske_a_kutna_hora_1357_1601.md", "note": "Spor mincmistra Jana z Potštejna a prodej Kyšperka r. 1601"},
                        {"title": "Sonda: Německé recepty, dobové snímky a Dolečkovy mapy", "url": "docs/sonda_recepty_a_vsedni_den.md", "note": "108 str. receptáře, hasiči 1914, říjen 1938 a plán čp. 1–162"},
                        {"title": "Sonda: Sčítání lidu 1869, 1880, 1890 a 1900 (1 645 snímků)", "url": "docs/sonda_scitani_1869_1900_tuzkaocr.md", "note": "TužkaOCR index 1,9 mil. znaků, vývoj tkalcovství a vizuální ověření"},
                        {"title": "Průvodce & sonda: Velkostatek Kyšperk NAD 352 (1568–1946, 1 279 str.)", "url": "docs/sonda_velkostatek_kysperk_nad352.md", "note": "Inv. č. gruntovnic 1606–1883, svatebních smluv, kostela a kordonu 1831"},
                    ],
                },
                {
                    "title": "Strukturované datové soubory (.json)",
                    "items": [
                        {"title": "Katalog archivních pramenů a demografických řad", "url": "data/archival_sources.json", "note": f"{len(src['aron_parish_registers'])} matrik + {len(src['aron_censuses'])} sčítání + 20 nedigi fondů"},
                        {"title": "Konsolidovaná databáze domů čp. 1–160 (1771–1921)", "url": "data/domy_1771_1921.json", "note": "Sloučený datový korpus pro jednotlivá popisná čísla"},
                        {"title": "Předfarní matriky Českých Petrovic (1591–1784)", "url": "data/matriky_1591_1784.json", "note": f"{parish_verified} ověřených zápisů z matrik Bartošovice, Lukavice & Nekoř"},
                        {"title": "Nálezy ze soudních pří 16. století (MZA ARON)", "url": "Soudni pre/data/mza_nalezy.json", "note": f"{len(mza.get('mza_records_verified_in_aron', []))} ověřených archivních záznamů"},
                        {"title": "Soupis poddaných podle víry 1651 – Petrovice český", "url": "data/soupis_1651.json", "note": "212 osob v 86 domácnostech s normalizací příjmení [ed]"},
                        {"title": "Adresní soupis domů čp. 1–162 ke 30. 9. 1931 (Německá kronika)", "url": "data/adresni_soupis_1931.json", "note": "162 domů, přesně 454 obyvatel [doc] z N.kr. 105–107"},
                        {"title": "Německá obecní pamětní kniha Českých Petrovic (strukturovaný korpus)", "url": "data/kroniky/nemecka_kronika.json", "note": "23 kapitol, 595 událostí ke 162 čp., 91 duchovních/učitelů"},
                        {"title": "Farní pamětní kniha Českých Petrovic – historická část (≤ 1945)", "url": "data/kroniky/farni_kronika_public.json", "note": "37 historických kapitol a 37 záznamů domů (poválečné odděleno mimo Git)"},
                    ],
                },
            ],
        },
        "items": items,
        "summaryCounts": {
            "parishRegisters": len(src["aron_parish_registers"]),
            "civilRegisters": len(src["aron_civil_registers"]),
            "censuses": len(src["aron_censuses"]),
            "otherArchivalUnits": len(src["aron_other_archival_units"]),
            "tuzkaOcrCollections2026": 8,
            "krameriusMzk": len(src["mzk_kramerius_sources"]),
            "krameriusSvkHk": len(src["svkhk_kramerius_sources"]),
        },
    }


def write_js(path: Path, header: str, decl: str, obj, compact: bool = False) -> None:
    dumped = (
        json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        if compact
        else json.dumps(obj, ensure_ascii=False, indent=2)
    )
    content = header.rstrip() + "\n\n" + f"const {decl} = " + dumped + ";\n"
    path.write_text(content, encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)} ({path.stat().st_size / 1024:.1f} KB)")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Generátor datových JS modulů pro web České Petrovice")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Ověří resolve_pracovni_dir() a načtení vstupů bez zápisu do data/*.js",
    )
    args = parser.parse_args(argv)

    pracovni_dir = resolve_pracovni_dir()
    print(f"PRACOVNI_DIR: {pracovni_dir} (exists={pracovni_dir.exists()})")

    c21_by_cp = load_all_1921_sheets()
    if args.check:
        # Read-only kontrola ostatních vstupů bez síťových volání a bez zápisu JS
        domy = load_json("data/domy_1771_1921.json")
        s69 = load_json("pracovni/s1869_sampled.json")["houses"]
        s10 = load_json("pracovni/s1910_complete.json")
        ruian_raw = load_json("pracovni/ruian_622702.json")
        src = load_json("data/archival_sources.json")
        mza = load_json("Soudni pre/data/mza_nalezy.json")
        parish = build_parish_registers()
        parish_nove = build_parish_registers_nove()
        poly2 = fit_poly2_3857_to_5514(ruian_raw["buildings"])
        print(
            f"CHECK OK: domy={len(domy.get('houses', []))}, s69={len(s69)}, "
            f"s10_po={len(s10['population']['rows'])}, ruian={len(ruian_raw['buildings'])}, "
            f"sources={len(src['aron_parish_registers'])}, mza={len(mza.get('mza_records_verified_in_aron', []))}, "
            f"parish_entries={len(parish.get('entries', []))}, parish_nove={len(parish_nove.get('entries', []))}, poly2_rmse={poly2['rmseM']} m"
        )
        return

    ku_rings, is_approx, church_coords = fetch_ruian_boundary_and_church()
    houses = build_houses(c21_by_cp, church_coords)
    boundaries = build_boundaries(ku_rings, is_approx, church_coords)
    refs = build_references()
    parish = build_parish_registers()
    parish_nove = build_parish_registers_nove()
    neverejne_obj = build_neverejne_data()

    write_js(
        ROOT / "data" / "houses.js",
        "// Automaticky generováno skriptem tools/build_web_data.py – České Petrovice (170 mapových objektů, sčítání 1869–1921)",
        "housesData",
        houses,
        compact=True,
    )
    write_js(
        ROOT / "data" / "boundaries.js",
        "// Automaticky generováno skriptem tools/build_web_data.py – k.ú. 622702 České Petrovice & CENIA_POLY2",
        "villageBoundariesData",
        boundaries,
    )
    write_js(
        ROOT / "data" / "references.js",
        "// Automaticky generováno skriptem tools/build_web_data.py – Katalog pramenů a citací ČSN ISO 690",
        "referencesData",
        refs,
    )
    write_js(
        ROOT / "data" / "parish_registers.js",
        "// Automaticky generováno skriptem tools/build_web_data.py – Předfarní matriky Českých Petrovic (1591–1784) & metadata 18 svazků",
        "parishRegistersData",
        parish,
        compact=len(parish.get("entries") or []) > 800,
    )
    write_js(
        ROOT / "data" / "parish_registers_nove.js",
        "// Automaticky generováno skriptem tools/build_web_data.py – Nově vytěžené matriky (1703–1942, 13 svazků)",
        "parishRegistersNoveData",
        parish_nove,
        compact=True,
    )
    if neverejne_obj is not None:
        nev_web_dir = ROOT / "neverejne" / "web"
        nev_web_dir.mkdir(parents=True, exist_ok=True)
        write_js(
            nev_web_dir / "neverejne_data.js",
            "// Automaticky generováno skriptem tools/build_web_data.py – NEVEŘEJNÁ DATA (mimo Git, pod ochrannou lhůtou)",
            "neverejneData",
            neverejne_obj,
            compact=True,
        )


if __name__ == "__main__":
    main()
