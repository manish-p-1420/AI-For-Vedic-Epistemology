"""Phase 1a: Parse SARIT TEI-XML corpus into passage records with transliterations.

Reads every APPROVED file from the manifest, extracts leaf-div or paragraph-level
passages, generates IAST/Devanagari/SLP1 forms, and writes a JSON-lines file
(data/processed/passages.jsonl) plus a summary report.

Passage-ID scheme (deterministic, stable across runs):
  {text_id}#{xml_id}           – when TEI xml:id is present
  {text_id}#div{path}          – path is dot-separated child indices (e.g. 0.3.1)
  {text_id}#div{path}/p{k}    – when a leaf div is split into paragraphs

Chunking strategy:
  - Leaf divs (divs with no child divs) are the primary unit.
  - If a leaf div exceeds MAX_CHUNK_CHARS, it is split into its <p> children.
  - If a <p> still exceeds MAX_CHUNK_CHARS, it is split at sentence boundaries.
  - Minimum chunk size is MIN_CHUNK_CHARS; smaller chunks are merged with neighbours.
"""

from __future__ import annotations

import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
MANIFEST_PATH = RAW_DIR / "manifest.json"
OUTPUT_PATH = PROCESSED_DIR / "passages.jsonl"

TEI_NS = "http://www.tei-c.org/ns/1.0"
XML_NS = "http://www.w3.org/XML/1998/namespace"

MAX_CHUNK_CHARS = 3000   # split leaf divs larger than this
MIN_CHUNK_CHARS = 25     # lowered so short canonical sūtras (e.g. NS 1.1.3 at 37 chars) are preserved

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class Passage:
    passage_id: str          # stable unique id
    text_id: str             # from manifest (e.g. "nyaya_sutra_bhasya_sarit")
    source_file: str         # filename
    school: str              # e.g. "Nyaya"
    sub_school: str          # e.g. "Classical Nyaya"
    title: str               # text title
    section_heading: str     # div heading / label
    layer: int               # 0=sutra, 1=bhasya, 2=sub-commentary (heuristic)
    text_iast: str           # original IAST text
    text_devanagari: str     # Devanagari transliteration
    text_slp1: str           # SLP1 transliteration
    char_count: int          # length of text_iast
    word_count: int          # word count of text_iast


# ---------------------------------------------------------------------------
# TEI helpers
# ---------------------------------------------------------------------------

def get_text(el: ET.Element) -> str:
    """Get all text content of an element, excluding editorial notes and apparatus, normalized to Unicode NFC."""
    # Create a copy or filter out apparatus / editorial tags
    parts = []
    for node in el.iter():
        tag = node.tag.split("}")[-1] if "}" in node.tag else node.tag
        # Skip scholarly apparatus, footnotes, and variant readings
        if tag in ("note", "app", "rdg", "bibl"):
            continue
        if node.text:
            parts.append(node.text)
        if node.tail and node != el:
            parts.append(node.tail)
    raw = " ".join("".join(parts).split())
    # Normalise to Unicode NFC (canonical composition) to prevent diacritic splitting
    return unicodedata.normalize("NFC", raw).strip()


def get_xml_id(el: ET.Element) -> str:
    """Return xml:id or empty string."""
    return el.get(f"{{{XML_NS}}}id", el.get("id", ""))


def get_heading(el: ET.Element) -> str:
    """Extract heading from <head> or <label> child."""
    for tag in ("head", "label"):
        child = el.find(f"{{{TEI_NS}}}{tag}")
        if child is not None:
            t = get_text(child).strip()
            if t:
                return t
    return ""


def div_path(el: ET.Element, parent_map: dict) -> str:
    """Build a dot-separated index path from body to this div."""
    parts: list[str] = []
    current = el
    while current in parent_map:
        parent = parent_map[current]
        idx = list(parent).index(current)
        parts.append(str(idx))
        tag = parent.tag.split("}")[-1] if "}" in parent.tag else parent.tag
        if tag == "body":
            break
        current = parent
    parts.reverse()
    return ".".join(parts)


def guess_layer(heading: str, div_type: str) -> int:
    """Heuristic: 0=sūtra/mūla, 1=bhāṣya, 2=sub-commentary/ṭīkā."""
    low = (heading + " " + div_type).lower()
    if any(k in low for k in ("sūtra", "sutra", "mūla", "kārikā", "karika")):
        return 0
    if any(k in low for k in ("bhāṣya", "bhasya", "vṛtti", "vrtti", "bhāṣ")):
        return 1
    if any(k in low for k in ("ṭīkā", "tika", "vārttika", "varttika", "ṭippaṇ")):
        return 2
    return 1  # default: treat as commentary


