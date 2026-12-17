#!/usr/bin/env python3
"""
Reusable archival document & OCR preprocessing pipeline for České Petrovice.

Wraps Moravian Library's TužkaOCR CLI (v1.14.0), pypdfium2 (from the tuzkaocr
uv tool virtualenv), DOCX XML extraction, and ImageMagick conversion for .HEIC/.tif
sources into an organized, resumable workflow outputting raw [ocr-draft] staging
files under <main_repo>/pracovni/tuzka_ocr/ (never committed to git).

Usage (Windows, UTF-8 mode recommended):
  python -X utf8 tools/tuzka_ocr_pipeline.py inventory
  python -X utf8 tools/tuzka_ocr_pipeline.py extract-docs
  python -X utf8 tools/tuzka_ocr_pipeline.py soupis-1651
  python -X utf8 tools/tuzka_ocr_pipeline.py ocr-collection nemecka-kronika
  python -X utf8 tools/tuzka_ocr_pipeline.py ocr-collection farni-kronika
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".heic", ".webp"}
SUPPORTED_DIRECT_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
CONVERT_EXTS = {".heic", ".tif", ".tiff"}

HIT_PATTERN = re.compile(
    r"(petrovic\w*|petersdorf\w*|b[öo]hm\w*\s*peters\w*|česk\w*\s*petrov\w*|"
    r"sup[íi]\s*hora|z[öo]llnei|celln\w*|celn\w*|kl[áa]šterec\s+nad\s+orlic\w*|"
    r"pastvin\w*|mladkov\w*|geiersberg|geyersberg|kyšperk\w*|kysperk\w*|"
    r"adamov\w*|vlčkovic\w*|neko[řr]\w*|bartošovic\w*|batzdorf|"
    r"čih[áa]k\w*|tschihak)",
    re.IGNORECASE,
)

# Registers in Matriky - České Petrovice already 100% transcribed in repository
TRANSCRIBED_MATRIKA_PREFIXES = (
    "2-8336",
    "83-1",
    "83-2",
    "109-1",
    "109-2",
    "23-1",
)

TRANSCRIBED_MATRIKA_FOLDER_PATTERNS = (
    re.compile(r"bartošovice.*1597", re.IGNORECASE),
    re.compile(r"lukavice.*1646.*1671", re.IGNORECASE),
    re.compile(r"lukavice.*1672.*1702", re.IGNORECASE),
    re.compile(r"neko[řr].*\bN\b.*1705.*1753", re.IGNORECASE),
    re.compile(r"neko[řr].*\bN\b.*1753.*1769", re.IGNORECASE),
    re.compile(r"české\s+petrovice.*\bN\b.*1770.*1784", re.IGNORECASE),
)


def fix_cp1250_mojibake(text: str) -> str:
    """Repair Czech PDF text extracted as Latin-1 instead of Windows-1250."""
    if not text:
        return text
    if any(ch in text for ch in ("ø", "è", "ì", "ù", "ò", "¾", "¹", "»", "¦")):
        try:
            return text.encode("latin-1", errors="replace").decode("cp1250", errors="replace")
        except Exception:
            return text
    return text


@dataclasses.dataclass(frozen=True)
class CollectionSpec:
    name: str
    rel_dir: str
    tier: int
    description: str
    default_domain: str = "handwritten"
    orientation: str = "off"
    include_exts: tuple[str, ...] = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".heic")
    exclude_substrings: tuple[str, ...] = ()
    subdir_prefix: str | None = None


COLLECTIONS: dict[str, CollectionSpec] = {
    "nemecka-kronika": CollectionSpec(
        name="nemecka-kronika",
        rel_dir="České Petrovice - originál Německá kronika/České Petrovice - originál Německá kronika",
        tier=1,
        description="Obecní německá pamětní kniha (001-006 print/Fraktur, 007-164 Kurrent)",
        default_domain="handwritten",
    ),
    "farni-kronika": CollectionSpec(
        name="farni-kronika",
        rel_dir="České Petrovice - Farní konika/České Petrovice - Farní konika",
        tier=1,
        description="Farní kronika České Petrovice (221 str., německý kurent)",
        default_domain="handwritten",
    ),
    "recepty": CollectionSpec(
        name="recepty",
        rel_dir="Německé recepty České Petrovice/Německé recepty České Petrovice",
        tier=1,
        description="Rukopisná sbírka německých receptů (108 str., kurent)",
        default_domain="handwritten",
    ),
    "narodni-archiv": CollectionSpec(
        name="narodni-archiv",
        rel_dir="Národní archív",
        tier=1,
        description="Desky zemské, smlouvy a starší fondy z Národního archivu (JPG + TIF)",
        default_domain="handwritten",
        include_exts=(".jpg", ".jpeg", ".png", ".tif", ".tiff"),
    ),
    "kutna-hora": CollectionSpec(
        name="kutna-hora",
        rel_dir="Archiv Kutná Hora- Mincmistr Jan z Potštejna na Žampachu",
        tier=1,
        description="SOkA Kutná Hora — Jan z Potštejna na Žampachu (HEIC + JPG)",
        default_domain="handwritten",
    ),
    "zamrsk-pozemkove": CollectionSpec(
        name="zamrsk-pozemkove",
        rel_dir="Zámrsk archív/Pozemkové knihy",
        tier=2,
        description="Pozemkové knihy České Petrovice ze SOkA/SOA Zámrsk (509 str., auto-rotace)",
        default_domain="handwritten",
        orientation="auto",
    ),
    "scitani-1869": CollectionSpec(
        name="scitani-1869",
        rel_dir="Sčítací operát - České Petrovice",
        tier=2,
        description="Sčítací operát 1869 (437 snímků)",
        default_domain="handwritten",
        subdir_prefix="S.O. 1869",
    ),
    "scitani-1880": CollectionSpec(
        name="scitani-1880",
        rel_dir="Sčítací operát - České Petrovice",
        tier=2,
        description="Sčítací operát 1880 (424 snímků)",
        default_domain="handwritten",
        subdir_prefix="S.O. 1880",
    ),
    "scitani-1890": CollectionSpec(
        name="scitani-1890",
        rel_dir="Sčítací operát - České Petrovice",
        tier=2,
        description="Sčítací operát 1890 (431 snímků)",
        default_domain="handwritten",
        subdir_prefix="S.O. 1890",
    ),
    "scitani-1900": CollectionSpec(
        name="scitani-1900",
        rel_dir="Sčítací operát - České Petrovice",
        tier=2,
        description="Sčítací operát 1900 (353 snímků)",
        default_domain="handwritten",
        subdir_prefix="S.O. 1900",
    ),
    "matriky-nove": CollectionSpec(
        name="matriky-nove",
        rel_dir="Matriky - České Petrovice",
        tier=3,
        description="Dosud nepřepsané / rozpracované matriční svazky",
        default_domain="handwritten",
    ),
}


def natural_sort_key(s: str) -> list[Any]:
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", s)]


def ascii_slug(text: str, max_len: int = 80) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", norm).strip("._-")
    return slug[:max_len] or "file"


def find_main_repo_root() -> Path:
    worktree_root = Path(__file__).resolve().parent.parent
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--git-common-dir"],
            cwd=str(worktree_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        git_common = Path(res.stdout.strip())
        if not git_common.is_absolute():
            git_common = (worktree_root / git_common).resolve()
        else:
            git_common = git_common.resolve()
        if git_common.name == ".git":
            return git_common.parent
    except Exception:
        pass
    return worktree_root


def resolve_paths(args: argparse.Namespace) -> dict[str, Path]:
    main_repo = find_main_repo_root()
    zdroje_root = Path(args.zdroje_root) if getattr(args, "zdroje_root", None) else (
        main_repo / "zdroje" / "Historie Petrovice 2026"
    )
    output_root = Path(args.output_root) if getattr(args, "output_root", None) else (
        main_repo / "pracovni" / "tuzka_ocr"
    )
    tuzka_exe = Path.home() / ".local" / "bin" / "tuzkaocr.exe"
    if not tuzka_exe.exists():
        found = shutil.which("tuzkaocr")
        if found:
            tuzka_exe = Path(found)

    appdata = Path(os.environ.get("APPDATA", str(Path.home() / "AppData" / "Roaming")))
    tuzka_python = appdata / "uv" / "tools" / "tuzkaocr" / "Scripts" / "python.exe"
    if not tuzka_python.exists():
        localapp = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local")))
        alt = localapp / "uv" / "tools" / "tuzkaocr" / "Scripts" / "python.exe"
        if alt.exists():
            tuzka_python = alt

    magick_exe = Path(r"C:\Users\krapn\AppData\Local\Programs\ImageMagick-7.1.2-Q16-HDRI\magick.exe")
    if not magick_exe.exists():
        found_magick = shutil.which("magick")
        magick_exe = Path(found_magick) if found_magick else magick_exe

    return {
        "main_repo": main_repo,
        "zdroje_root": zdroje_root,
        "output_root": output_root,
        "tuzka_exe": tuzka_exe,
        "tuzka_python": tuzka_python,
        "magick_exe": magick_exe,
    }


def call_pdf_worker(tuzka_python: Path, payload: dict[str, Any]) -> dict[str, Any]:
    """Run PDF inspection/extraction/rendering via the uv tool python (which has pypdfium2)."""
    if not tuzka_python.exists():
        raise RuntimeError(f"TužkaOCR venv Python not found: {tuzka_python}")
    cmd = [str(tuzka_python), "-X", "utf8", str(Path(__file__).resolve()), "--_pdf-worker"]
    res = subprocess.run(
        cmd,
        input=json.dumps(payload, ensure_ascii=False),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode != 0:
        raise RuntimeError(
            f"PDF worker failed (exit {res.returncode}):\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}"
        )
    return json.loads(res.stdout)


def run_pdf_worker_mode() -> int:
    """Internal helper executed under tuzkaocr venv Python where pypdfium2 is installed."""
    import pypdfium2 as pdfium  # type: ignore

    payload = json.loads(sys.stdin.read())
    op = payload["op"]
    pdf_path = Path(payload["pdf_path"])
    doc = pdfium.PdfDocument(str(pdf_path))
    try:
        n_pages = len(doc)
        if op == "inspect":
            sample_indices = sorted({0, n_pages // 2, max(0, n_pages - 1)}) if n_pages else []
            has_text = False
            sample_chars = 0
            for idx in sample_indices:
                tp = doc[idx].get_textpage()
                txt = tp.get_text_range() or ""
                if len(txt.strip()) > 20:
                    has_text = True
                sample_chars += len(txt.strip())
            return_obj = {
                "pages": n_pages,
                "has_text": has_text,
                "sample_chars": sample_chars,
            }
        elif op == "extract":
            out_pages: list[dict[str, Any]] = []
            start_1 = int(payload.get("start_page", 1))
            end_1 = int(payload.get("end_page", n_pages))
            for p_num in range(max(1, start_1), min(n_pages, end_1) + 1):
                tp = doc[p_num - 1].get_textpage()
                txt = tp.get_text_range() or ""
                out_pages.append({"page": p_num, "text": txt})
            return_obj = {"pages": n_pages, "extracted": out_pages}
        elif op == "render":
            import cv2  # type: ignore

            dpi = float(payload.get("dpi", 200))
            scale = dpi / 72.0
            out_dir = Path(payload["out_dir"])
            out_dir.mkdir(parents=True, exist_ok=True)
            prefix = payload.get("prefix", "page")
            pages_1 = [int(x) for x in payload["pages"]]
            rendered: list[dict[str, Any]] = []
            for p_num in pages_1:
                if 1 <= p_num <= n_pages:
                    bitmap = doc[p_num - 1].render(scale=scale)
                    arr = bitmap.to_numpy()
                    if arr.ndim == 3 and arr.shape[2] == 4:
                        arr = arr[:, :, :3]
                    out_file = out_dir / f"{prefix}_{p_num:04d}.png"
                    if not cv2.imwrite(str(out_file), arr):
                        raise RuntimeError(f"cv2.imwrite failed for {out_file}")
                    rendered.append({"page": p_num, "path": str(out_file)})
            return_obj = {"pages": n_pages, "rendered": rendered}
        else:
            raise ValueError(f"Unknown PDF worker op: {op}")
    finally:
        doc.close()

    sys.stdout.write(json.dumps(return_obj, ensure_ascii=False))
    return 0


def is_transcribed_matrika_folder(folder_name: str) -> bool:
    """Check archive signatures and descriptive folder names against transcribed registers."""
    for pref in TRANSCRIBED_MATRIKA_PREFIXES:
        if folder_name == pref or re.match(rf"^{re.escape(pref)}(?:[\s_\-(]|$)", folder_name):
            return True
        if re.search(rf"(?:^|[\s_-]){re.escape(pref)}(?:[\s_\-(.]|$)", folder_name):
            return True
    for pat in TRANSCRIBED_MATRIKA_FOLDER_PATTERNS:
        if pat.search(folder_name):
            return True
    return False


def cmd_inventory(args: argparse.Namespace) -> int:
    paths = resolve_paths(args)
    zdroje_root = paths["zdroje_root"]
    output_root = paths["output_root"]
    output_root.mkdir(parents=True, exist_ok=True)

    if not zdroje_root.exists():
        print(f"ERROR: Source directory not found: {zdroje_root}", file=sys.stderr)
        return 1

    all_files = [p for p in zdroje_root.rglob("*") if p.is_file()]
    ext_counts: dict[str, int] = {}
    total_bytes = 0
    for f in all_files:
        ext = f.suffix.lower() or "<none>"
        ext_counts[ext] = ext_counts.get(ext, 0) + 1
        total_bytes += f.stat().st_size

    top_entries: list[dict[str, Any]] = []
    for entry in sorted(zdroje_root.iterdir(), key=lambda p: natural_sort_key(p.name)):
        if entry.is_file():
            sz = entry.stat().st_size
            item: dict[str, Any] = {
                "name": entry.name,
                "kind": "file",
                "size_mb": round(sz / (1024 * 1024), 2),
                "ext": entry.suffix.lower(),
            }
            if entry.suffix.lower() == ".pdf":
                item["pdf_info"] = call_pdf_worker(
                    paths["tuzka_python"], {"op": "inspect", "pdf_path": str(entry)}
                )
            top_entries.append(item)
        else:
            sub_files = [p for p in entry.rglob("*") if p.is_file()]
            sub_exts: dict[str, int] = {}
            sub_bytes = 0
            pdfs: list[dict[str, Any]] = []
            for sf in sub_files:
                ext = sf.suffix.lower() or "<none>"
                sub_exts[ext] = sub_exts.get(ext, 0) + 1
                sub_bytes += sf.stat().st_size
                if ext == ".pdf":
                    info = call_pdf_worker(
                        paths["tuzka_python"], {"op": "inspect", "pdf_path": str(sf)}
                    )
                    pdfs.append(
                        {
                            "rel_path": sf.relative_to(zdroje_root).as_posix(),
                            "size_mb": round(sf.stat().st_size / (1024 * 1024), 2),
                            **info,
                        }
                    )
            top_entries.append(
                {
                    "name": entry.name,
                    "kind": "directory",
                    "file_count": len(sub_files),
                    "size_mb": round(sub_bytes / (1024 * 1024), 2),
                    "extensions": dict(sorted(sub_exts.items())),
                    "pdfs": pdfs,
                }
            )

    # Detailed Matriky & Scitani subfolder audit
    matriky_root = zdroje_root / "Matriky - České Petrovice"
    matriky_folders: list[dict[str, Any]] = []
    if matriky_root.exists():
        for d in sorted([x for x in matriky_root.iterdir() if x.is_dir()], key=lambda p: natural_sort_key(p.name)):
            imgs = [p for p in d.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
            matriky_folders.append(
                {
                    "folder": d.name,
                    "images": len(imgs),
                    "size_mb": round(sum(p.stat().st_size for p in imgs) / (1024 * 1024), 2),
                    "already_transcribed_in_repo": is_transcribed_matrika_folder(d.name),
                }
            )

    scitani_root = zdroje_root / "Sčítací operát - České Petrovice"
    scitani_folders: list[dict[str, Any]] = []
    if scitani_root.exists():
        for d in sorted([x for x in scitani_root.iterdir() if x.is_dir()], key=lambda p: natural_sort_key(p.name)):
            imgs = [p for p in d.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
            scitani_folders.append(
                {
                    "folder": d.name,
                    "images": len(imgs),
                    "size_mb": round(sum(p.stat().st_size for p in imgs) / (1024 * 1024), 2),
                    "already_transcribed_in_repo": any(y in d.name for y in ("1910", "1921")),
                }
            )

    manifest = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "zdroje_root": str(zdroje_root),
        "output_root": str(output_root),
        "total_files": len(all_files),
        "total_size_gb": round(total_bytes / (1024**3), 3),
        "extensions": dict(sorted(ext_counts.items())),
        "top_level": top_entries,
        "matriky_subfolders": matriky_folders,
        "scitani_subfolders": scitani_folders,
        "collections": {k: dataclasses.asdict(v) for k, v in COLLECTIONS.items()},
    }

    out_json = output_root / "manifest_inventory.json"
    out_json.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Inventarizace dokončena: {manifest['total_files']} souborů ({manifest['total_size_gb']} GB)")
    print(f"Přípony: {manifest['extensions']}")
    print(f"Zapsáno do: {out_json}")
    return 0


def extract_docx_markdown(docx_path: Path) -> str:
    """Extract paragraphs and tables from a .docx file using pure stdlib zipfile + XML."""
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(docx_path, "r") as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find("w:body", ns)
    if body is None:
        return ""

    lines: list[str] = [f"# {docx_path.name}", ""]
    lines.append(f"> `[inv]` Automatická extrakce textu z DOCX (`{docx_path.name}`)")
    lines.append("")

    def para_text(p_elem: ET.Element) -> str:
        parts: list[str] = []
        for elem in p_elem.iter():
            tag = elem.tag.split("}")[-1]
            if tag == "t" and elem.text:
                parts.append(elem.text)
            elif tag == "tab":
                parts.append("\t")
            elif tag in ("br", "cr"):
                parts.append(" ")
        return "".join(parts).strip()

    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            txt = para_text(child)
            if txt:
                lines.append(txt)
                lines.append("")
        elif tag == "tbl":
            rows_md: list[list[str]] = []
            for tr in child.findall("w:tr", ns):
                cells: list[str] = []
                for tc in tr.findall("w:tc", ns):
                    c_parts = [para_text(p) for p in tc.findall(".//w:p", ns)]
                    cells.append(" / ".join(x for x in c_parts if x).replace("|", "\\|"))
                if any(cells):
                    rows_md.append(cells)
            if rows_md:
                ncols = max(len(r) for r in rows_md)
                norm_rows = [r + [""] * (ncols - len(r)) for r in rows_md]
                lines.append("| " + " | ".join(norm_rows[0]) + " |")
                lines.append("| " + " | ".join(["---"] * ncols) + " |")
                for r in norm_rows[1:]:
                    lines.append("| " + " | ".join(r) + " |")
                lines.append("")

    return "\n".join(lines)


def collect_pdf_hits(pages_data: list[dict[str, Any]], source_label: str) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for item in pages_data:
        txt = item["text"]
        if not txt:
            continue
        matches = list(HIT_PATTERN.finditer(txt))
        if not matches:
            continue
        snippets: list[str] = []
        seen_spans: list[tuple[int, int]] = []
        for m in matches[:12]:
            s = max(0, m.start() - 100)
            e = min(len(txt), m.end() + 140)
            if any(not (e < prev_s or s > prev_e) for prev_s, prev_e in seen_spans):
                continue
            seen_spans.append((s, e))
            snip = re.sub(r"\s+", " ", txt[s:e]).strip()
            snippets.append(snip)
        hits.append(
            {
                "source": source_label,
                "page": item["page"],
                "match_count": len(matches),
                "terms": sorted({m.group(0) for m in matches}, key=str.lower),
                "snippets": snippets,
            }
        )
    return hits


def run_tuzka_single(
    tuzka_exe: Path,
    src_path: Path,
    out_stem: Path,
    domain: str,
    fmt: str = "txt,page",
    orientation: str = "off",
    pdf_dpi: int | None = None,
) -> tuple[float, str]:
    cmd = [
        str(tuzka_exe),
        str(src_path),
        "--domain",
        domain,
        "--format",
        fmt,
        "--out",
        str(out_stem),
    ]
    if orientation != "off":
        cmd.extend(["--orientation", orientation])
    if pdf_dpi is not None:
        cmd.extend(["--pdf-dpi", str(pdf_dpi)])
    t0 = time.perf_counter()
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    dt_sec = time.perf_counter() - t0
    if res.returncode != 0:
        raise RuntimeError(
            f"tuzkaocr failed for {src_path} (exit {res.returncode}):\n{res.stdout}\n{res.stderr}"
        )
    return dt_sec, res.stdout


def cmd_extract_docs(args: argparse.Namespace) -> int:
    paths = resolve_paths(args)
    zdroje_root = paths["zdroje_root"]
    out_dir = paths["output_root"] / "docs_extracted"
    out_dir.mkdir(parents=True, exist_ok=True)
    stage_dir = paths["output_root"] / "_staging" / "docs"
    stage_dir.mkdir(parents=True, exist_ok=True)

    manifest_items: list[dict[str, Any]] = []

    # 1. Desky zemske DOCX
    docx_path = zdroje_root / "Národní archív" / "Desky zemské - rejstříky.docx"
    if docx_path.exists():
        md_text = extract_docx_markdown(docx_path)
        out_md = out_dir / "desky_zemske_rejstriky.md"
        out_md.write_text(md_text, encoding="utf-8")
        manifest_items.append({"source": str(docx_path), "output": str(out_md), "chars": len(md_text)})
        print(f"[DOCX] {docx_path.name} -> {out_md.name} ({len(md_text)} chars)")

    # 2. Text-layer PDFs
    pdf_targets: list[tuple[Path, str, bool]] = []
    ap_dir = zdroje_root / "AP_VS_Kysperk_23-11-2026"
    if ap_dir.exists():
        for p in sorted(ap_dir.glob("*.pdf"), key=lambda x: natural_sort_key(x.name)):
            slug = ascii_slug(p.stem, 50)
            pdf_targets.append((p, slug, True))

    freie = zdroje_root / "Freie Schul-Zeitung.pdf"
    if freie.exists():
        pdf_targets.append((freie, "freie_schul_zeitung", True))

    scitani_dir = zdroje_root / "Sčítací operát - České Petrovice"
    if scitani_dir.exists():
        for p in sorted(scitani_dir.glob("*.pdf"), key=lambda x: natural_sort_key(x.name)):
            if "Soupis poddaných" in p.name:
                continue  # Handled by soupis-1651
            slug = ascii_slug(p.stem, 50)
            collect_hits_only = "Palack" in p.name
            pdf_targets.append((p, slug, collect_hits_only or True))

    all_hits: list[dict[str, Any]] = []
    ocr_print_dir = out_dir / "ocr_print"
    for pdf_path, slug, do_hits in pdf_targets:
        res = call_pdf_worker(paths["tuzka_python"], {"op": "extract", "pdf_path": str(pdf_path)})
        pages = res["extracted"]
        total_pages = int(res["pages"])
        interior_pages = pages[1:] if len(pages) > 1 else pages
        interior_avg = sum(len(x["text"].strip()) for x in interior_pages) / max(1, len(interior_pages))

        full_ext = ".txt" if "Palack" in pdf_path.name else ".md"
        out_full = out_dir / f"{slug}{full_ext}"

        if interior_avg < 250 and total_pages > 30:
            # Large scanned inventory (e.g. 0531_1..4 Velkostatek Kyšperk: footer-only text)
            if out_full.exists():
                out_full.unlink()
            manifest_items.append(
                {
                    "source": str(pdf_path),
                    "mode": "scanned_pdf_tier2",
                    "pages": total_pages,
                    "interior_avg_chars": round(interior_avg, 1),
                    "note": "Text layer contains page watermarks/footers only; interior pages are scanned images (Tier-2).",
                }
            )
            print(
                f"[PDF-SCAN-TIER2] {pdf_path.name}: {total_pages} pp (interior avg {interior_avg:.1f} ch -> skipped watermark-only MD)"
            )
            continue

        if interior_avg < 250 and total_pages <= 30:
            # Small scanned print PDF -> OCR interior pages with TužkaOCR --domain default
            p_stage = stage_dir / slug
            p_in = p_stage / "in"
            p_out = p_stage / "out"
            p_save = ocr_print_dir / slug
            p_in.mkdir(parents=True, exist_ok=True)
            p_out.mkdir(parents=True, exist_ok=True)
            p_save.mkdir(parents=True, exist_ok=True)

            p1_txt = pages[0]["text"].strip() if pages else ""
            start_ocr_p = 2 if (len(pages) > 1 and len(p1_txt) >= 150) else 1
            ocr_page_nums = list(range(start_ocr_p, total_pages + 1))

            render_res = call_pdf_worker(
                paths["tuzka_python"],
                {
                    "op": "render",
                    "pdf_path": str(pdf_path),
                    "dpi": 300,
                    "out_dir": str(p_in),
                    "prefix": "pg",
                    "pages": ocr_page_nums,
                },
            )
            cmd = [
                str(paths["tuzka_exe"]),
                str(p_in),
                "--batch",
                "--domain",
                "default",
                "--format",
                "txt,page",
                "--out-dir",
                str(p_out),
                "--workers",
                "3",
                "--ocr-threads",
                "2",
                "--line-workers",
                "2",
            ]
            t0 = time.perf_counter()
            proc = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace")
            elapsed = time.perf_counter() - t0
            if proc.returncode != 0:
                raise RuntimeError(f"tuzkaocr --batch failed on {pdf_path.name} (exit {proc.returncode})")

            ocr_pages_data: list[dict[str, Any]] = []
            if start_ocr_p == 2:
                ocr_pages_data.append({"page": 1, "text": p1_txt})
            for ritem in render_res["rendered"]:
                pnum = ritem["page"]
                stem = f"pg_{pnum:04d}"
                st_txt = p_out / f"{stem}.txt"
                st_xml = p_out / f"{stem}.page.xml"
                if st_txt.exists():
                    shutil.copy2(st_txt, p_save / f"{stem}.txt")
                if st_xml.exists():
                    shutil.copy2(st_xml, p_save / f"{stem}.page.xml")
                txt = st_txt.read_text(encoding="utf-8", errors="replace").strip() if st_txt.exists() else ""
                ocr_pages_data.append({"page": pnum, "text": txt})

            total_chars = sum(len(x["text"]) for x in ocr_pages_data)
            with out_full.open("w", encoding="utf-8") as fh:
                fh.write(f"# {pdf_path.name} (`[ocr-draft / TužkaOCR]`)\n\n")
                fh.write(
                    f"> Tištěný sken převedený přes TužkaOCR (`--domain default`, DPI 300, str. {start_ocr_p}–{total_pages} za `{elapsed:.1f}s`; `{total_chars}` znaků)\n\n"
                )
                for item in ocr_pages_data:
                    tag = "NDK metadata / textová vrstva" if (start_ocr_p == 2 and item["page"] == 1) else "`[ocr-draft / TužkaOCR]`"
                    fh.write(f"## Strana {item['page']} ({tag})\n\n{item['text']}\n\n")

            hits = collect_pdf_hits(ocr_pages_data, pdf_path.name) if do_hits else []
            all_hits.extend(hits)
            manifest_items.append(
                {
                    "source": str(pdf_path),
                    "mode": "tuzkaocr-print-pdf",
                    "output": str(out_full),
                    "pages": total_pages,
                    "ocr_pages": len(ocr_page_nums),
                    "elapsed_s": round(elapsed, 2),
                    "chars": total_chars,
                    "hit_pages": len(hits),
                }
            )
            print(
                f"[PDF-OCR-PRINT] {pdf_path.name}: {len(ocr_page_nums)} pp OCR za {elapsed:.1f}s, "
                f"{total_chars} chars, {len(hits)} hit pages -> {out_full.name}"
            )
            continue

        # Standard text-layer PDF
        total_chars = sum(len(x["text"]) for x in pages)
        is_large = len(pages) > 100
        with out_full.open("w", encoding="utf-8") as fh:
            fh.write(f"# {pdf_path.name}\n\n")
            fh.write(f"> Extrakce textové vrstvy PDF (`{total_pages}` stran, `{total_chars}` znaků)\n\n")
            for item in pages:
                txt = item["text"].strip()
                if txt or not is_large:
                    fh.write(f"## Strana {item['page']}\n\n{txt}\n\n")

        hits = collect_pdf_hits(pages, pdf_path.name) if do_hits else []
        all_hits.extend(hits)
        manifest_items.append(
            {
                "source": str(pdf_path),
                "mode": "pdf-text",
                "output": str(out_full),
                "pages": total_pages,
                "chars": total_chars,
                "hit_pages": len(hits),
            }
        )
        print(
            f"[PDF-TEXT] {pdf_path.name}: {total_pages} pp, {total_chars} chars, "
            f"{len(hits)} hit pages -> {out_full.name}"
        )

    hits_md = out_dir / "petrovice_region_hits_index.md"
    with hits_md.open("w", encoding="utf-8") as fh:
        fh.write("# Rejstřík výskytů: České Petrovice a panství Kyšperk v tištěných/edovaných PDF\n\n")
        fh.write(f"> Vygenerováno: {dt.datetime.now().isoformat(timespec='seconds')} | Celkem stran se shodou: {len(all_hits)}\n\n")
        by_src: dict[str, list[dict[str, Any]]] = {}
        for h in all_hits:
            by_src.setdefault(h["source"], []).append(h)
        for src, items in by_src.items():
            fh.write(f"## {src} ({len(items)} stran)\n\n")
            for h in items:
                terms_s = ", ".join(h["terms"][:8])
                fh.write(f"- **PDF str. {h['page']}** (`{h['match_count']}x`: {terms_s})\n")
                for sn in h["snippets"][:3]:
                    fh.write(f"  - … {sn} …\n")
            fh.write("\n")

    # 3. Administrative NA Prvopis delivery cover letters (skipped for GDPR hygiene)
    na_dir = zdroje_root / "Národní archív"
    prvopis_pdfs = sorted(na_dir.rglob("*.pdf"), key=lambda x: natural_sort_key(x.name)) if na_dir.exists() else []
    old_prvopis_md = out_dir / "narodni_archiv_prvopisy_ocr_draft.md"
    if old_prvopis_md.exists():
        old_prvopis_md.unlink()
    for p_pdf in prvopis_pdfs:
        rel_pdf = p_pdf.relative_to(zdroje_root).as_posix()
        manifest_items.append(
            {
                "source": rel_pdf,
                "mode": "skipped_gdpr_admin_cover_letter",
                "note": "Moderní průvodní dopis Národního archivu (2023) — vynecháno kvůli ochraně osobních údajů.",
            }
        )
        print(f"[SKIP-GDPR] {rel_pdf} (průvodní dopis NA)")

    shutil.rmtree(stage_dir, ignore_errors=True)
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
                "items": manifest_items,
                "hits_index": str(hits_md),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Extrakce dokumentů dokončena -> {out_dir}")
    return 0


def parse_header_page_number(txt: str) -> tuple[int | None, bool]:
    """Extract likely printed book page number from top lines + Petrowic/Petersdorf mention."""
    lines = [l.strip() for l in txt.splitlines() if l.strip()]
    head_lines = lines[:12]
    nums: list[int] = []
    for l in head_lines:
        for m in re.finditer(r"\b(\d{1,4})\b", l):
            val = int(m.group(1))
            # Skip years like 1651 / 1998 and keep realistic book page numbers
            if 1 <= val <= 1600 and not (1640 <= val <= 1660) and val < 1900:
                nums.append(val)
    has_petrovice = bool(re.search(r"petrowi[ct]z|petrovi[ct]|petersd|geyer|kyšp", txt, re.IGNORECASE))
    # Prefer standalone small numbers in top 5 lines
    for l in lines[:5]:
        if re.fullmatch(r"[-—\s]*\d{1,4}[-—\s]*", l):
            val = int(re.sub(r"\D", "", l))
            if 1 <= val <= 1600:
                return val, has_petrovice
    return (nums[0] if nums else None), has_petrovice


def cmd_soupis_1651(args: argparse.Namespace) -> int:
    paths = resolve_paths(args)
    zdroje_root = paths["zdroje_root"]
    scitani_dir = zdroje_root / "Sčítací operát - České Petrovice"
    pdfs = list(scitani_dir.glob("*Soupis poddaných*.pdf"))
    if not pdfs:
        print("ERROR: Soupis poddaných 1651 PDF not found.", file=sys.stderr)
        return 1
    pdf_path = pdfs[0]

    out_dir = paths["output_root"] / "soupis_1651"
    pages_dir = out_dir / "pages"
    probe_dir = paths["output_root"] / "_staging" / "soupis_probe"
    out_dir.mkdir(parents=True, exist_ok=True)
    pages_dir.mkdir(parents=True, exist_ok=True)
    probe_dir.mkdir(parents=True, exist_ok=True)

    target_start = args.book_start
    target_end = args.book_end

    print(f"Vyhledávám knižní strany {target_start}-{target_end} v {pdf_path.name}...")
    ext_res = call_pdf_worker(paths["tuzka_python"], {"op": "extract", "pdf_path": str(pdf_path)})
    total_pdf_pages = int(ext_res["pages"])
    pdf_texts: dict[int, str] = {}
    matched_pdf_pages: list[int] = []
    for item in ext_res["extracted"]:
        pnum = int(item["page"])
        fixed = fix_cp1250_mojibake(item["text"]).strip()
        pdf_texts[pnum] = fixed
        if fixed:
            first_tok = fixed.splitlines()[0].strip().split()[0] if fixed.splitlines() and fixed.splitlines()[0].strip() else ""
            if first_tok.isdigit() and target_start <= int(first_tok) <= target_end:
                matched_pdf_pages.append(pnum)

    if matched_pdf_pages:
        pdf_start = max(1, min(matched_pdf_pages) - args.buffer)
        pdf_end = min(total_pdf_pages, max(matched_pdf_pages) + args.buffer)
        locate_mode = "text-layer-cp1250"
    else:
        # Fallback if text layer doesn't contain numeric headers
        pdf_start = max(1, target_start + 1 - args.buffer)
        pdf_end = min(total_pdf_pages, target_end + 1 + args.buffer)
        locate_mode = "offset-fallback"

    target_pdf_pages = list(range(pdf_start, pdf_end + 1))
    print(
        f"Nalezen rozsah ({locate_mode}): PDF strany {pdf_start}..{pdf_end} -> "
        f"renderuji {args.dpi} DPI a spouštím TužkaOCR (--domain default)..."
    )

    render_res = call_pdf_worker(
        paths["tuzka_python"],
        {
            "op": "render",
            "pdf_path": str(pdf_path),
            "dpi": args.dpi,
            "out_dir": str(pages_dir),
            "prefix": "soupis1651",
            "pages": target_pdf_pages,
        },
    )

    # Batch OCR rendered PNGs (pure ASCII path)
    ocr_cmd = [
        str(paths["tuzka_exe"]),
        str(pages_dir),
        "--batch",
        "--domain",
        "default",
        "--format",
        "txt,page",
        "--out-dir",
        str(pages_dir),
        "--workers",
        "3",
        "--ocr-threads",
        "2",
        "--line-workers",
        "2",
    ]
    t0 = time.perf_counter()
    ocr_proc = subprocess.run(ocr_cmd, text=True, encoding="utf-8", errors="replace")
    ocr_elapsed = time.perf_counter() - t0
    if ocr_proc.returncode != 0:
        print(f"ERROR: tuzkaocr --batch failed on soupis-1651 (exit {ocr_proc.returncode})", file=sys.stderr)
        return ocr_proc.returncode

    page_results: list[dict[str, Any]] = []
    md_lines: list[str] = [
        "# Soupis poddaných podle víry 1651 — Hradecko-Bydžovsko",
        "",
        f"> **Zdroj:** `{pdf_path.name}` ({total_pdf_pages} stran PDF)",
        f"> **Cílové knižní strany:** {target_start}–{target_end} (*Petrovice český* / panství Kyšperk)",
        f"> **Extrahovaný PDF rozsah:** strany `{pdf_start}`–`{pdf_end}` (DPI {args.dpi}, batch TužkaOCR za `{ocr_elapsed:.1f}s`)",
        "> **Metodika:** Každá strana obsahuje (A) opravenou textovou vrstvu edice `[ed]` (rekonstrukce Windows-1250) a (B) kontrolní výstup TužkaOCR `[ocr-draft / TužkaOCR]` z 300 DPI PNG.",
        "",
    ]

    for ritem in render_res["rendered"]:
        pdf_p = ritem["page"]
        png_p = Path(ritem["path"])
        txt_p = pages_dir / f"soupis1651_{pdf_p:04d}.txt"
        ocr_txt = txt_p.read_text(encoding="utf-8", errors="replace").strip() if txt_p.exists() else ""
        ed_txt = pdf_texts.get(pdf_p, "").strip()
        book_num, has_pet = parse_header_page_number(ed_txt or ocr_txt)
        page_results.append(
            {
                "pdf_page": pdf_p,
                "detected_book_page": book_num,
                "has_petrovice": has_pet,
                "png": str(png_p),
                "txt": str(txt_p),
                "ed_chars": len(ed_txt),
                "ocr_chars": len(ocr_txt),
            }
        )
        md_lines.append(
            f"## PDF str. {pdf_p} (knižní str.: {book_num or '?'}, shoda Petrovice: {'ANO' if has_pet else 'ne'})"
        )
        md_lines.append("")
        md_lines.append(f"### A) Textová vrstva edice (`[ed]`, opraveno z Windows-1250, {len(ed_txt)} zn.)")
        md_lines.append("")
        md_lines.append("```text")
        md_lines.append(ed_txt)
        md_lines.append("```")
        md_lines.append("")
        md_lines.append(f"### B) Kontrolní přepis TužkaOCR (`[ocr-draft / TužkaOCR]`, {len(ocr_txt)} zn.)")
        md_lines.append("")
        md_lines.append("```text")
        md_lines.append(ocr_txt)
        md_lines.append("```")
        md_lines.append("")

    shutil.rmtree(probe_dir, ignore_errors=True)
    draft_md = out_dir / "soupis_1651_petrovice_ocr_draft.md"
    draft_md.write_text("\n".join(md_lines), encoding="utf-8")

    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
                "pdf_path": str(pdf_path),
                "target_book_pages": f"{target_start}-{target_end}",
                "locate_mode": locate_mode,
                "pdf_range": [pdf_start, pdf_end],
                "ocr_elapsed_s": round(ocr_elapsed, 2),
                "pages": page_results,
                "draft_md": str(draft_md),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Soupis 1651 hotov za {ocr_elapsed:.1f}s -> {draft_md}")
    return 0


def determine_page_domain(spec: CollectionSpec, rel_path: str) -> tuple[str, str]:
    if spec.name == "nemecka-kronika":
        m = re.search(r"(\d{3})\.(?:jpg|jpeg)$", rel_path, re.IGNORECASE)
        if m and int(m.group(1)) <= 6:
            return "default", spec.orientation
        return "handwritten", spec.orientation
    return spec.default_domain, spec.orientation


def stage_image_ascii(
    src_path: Path, dst_path: Path, magick_exe: Path
) -> None:
    ext = src_path.suffix.lower()
    if ext in SUPPORTED_DIRECT_EXTS:
        shutil.copy2(src_path, dst_path)
    elif ext in CONVERT_EXTS:
        if not magick_exe.exists():
            raise RuntimeError(f"ImageMagick not found for converting {src_path}: {magick_exe}")
        cmd = [str(magick_exe), str(src_path), "-auto-orient", "-quality", "95", str(dst_path)]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0 or not dst_path.exists():
            raise RuntimeError(
                f"ImageMagick conversion failed for {src_path}: {res.stdout}\n{res.stderr}"
            )
    else:
        raise RuntimeError(f"Unsupported extension: {src_path}")


def run_collection_once(
    spec: CollectionSpec,
    paths: dict[str, Path],
    workers: int,
    ocr_threads: int,
    line_workers: int,
    chunk_size: int,
    max_pages: int | None,
    force: bool,
    subdir_filter: str | None,
) -> int:
    src_dir = paths["zdroje_root"] / spec.rel_dir
    if not src_dir.exists():
        print(f"ERROR: Collection directory missing: {src_dir}", file=sys.stderr)
        return 1

    if subdir_filter:
        vol_slug = ascii_slug(subdir_filter, 65)
        out_dir = paths["output_root"] / spec.name / vol_slug
        stage_root = paths["output_root"] / "_staging" / spec.name / vol_slug
        draft_filename = f"{vol_slug}_ocr_draft.md"
    else:
        out_dir = paths["output_root"] / spec.name
        stage_root = paths["output_root"] / "_staging" / spec.name
        draft_filename = f"{spec.name.replace('-', '_')}_ocr_draft.md"
    pages_dir = out_dir / "pages"
    out_dir.mkdir(parents=True, exist_ok=True)
    pages_dir.mkdir(parents=True, exist_ok=True)

    # Gather eligible files
    files: list[Path] = []
    for p in src_dir.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix.lower() not in spec.include_exts:
            continue
        rel_posix = p.relative_to(src_dir).as_posix()
        top_sub = rel_posix.split("/")[0]
        if spec.subdir_prefix and not top_sub.startswith(spec.subdir_prefix):
            continue
        if spec.name == "matriky-nove":
            if is_transcribed_matrika_folder(top_sub):
                continue
        if subdir_filter and subdir_filter.lower() not in rel_posix.lower():
            continue
        files.append(p)

    files.sort(key=lambda p: natural_sort_key(p.relative_to(src_dir).as_posix()))
    if max_pages is not None:
        files = files[:max_pages]

    if not files:
        print(f"[{spec.name}] Žádné soubory ke zpracování.")
        return 0

    # Group pending files by (domain, orientation) while keeping manifest records for all
    records: list[dict[str, Any]] = []
    pending_by_cfg: dict[tuple[str, str], list[dict[str, Any]]] = {}

    for idx, src_p in enumerate(files, 1):
        rel_posix = src_p.relative_to(src_dir).as_posix()
        domain, orient = determine_page_domain(spec, rel_posix)
        out_stem_name = f"{idx:04d}__{ascii_slug(rel_posix.replace('/', '__'), 95)}"
        out_txt = pages_dir / f"{out_stem_name}.txt"
        out_xml = pages_dir / f"{out_stem_name}.page.xml"
        rec = {
            "index": idx,
            "rel_path": rel_posix,
            "src_path": str(src_p),
            "size_bytes": src_p.stat().st_size,
            "domain": domain,
            "orientation": orient,
            "out_stem": out_stem_name,
            "out_txt": str(out_txt),
            "out_xml": str(out_xml),
        }
        records.append(rec)
        already_done = (not force) and out_txt.exists() and out_xml.exists() and out_txt.stat().st_size > 0
        if not already_done:
            pending_by_cfg.setdefault((domain, orient), []).append(rec)

    skipped = len(records) - sum(len(v) for v in pending_by_cfg.values())
    total_pending = sum(len(v) for v in pending_by_cfg.values())
    print(
        f"[{spec.name}] Celkem {len(records)} stran | přeskočeno (hotovo): {skipped} | "
        f"ke zpracování: {total_pending} | workers={workers}, ocr-threads={ocr_threads}, line-workers={line_workers}"
    )

    batch_timings: list[dict[str, Any]] = []
    shutil.rmtree(stage_root, ignore_errors=True)

    eff_chunk_size = max(1, int(chunk_size))
    for (domain, orient), group in pending_by_cfg.items():
        cfg_tag = f"{domain}_{orient}"
        chunks = [group[i : i + eff_chunk_size] for i in range(0, len(group), eff_chunk_size)]
        num_chunks = len(chunks)

        for chunk_idx, chunk in enumerate(chunks, 1):
            chunk_tag = f"{cfg_tag}_chunk{chunk_idx}"
            in_stage = stage_root / chunk_tag / "in"
            out_stage = stage_root / chunk_tag / "out"
            in_stage.mkdir(parents=True, exist_ok=True)
            out_stage.mkdir(parents=True, exist_ok=True)

            print(
                f"  -> Připravuji dávku '{cfg_tag}' chunk {chunk_idx}/{num_chunks} "
                f"({len(chunk)} stránek)..."
            )
            stage_map: list[tuple[dict[str, Any], str]] = []
            for rec in chunk:
                src_p = Path(rec["src_path"])
                stage_stem = f"p{rec['index']:05d}"
                dst_ext = ".jpg" if src_p.suffix.lower() in CONVERT_EXTS else (
                    ".png" if src_p.suffix.lower() == ".png" else ".jpg"
                )
                dst_p = in_stage / f"{stage_stem}{dst_ext}"
                stage_image_ascii(src_p, dst_p, paths["magick_exe"])
                stage_map.append((rec, stage_stem))

            cmd = [
                str(paths["tuzka_exe"]),
                str(in_stage),
                "--batch",
                "--domain",
                domain,
                "--format",
                "txt,page",
                "--out-dir",
                str(out_stage),
                "--workers",
                str(workers),
                "--ocr-threads",
                str(ocr_threads),
                "--line-workers",
                str(line_workers),
            ]
            if orient != "off":
                cmd.extend(["--orientation", orient])

            print(
                f"  -> Spouštím TužkaOCR --batch chunk {chunk_idx}/{num_chunks} "
                f"({len(chunk)} stran, domain={domain}, orient={orient})..."
            )
            t0 = time.perf_counter()
            proc = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace")
            elapsed = time.perf_counter() - t0
            if proc.returncode != 0:
                print(
                    f"ERROR: tuzkaocr --batch exited {proc.returncode} on {spec.name}/{chunk_tag}",
                    file=sys.stderr,
                )
                return proc.returncode

            for rec, stage_stem in stage_map:
                st_txt = out_stage / f"{stage_stem}.txt"
                st_xml = out_stage / f"{stage_stem}.page.xml"
                if st_txt.exists():
                    shutil.move(str(st_txt), rec["out_txt"])
                if st_xml.exists():
                    shutil.move(str(st_xml), rec["out_xml"])

            shutil.rmtree(stage_root / chunk_tag, ignore_errors=True)
            per_page = elapsed / max(1, len(chunk))
            batch_timings.append(
                {
                    "config": cfg_tag,
                    "chunk": f"{chunk_idx}/{num_chunks}",
                    "pages": len(chunk),
                    "elapsed_s": round(elapsed, 2),
                    "sec_per_page": round(per_page, 2),
                }
            )
            print(
                f"  <- Chunk {chunk_idx}/{num_chunks} ('{cfg_tag}') hotov za {elapsed:.1f}s "
                f"({per_page:.2f} s/strana)"
            )

    shutil.rmtree(stage_root, ignore_errors=True)

    # Merge into <collection>_ocr_draft.md and update manifest.json
    low_char_pages: list[str] = []
    total_chars = 0
    md_parts: list[str] = [
        f"# {spec.name} — `{spec.description}` (`[ocr-draft / TužkaOCR]`)",
        "",
        f"> **Zdroj:** `{src_dir}`",
        f"> **Datum zpracování:** {dt.datetime.now().isoformat(timespec='seconds')}",
        f"> **Počet stran:** {len(records)} | **Epistemický status:** `[ocr-draft / TužkaOCR]` (hrubý strojový přepis, není určen k přímé publikaci bez revize originálu Neonem/Sonnetem/člověkem)",
        "",
    ]

    for rec in records:
        txt_p = Path(rec["out_txt"])
        txt = txt_p.read_text(encoding="utf-8", errors="replace").strip() if txt_p.exists() else ""
        rec["chars"] = len(txt)
        total_chars += len(txt)
        if len(txt) < 50:
            low_char_pages.append(f"{rec['rel_path']} ({len(txt)} zn.)")

    md_parts.append(f"- **Celkem extrahováno znaků:** `{total_chars}`")
    if batch_timings:
        timing_str = "; ".join(
            f"{b['config']}: {b['pages']} pp za {b['elapsed_s']}s ({b['sec_per_page']} s/str.)"
            for b in batch_timings
        )
        md_parts.append(f"- **Naměřený výkon:** {timing_str}")
    if low_char_pages:
        md_parts.append(
            f"- **Strany s < 50 znaky ({len(low_char_pages)}× — obálky, prázdné strany nebo kandidáti na ruční čtení):** "
            + ", ".join(low_char_pages[:25])
            + (" …" if len(low_char_pages) > 25 else "")
        )
    md_parts.extend(["", "---", ""])

    for rec in records:
        txt_p = Path(rec["out_txt"])
        txt = txt_p.read_text(encoding="utf-8", errors="replace").strip() if txt_p.exists() else ""
        md_parts.append(
            f"## [{rec['index']:04d}] `{rec['rel_path']}` "
            f"(`{rec['domain']}`, `{rec['orientation']}`, `{rec['chars']}` zn.)"
        )
        md_parts.append("")
        md_parts.append("```text")
        md_parts.append(txt)
        md_parts.append("```")
        md_parts.append("")

    draft_md = out_dir / draft_filename
    draft_md.write_text("\n".join(md_parts), encoding="utf-8")

    manifest = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "collection": dataclasses.asdict(spec),
        "total_pages": len(records),
        "total_chars": total_chars,
        "low_char_pages_count": len(low_char_pages),
        "batch_timings": batch_timings,
        "draft_md": str(draft_md),
        "pages": records,
    }
    manifest_p = out_dir / "manifest.json"
    manifest_p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{spec.name}] Hotovo: {len(records)} stran, {total_chars} znaků -> {draft_md}")
    return 0


def cmd_ocr_kysperk_inventory(args: argparse.Namespace) -> int:
    paths = resolve_paths(args)
    ap_dir = paths["zdroje_root"] / "AP_VS_Kysperk_23-11-2026"
    if not ap_dir.exists():
        print(f"ERROR: Inventory PDF directory not found: {ap_dir}", file=sys.stderr)
        return 1

    pdfs = sorted(ap_dir.glob("*.pdf"), key=lambda x: natural_sort_key(x.name))
    if not pdfs:
        print(f"ERROR: No PDFs found in {ap_dir}", file=sys.stderr)
        return 1

    base_out = paths["output_root"] / "velkostatek-kysperk"
    base_out.mkdir(parents=True, exist_ok=True)
    eff_chunk_size = max(1, int(args.chunk_size))

    all_hits: list[dict[str, Any]] = []
    vol_summaries: list[dict[str, Any]] = []

    for pdf_path in pdfs:
        vol_slug = ascii_slug(pdf_path.stem, 55)
        vol_dir = base_out / vol_slug
        pages_dir = vol_dir / "pages"
        stage_root = paths["output_root"] / "_staging" / "velkostatek-kysperk" / vol_slug
        vol_dir.mkdir(parents=True, exist_ok=True)
        pages_dir.mkdir(parents=True, exist_ok=True)

        info = call_pdf_worker(paths["tuzka_python"], {"op": "inspect", "pdf_path": str(pdf_path)})
        total_pages = int(info["pages"])
        pending_pages: list[int] = []
        for pnum in range(1, total_pages + 1):
            t_p = pages_dir / f"p_{pnum:04d}.txt"
            x_p = pages_dir / f"p_{pnum:04d}.page.xml"
            done = (not args.force) and t_p.exists() and x_p.exists() and t_p.stat().st_size > 0
            if not done:
                pending_pages.append(pnum)

        print(
            f"[velkostatek-kysperk/{vol_slug}] {total_pages} stran | hotovo: {total_pages - len(pending_pages)} | "
            f"ke zpracování: {len(pending_pages)} (DPI {args.dpi}, chunk={eff_chunk_size})"
        )

        shutil.rmtree(stage_root, ignore_errors=True)
        batch_timings: list[dict[str, Any]] = []
        chunks = [pending_pages[i : i + eff_chunk_size] for i in range(0, len(pending_pages), eff_chunk_size)]
        for c_idx, chunk_pages in enumerate(chunks, 1):
            in_stage = stage_root / f"chunk{c_idx}" / "in"
            out_stage = stage_root / f"chunk{c_idx}" / "out"
            in_stage.mkdir(parents=True, exist_ok=True)
            out_stage.mkdir(parents=True, exist_ok=True)

            print(f"  -> Renderuji chunk {c_idx}/{len(chunks)} ({len(chunk_pages)} stran @ {args.dpi} DPI)...")
            call_pdf_worker(
                paths["tuzka_python"],
                {
                    "op": "render",
                    "pdf_path": str(pdf_path),
                    "dpi": args.dpi,
                    "out_dir": str(in_stage),
                    "prefix": "p",
                    "pages": chunk_pages,
                },
            )
            cmd = [
                str(paths["tuzka_exe"]),
                str(in_stage),
                "--batch",
                "--domain",
                "default",
                "--format",
                "txt,page",
                "--out-dir",
                str(out_stage),
                "--workers",
                str(args.workers),
                "--ocr-threads",
                str(args.ocr_threads),
                "--line-workers",
                str(args.line_workers),
            ]
            t0 = time.perf_counter()
            proc = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace")
            elapsed = time.perf_counter() - t0
            if proc.returncode != 0:
                print(f"ERROR: tuzkaocr failed on {vol_slug} chunk {c_idx}", file=sys.stderr)
                return proc.returncode

            for pnum in chunk_pages:
                stem = f"p_{pnum:04d}"
                st_txt = out_stage / f"{stem}.txt"
                st_xml = out_stage / f"{stem}.page.xml"
                if st_txt.exists():
                    shutil.move(str(st_txt), str(pages_dir / f"{stem}.txt"))
                if st_xml.exists():
                    shutil.move(str(st_xml), str(pages_dir / f"{stem}.page.xml"))

            shutil.rmtree(stage_root / f"chunk{c_idx}", ignore_errors=True)
            per_p = elapsed / max(1, len(chunk_pages))
            batch_timings.append(
                {
                    "chunk": f"{c_idx}/{len(chunks)}",
                    "pages": len(chunk_pages),
                    "elapsed_s": round(elapsed, 2),
                    "sec_per_page": round(per_p, 2),
                }
            )
            print(f"  <- Chunk {c_idx}/{len(chunks)} hotov za {elapsed:.1f}s ({per_p:.2f} s/strana)")

        shutil.rmtree(stage_root, ignore_errors=True)

        pages_data: list[dict[str, Any]] = []
        total_chars = 0
        md_lines = [
            f"# {pdf_path.name} (`[ocr-draft / TužkaOCR]`)",
            "",
            f"> Inventář Velkostatku Kyšperk (`NAD 352`), převedeno přes TužkaOCR (`--domain default`, `{args.dpi} DPI`, `{total_pages}` stran).",
            "",
        ]
        for pnum in range(1, total_pages + 1):
            t_p = pages_dir / f"p_{pnum:04d}.txt"
            txt = t_p.read_text(encoding="utf-8", errors="replace").strip() if t_p.exists() else ""
            total_chars += len(txt)
            pages_data.append({"page": pnum, "text": txt})
            md_lines.append(f"## PDF str. {pnum} (`{len(txt)}` zn.)")
            md_lines.append("")
            md_lines.append("```text")
            md_lines.append(txt)
            md_lines.append("```")
            md_lines.append("")

        vol_draft = vol_dir / f"{vol_slug}_ocr_draft.md"
        vol_draft.write_text("\n".join(md_lines), encoding="utf-8")

        vol_hits = collect_pdf_hits(pages_data, pdf_path.name)
        all_hits.extend(vol_hits)
        vol_manifest = {
            "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
            "source_pdf": str(pdf_path),
            "vol_slug": vol_slug,
            "total_pages": total_pages,
            "total_chars": total_chars,
            "hit_pages": len(vol_hits),
            "batch_timings": batch_timings,
            "draft_md": str(vol_draft),
        }
        (vol_dir / "manifest.json").write_text(
            json.dumps(vol_manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        vol_summaries.append(vol_manifest)
        print(f"[{vol_slug}] Hotovo: {total_pages} str., {total_chars} zn., {len(vol_hits)} hit stran")

    hits_md = base_out / "velkostatek_kysperk_petrovice_hits.md"
    with hits_md.open("w", encoding="utf-8") as fh:
        fh.write("# Inventář Velkostatku Kyšperk (NAD 352) — Výskyty Českých Petrovic a okolí (`[ocr-draft / TužkaOCR]`)\n\n")
        fh.write(f"> Vygenerováno: {dt.datetime.now().isoformat(timespec='seconds')} | Stran se shodou napříč 4 svazky: {len(all_hits)}\n\n")
        by_src: dict[str, list[dict[str, Any]]] = {}
        for h in all_hits:
            by_src.setdefault(h["source"], []).append(h)
        for src, items in by_src.items():
            fh.write(f"## {src} ({len(items)} stran se shodou)\n\n")
            for h in items:
                terms_s = ", ".join(h["terms"][:10])
                fh.write(f"- **PDF str. {h['page']}** (`{h['match_count']}x`: {terms_s})\n")
                for sn in h["snippets"][:3]:
                    fh.write(f"  - … {sn} …\n")
            fh.write("\n")

    (base_out / "manifest.json").write_text(
        json.dumps(
            {
                "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
                "volumes": vol_summaries,
                "hits_md": str(hits_md),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Inventář Velkostatku Kyšperk dokončen -> {hits_md}")
    return 0


def cmd_ocr_collection(args: argparse.Namespace) -> int:
    paths = resolve_paths(args)
    if args.collection == "all-tier1":
        targets = [c for c in COLLECTIONS.values() if c.tier == 1]
    elif args.collection in COLLECTIONS:
        targets = [COLLECTIONS[args.collection]]
    else:
        print(f"ERROR: Unknown collection '{args.collection}'. Valid: {', '.join(COLLECTIONS)}, all-tier1", file=sys.stderr)
        return 1

    for spec in targets:
        rc = run_collection_once(
            spec=spec,
            paths=paths,
            workers=args.workers,
            ocr_threads=args.ocr_threads,
            line_workers=args.line_workers,
            chunk_size=args.chunk_size,
            max_pages=args.max_pages,
            force=args.force,
            subdir_filter=args.subdir,
        )
        if rc != 0:
            return rc
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="České Petrovice — TužkaOCR & archival preprocessing pipeline"
    )
    p.add_argument("--_pdf-worker", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--zdroje-root", help="Override source folder (default: <main_repo>/zdroje/Historie Petrovice 2026)")
    p.add_argument("--output-root", help="Override output folder (default: <main_repo>/pracovni/tuzka_ocr)")

    sub = p.add_subparsers(dest="command", required=False)

    sub.add_parser("inventory", help="Scan zdroje directory and build manifest_inventory.json")
    sub.add_parser("extract-docs", help="Extract text-layer PDFs, DOCX indexes, and OCR small Prvopis PDFs")

    sp_1651 = sub.add_parser("soupis-1651", help="Locate book pp. 538-542 in Soupis 1651 scan and run TužkaOCR")
    sp_1651.add_argument("--book-start", type=int, default=538)
    sp_1651.add_argument("--book-end", type=int, default=542)
    sp_1651.add_argument("--buffer", type=int, default=1)
    sp_1651.add_argument("--dpi", type=int, default=300)

    sp_ocr = sub.add_parser("ocr-collection", help="Run resumable batched TužkaOCR on a collection")
    sp_ocr.add_argument("collection", help=f"Collection name ({', '.join(COLLECTIONS)}, or all-tier1)")
    sp_ocr.add_argument("--workers", type=int, default=3, help="Parallel TužkaOCR page workers (default: 3)")
    sp_ocr.add_argument("--ocr-threads", type=int, default=2, help="ONNX intra-op threads per worker (default: 2)")
    sp_ocr.add_argument("--line-workers", type=int, default=2, help="Line OCR threads per page (default: 2)")
    sp_ocr.add_argument("--chunk-size", type=int, default=100, help="Checkpoint batch chunk size (default: 100)")
    sp_ocr.add_argument("--max-pages", type=int, default=None, help="Limit pages for test runs")
    sp_ocr.add_argument("--subdir", type=str, default=None, help="Optional relative-path substring filter")
    sp_ocr.add_argument("--force", action="store_true", help="Re-OCR already completed pages")

    sp_kys = sub.add_parser("ocr-kysperk-inventory", help="OCR scanned AP_VS_Kysperk_23-11-2026 PDFs (0531_1..4)")
    sp_kys.add_argument("--dpi", type=int, default=220, help="PDF render DPI (default: 220)")
    sp_kys.add_argument("--workers", type=int, default=3, help="Parallel TužkaOCR page workers (default: 3)")
    sp_kys.add_argument("--ocr-threads", type=int, default=2, help="ONNX intra-op threads per worker (default: 2)")
    sp_kys.add_argument("--line-workers", type=int, default=2, help="Line OCR threads per page (default: 2)")
    sp_kys.add_argument("--chunk-size", type=int, default=100, help="Checkpoint batch chunk size (default: 100)")
    sp_kys.add_argument("--force", action="store_true", help="Re-OCR already completed pages")

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args._pdf_worker:
        return run_pdf_worker_mode()
    if not args.command:
        parser.print_help()
        return 0
    if args.command == "inventory":
        return cmd_inventory(args)
    if args.command == "extract-docs":
        return cmd_extract_docs(args)
    if args.command == "soupis-1651":
        return cmd_soupis_1651(args)
    if args.command == "ocr-collection":
        return cmd_ocr_collection(args)
    if args.command == "ocr-kysperk-inventory":
        return cmd_ocr_kysperk_inventory(args)
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
