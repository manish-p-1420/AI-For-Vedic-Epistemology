"""Phase 0 corpus discovery, licence audit, and download script.

Fetches open-access Sanskrit primary texts from SARIT (GitHub) and GRETIL,
checks licence headers before saving, and writes a SHA-256 provenance manifest.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
MANIFEST_PATH = RAW_DIR / "manifest.json"

SARIT_RAW_BASE = "https://raw.githubusercontent.com/sarit/SARIT-corpus/master/"
SARIT_TARGETS = [
    {
        "text_id": "nyaya_sutra_bhasya_sarit",
        "filename": "vatsyayana-nyayabhasya.xml",
        "school": "Nyaya",
        "sub_school": "Classical Nyaya",
        "title": "Nyayasutra with Vatsyayana's Nyayabhasya",
    },
    {
        "text_id": "patanjala_yogasastra_sarit",
        "filename": "patanjalayogasastra.xml",
        "school": "Yoga",
        "sub_school": "Classical Yoga",
        "title": "Patanjalayogasastra (Yogasutra + Yogabhasya)",
    },
    {
        "text_id": "vidhiviveka_nyayakanika_sarit",
        "filename": "vidhiviveka-and-nyayakanika.xml",
        "school": "Mimamsa / Advaita",
        "sub_school": "Mandana Misra & Vacaspati Misra",
        "title": "Vidhiviveka and Nyayakanika",
    },
    {
        "text_id": "tarkabhasa_sarit",
        "filename": "tarkabhasa.xml",
        "school": "Nyaya",
        "sub_school": "Nyaya-Vaisesika Syncretic (Kesava Misra)",
        "title": "Tarkabhasa",
    },
    {
        "text_id": "padarthadharmasangraha_sarit",
        "filename": "prasastapada-padarthadharmasangraha.xml",
        "school": "Vaisesika",
        "sub_school": "Prasastapada",
        "title": "Padarthadharmasangraha",
    },
    {
        "text_id": "tantravarttika_sarit",
        "filename": "kumarila-tantravarttika.xml",
        "school": "Mimamsa",
        "sub_school": "Bhatta Mimamsa (Kumarila Bhatta)",
        "title": "Tantravarttika",
    },
    {
        "text_id": "atmabodhaprakarana_sarit",
        "filename": "madhusudanasarasvati-atmabodhaprakarana.xml",
        "school": "Advaita Vedanta",
        "sub_school": "Advaita (Madhusudana Sarasvati)",
        "title": "Atmabodhaprakarana",
    },
    {
        "text_id": "sarvadarsanasangraha_sarit",
        "filename": "sarvadarsanasangraha.xml",
        "school": "Comparative Darsanas",
        "sub_school": "Madhavacarya Compendium (Astika & Nastika)",
        "title": "Sarvadarsanasangraha",
    },
    {
        "text_id": "vedapramanyasiddhi_sarit",
        "filename": "jitari-vedapramanyasiddhi.xml",
        "school": "Buddhist (Purvapaksa)",
        "sub_school": "Jitari Critique of Vedic Sabda",
        "title": "Vedapramanyasiddhi",
    },
]

GRETIL_INDEX_URL = "https://gretil.sub.uni-goettingen.de/gretil.html"
GRETIL_BASE = "https://gretil.sub.uni-goettingen.de/"


def sha256_bytes(data: bytes) -> str:
    """Return hex SHA-256 digest of bytes."""
    return hashlib.sha256(data).hexdigest()


def extract_tei_license(xml_bytes: bytes) -> str:
    """Extract <availability> text from a TEI-XML header."""
    try:
        root = ET.fromstring(xml_bytes)
        ns = {"tei": "http://www.tei-c.org/ns/1.0"}
        avail = root.find(".//tei:publicationStmt/tei:availability", ns)
        if avail is None:
            avail = root.find(".//availability")
        if avail is not None:
            return " ".join("".join(avail.itertext()).split())
    except ET.ParseError:
        pass
    return "UNVERIFIED"


def extract_gretil_license(text: str) -> str:
    """Extract licence statement from a GRETIL header."""
    head = text[:5000]
    for pattern in [
        r"(Creative Commons[^\n<]{0,160})",
        r"(CC[- ]BY[^\n<]{0,120})",
        r"(This file may be copied[^\n<]{0,180})",
        r"(licence|license)[:\s]+([^\n<]{0,160})",
    ]:
        m = re.search(pattern, head, re.I)
        if m:
            return " ".join(m.group(0).split())
    return "UNVERIFIED"


def is_permissive(license_text: str) -> bool:
    """Verify licence is permissive/open and free of NC/ND restrictions."""
    low = license_text.lower()
    if "noncommercial" in low or "by-nc" in low or "-nc" in low or "noderivatives" in low or "by-nd" in low:
        return False
    return any(
        tok in low
        for tok in [
            "cc-by",
            "cc by",
            "creative commons attribution",
            "public domain",
            "cc0",
            "mit",
            "apache",
            "may be copied and used freely",
        ]
    )


def discover_gretil(client: httpx.Client) -> list[str]:
    """List relevant philosophy links from GRETIL's main index."""
    resp = client.get(GRETIL_INDEX_URL, timeout=20)
    resp.raise_for_status()
    links = re.findall(r'href=["\']([^"\']+)["\']', resp.text, re.I)
    keywords = ("nyay", "samkh", "sankh", "yoga", "mimam", "vedant", "paribh", "tarka", "sabara", "slokav")
    hits = sorted({link for link in links if any(k in link.lower() for k in keywords)})
    return hits