def split_sentences(text: str) -> list[str]:
    """Split Sanskrit/IAST text at sentence-ish boundaries (double daṇḍa, period, iti)."""
    # Split at ॥, ||, ।, |, or period followed by space
    parts = re.split(r"(?<=[॥\|।\.\?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


# ---------------------------------------------------------------------------
# Transliteration
# ---------------------------------------------------------------------------

def make_transliterations(text_iast: str) -> tuple[str, str]:
    """Return (devanagari, slp1) from IAST input."""
    deva = transliterate(text_iast, sanscript.IAST, sanscript.DEVANAGARI)
    slp1 = transliterate(text_iast, sanscript.IAST, sanscript.SLP1)
    return deva, slp1


# ---------------------------------------------------------------------------
# Core extraction
# ---------------------------------------------------------------------------

def extract_passages(xml_path: Path, meta: dict) -> list[Passage]:
    """Parse one TEI-XML file and return a list of Passage records."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    body = root.find(f".//{{{TEI_NS}}}body")
    if body is None:
        body = root.find(".//body")
    if body is None:
        return []

    # Build parent map for path computation
    parent_map = {c: p for p in root.iter() for c in p}

    text_id = meta["text_id"]
    school = meta.get("school", "")
    sub_school = meta.get("sub_school", "")
    title = meta.get("title", "")

    passages: list[Passage] = []

    # Collect all leaf divs (divs with no child divs)
    leaf_divs: list[ET.Element] = []
    for div in body.iter(f"{{{TEI_NS}}}div"):
        child_divs = div.findall(f"{{{TEI_NS}}}div")
        if len(child_divs) == 0:
            leaf_divs.append(div)

    # Fallback: if no divs at all, treat each <p> in body as a passage
    if not leaf_divs:
        ps = body.findall(f".//{{{TEI_NS}}}p")
        if not ps:
            ps = body.findall(".//p")
        for k, p in enumerate(ps):
            text = get_text(p)
            if len(text) < MIN_CHUNK_CHARS:
                continue
            pid = f"{text_id}#p{k}"
            deva, slp1 = make_transliterations(text)
            passages.append(Passage(
                passage_id=pid, text_id=text_id, source_file=meta["filename"],
                school=school, sub_school=sub_school, title=title,
                section_heading="", layer=1,
                text_iast=text, text_devanagari=deva, text_slp1=slp1,
                char_count=len(text), word_count=len(text.split()),
            ))
        return passages

    for div in leaf_divs:
        xml_id = get_xml_id(div)
        heading = get_heading(div)
        div_type = div.get("type", "")
        layer = guess_layer(heading, div_type)
        path = div_path(div, parent_map)

        base_id = f"{text_id}#{xml_id}" if xml_id else f"{text_id}#div{path}"

        full_text = get_text(div)

        if len(full_text) <= MAX_CHUNK_CHARS:
            # Single passage for this div
            if len(full_text) < MIN_CHUNK_CHARS:
                continue
            deva, slp1 = make_transliterations(full_text)
            passages.append(Passage(
                passage_id=base_id, text_id=text_id, source_file=meta["filename"],
                school=school, sub_school=sub_school, title=title,
                section_heading=heading, layer=layer,
                text_iast=full_text, text_devanagari=deva, text_slp1=slp1,
                char_count=len(full_text), word_count=len(full_text.split()),
            ))
        else:
            # Split into <p> children, then possibly into sentences
            ps = div.findall(f"{{{TEI_NS}}}p")
            if not ps:
                # No <p> children; split full text at sentence boundaries
                sents = split_sentences(full_text)
                chunk = ""
                chunk_k = 0
                for s in sents:
                    if len(chunk) + len(s) + 1 > MAX_CHUNK_CHARS and len(chunk) >= MIN_CHUNK_CHARS:
                        pid = f"{base_id}/c{chunk_k}"
                        deva, slp1 = make_transliterations(chunk)
                        passages.append(Passage(
                            passage_id=pid, text_id=text_id, source_file=meta["filename"],
                            school=school, sub_school=sub_school, title=title,
                            section_heading=heading, layer=layer,
                            text_iast=chunk, text_devanagari=deva, text_slp1=slp1,
                            char_count=len(chunk), word_count=len(chunk.split()),
                        ))
                        chunk = ""
                        chunk_k += 1
                    chunk = (chunk + " " + s).strip() if chunk else s
                if len(chunk) >= MIN_CHUNK_CHARS:
                    pid = f"{base_id}/c{chunk_k}"
                    deva, slp1 = make_transliterations(chunk)
                    passages.append(Passage(
                        passage_id=pid, text_id=text_id, source_file=meta["filename"],
                        school=school, sub_school=sub_school, title=title,
                        section_heading=heading, layer=layer,
                        text_iast=chunk, text_devanagari=deva, text_slp1=slp1,
                        char_count=len(chunk), word_count=len(chunk.split()),
                    ))
            else:
                for pk, p in enumerate(ps):
                    ptext = get_text(p)
                    if len(ptext) < MIN_CHUNK_CHARS:
                        continue
                    if len(ptext) > MAX_CHUNK_CHARS:
                        # Further split long paragraphs
                        sents = split_sentences(ptext)
                        chunk = ""
                        chunk_k = 0
                        for s in sents:
                            if len(chunk) + len(s) + 1 > MAX_CHUNK_CHARS and len(chunk) >= MIN_CHUNK_CHARS:
                                pid = f"{base_id}/p{pk}/c{chunk_k}"
                                deva, slp1 = make_transliterations(chunk)
                                passages.append(Passage(
                                    passage_id=pid, text_id=text_id, source_file=meta["filename"],
                                    school=school, sub_school=sub_school, title=title,
                                    section_heading=heading, layer=layer,
                                    text_iast=chunk, text_devanagari=deva, text_slp1=slp1,
                                    char_count=len(chunk), word_count=len(chunk.split()),
                                ))
                                chunk = ""
                                chunk_k += 1
                            chunk = (chunk + " " + s).strip() if chunk else s
                        if len(chunk) >= MIN_CHUNK_CHARS:
                            pid = f"{base_id}/p{pk}/c{chunk_k}"
                            deva, slp1 = make_transliterations(chunk)
                            passages.append(Passage(
                                passage_id=pid, text_id=text_id, source_file=meta["filename"],
                                school=school, sub_school=sub_school, title=title,
                                section_heading=heading, layer=layer,
                                text_iast=chunk, text_devanagari=deva, text_slp1=slp1,
                                char_count=len(chunk), word_count=len(chunk.split()),
                            ))
                    else:
                        pid = f"{base_id}/p{pk}"
                        deva, slp1 = make_transliterations(ptext)
                        passages.append(Passage(
                            passage_id=pid, text_id=text_id, source_file=meta["filename"],
                            school=school, sub_school=sub_school, title=title,
                            section_heading=heading, layer=layer,
                            text_iast=ptext, text_devanagari=deva, text_slp1=slp1,
                            char_count=len(ptext), word_count=len(ptext.split()),
                        ))

    return passages


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    all_passages: list[Passage] = []
    file_stats: list[dict] = []

    for rec in manifest.get("sarit", []) + manifest.get("gretil", []):
        if not rec.get("permissive_approved"):
            continue
        local_path = rec.get("local_path")
        if not local_path:
            continue
        xml_path = ROOT / local_path
        if not xml_path.exists():
            print(f"SKIP (missing): {local_path}")
            continue

        passages = extract_passages(xml_path, rec)
        all_passages.extend(passages)
        file_stats.append({
            "file": rec["filename"],
            "school": rec.get("school", ""),
            "passages": len(passages),
            "total_chars": sum(p.char_count for p in passages),
            "total_words": sum(p.word_count for p in passages),
        })
        print(f"  {rec['filename']}: {len(passages)} passages, "
              f"{sum(p.char_count for p in passages):,} chars")

    # Write JSONL
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        for p in all_passages:
            f.write(json.dumps(asdict(p), ensure_ascii=False) + "\n")

    # Summary
    print(f"\n{'='*60}")
    print(f"Total passages: {len(all_passages)}")
    print(f"Total characters (IAST): {sum(p.char_count for p in all_passages):,}")
    print(f"Total words: {sum(p.word_count for p in all_passages):,}")
    print(f"Output: {OUTPUT_PATH}")
    print(f"Passage ID uniqueness: {len(set(p.passage_id for p in all_passages))} unique / {len(all_passages)} total")

    # Write summary JSON
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_passages": len(all_passages),
        "total_chars": sum(p.char_count for p in all_passages),
        "total_words": sum(p.word_count for p in all_passages),
        "unique_passage_ids": len(set(p.passage_id for p in all_passages)),
        "files": file_stats,
    }
    summary_path = PROCESSED_DIR / "corpus_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Summary: {summary_path}")

    # Warn on duplicates
    if summary["unique_passage_ids"] != len(all_passages):
        from collections import Counter
        ids = [p.passage_id for p in all_passages]
        dupes = {k: v for k, v in Counter(ids).items() if v > 1}
        print(f"\nWARNING: {len(dupes)} duplicate passage IDs:")
        for k, v in list(dupes.items())[:10]:
            print(f"  {k}: {v} occurrences")


if __name__ == "__main__":
    main()