def fetch_sarit(client: httpx.Client) -> list[dict[str, Any]]:
    """Download and audit SARIT TEI-XML files."""
    records: list[dict[str, Any]] = []
    for item in SARIT_TARGETS:
        url = SARIT_RAW_BASE + item["filename"]
        resp = client.get(url, timeout=60, follow_redirects=True)
        resp.raise_for_status()
        lic = extract_tei_license(resp.content)
        allowed = is_permissive(lic)
        local_path = RAW_DIR / "sarit" / item["filename"]
        if allowed:
            local_path.parent.mkdir(parents=True, exist_ok=True)
            local_path.write_bytes(resp.content)
        records.append(
            {
                **item,
                "source": "SARIT",
                "url": url,
                "license_header": lic,
                "permissive_approved": allowed,
                "sha256": sha256_bytes(resp.content),
                "bytes": len(resp.content),
                "local_path": str(local_path.relative_to(ROOT)) if allowed else None,
            }
        )
    return records


def fetch_gretil_selected(client: httpx.Client, rel_urls: list[str]) -> list[dict[str, Any]]:
    """Fetch selected GRETIL files and audit licence headers."""
    records: list[dict[str, Any]] = []
    for rel in rel_urls:
        url = rel if rel.startswith("http") else GRETIL_BASE + rel.lstrip("/")
        try:
            resp = client.get(url, timeout=30, follow_redirects=True)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            records.append({"source": "GRETIL", "url": url, "error": str(exc), "permissive_approved": False})
            continue
        text = resp.text
        lic = extract_tei_license(resp.content) if url.endswith(".xml") else "UNVERIFIED"
        if lic == "UNVERIFIED":
            lic = extract_gretil_license(text)
        allowed = is_permissive(lic)
        fname = Path(url.split("?")[0]).name
        local_path = RAW_DIR / "gretil" / fname
        if allowed:
            local_path.parent.mkdir(parents=True, exist_ok=True)
            local_path.write_bytes(resp.content)
        records.append(
            {
                "text_id": fname.rsplit(".", 1)[0],
                "filename": fname,
                "source": "GRETIL",
                "url": url,
                "license_header": lic,
                "permissive_approved": allowed,
                "sha256": sha256_bytes(resp.content),
                "bytes": len(resp.content),
                "local_path": str(local_path.relative_to(ROOT)) if allowed else None,
            }
        )
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit and fetch open-licence Sanskrit corpora.")
    parser.add_argument("--discover", action="store_true", help="Print matching GRETIL URLs only.")
    parser.add_argument("--gretil-urls", nargs="*", default=[], help="Relative GRETIL paths to audit/fetch.")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with httpx.Client(headers={"User-Agent": "vedic-epistemology-research/0.1"}) as client:
        if args.discover:
            for link in discover_gretil(client):
                print(link)
            return

        manifest = {
            "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
            "sarit": fetch_sarit(client),
            "gretil": fetch_gretil_selected(client, args.gretil_urls) if args.gretil_urls else [],
        }
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Wrote manifest to {MANIFEST_PATH}")
        for section in ("sarit", "gretil"):
            for rec in manifest[section]:
                status = "APPROVED" if rec.get("permissive_approved") else "HELD_OUT"
                print(f"[{section.upper()}] {rec.get('filename', rec.get('url'))}: {status} | {rec.get('license_header', rec.get('error'))}")


if __name__ == "__main__":
    main()
