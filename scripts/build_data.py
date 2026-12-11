#!/usr/bin/env python3
"""Rebuild the derived data files from the upstream reference datasets.

This script is optional and is not required to use the calendars. It reads the
read-only upstream sources, merges them, and writes the three JSON files plus a
verified-URL snapshot used by the test suite. It never modifies the sources.

Usage:
    python3 scripts/build_data.py \
        --datasets /path/to/jikeyan-research-mcp/datasets \
        --catalog  /path/to/astro_junshian/site-icon18/src/sites/jipaiban/public/catalog \
        --sitemap  /path/to/astro_junshian/site-icon18/dist/jipaiban/sitemap.xml

Both inputs are CC-BY-4.0 upstream data layers. See DATASET_CARD.md.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

BASE_URL = "https://jipaiban.junshian.cn"
GENERIC_URL = BASE_URL + "/calendars-2027/{slug}/"
COUNTRY_URL = BASE_URL + "/calendars-2027/country/{country}/{slug}/"
COUNTRY_HUB_URL = BASE_URL + "/calendars-2027/country/{country}/"
CAREER_URL = BASE_URL + "/careers/{slug}/"
CAREER_URL_EN = BASE_URL + "/en/careers/{slug}/"
CALENDAR_INDEX_URL = BASE_URL + "/calendars-2027/"
LOCALES = ["zh", "en", "ja", "es", "de", "ko", "fr", "pt"]

# The published dataset must stay free of settlement-related wording. Some
# upstream template notes end with such a disclaimer clause; replace the
# trailing clause with a neutral scheduling note instead of copying it into
# the public files.
_DISCLAIMER_CLAUSE = re.compile(r"(?i);\s*not an?[^;.]*calculation\.\s*$")
_NOTE_REPLACEMENTS = {"diagnostic services": "clinic coverage"}


def sanitize_note(note: str) -> str:
    note = _DISCLAIMER_CLAUSE.sub("; a scheduling reference only.", note)
    for old, new in _NOTE_REPLACEMENTS.items():
        note = note.replace(old, new)
    return note


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def build_patterns(templates: dict, matrix: dict) -> dict:
    slug_by_id = {t["id"]: t["slug"] for t in matrix["templates"]}
    meta_by_id = {t["id"]: t for t in matrix["templates"]}
    patterns = []
    for tpl in templates["templates"]:
        slug = slug_by_id[tpl["id"]]
        meta = meta_by_id[tpl["id"]]
        assert meta["cycle_length_days"] == tpl["cycle_length_days"]
        assert meta["category"] == tpl["category"]
        patterns.append(
            {
                "id": tpl["id"],
                "slug": slug,
                "name_en": tpl["name_en"],
                "name_zh": tpl["name_zh"],
                "region": tpl["region"],
                "category": tpl["category"],
                "description": tpl["description"],
                "cycle_length_days": tpl["cycle_length_days"],
                "cycle": tpl["cycle"],
                "shift_types": tpl["shift_types"],
                "estimated_hours_per_cycle": tpl["estimated_hours_per_cycle"],
                "notes": sanitize_note(tpl["notes"]),
                "generic_url": GENERIC_URL.format(slug=slug),
                "country_url_template": COUNTRY_URL.format(country="{country}", slug=slug),
                "app_deep_link": "/open/cycle?pattern={slug}&name={name}&start=2027-01-01".format(
                    slug=slug, name=tpl["name_en"].replace(" ", "%20")
                ),
            }
        )
    patterns.sort(key=lambda p: p["slug"])
    return {
        "name": "global-shift-patterns-2027",
        "version": "1.0.0",
        "license": "CC-BY-4.0",
        "year": 2027,
        "default_start": "2027-01-01",
        "count": len(patterns),
        "source": "jikeyan-research-mcp/datasets/shift-work-cycle-templates.json (v1.0.0) merged with the jipaiban.junshian.cn 2027 holiday matrix slug map",
        "url_templates": {
            "generic_pattern": GENERIC_URL,
            "country_pattern": COUNTRY_URL,
            "country_hub": COUNTRY_HUB_URL,
            "career": CAREER_URL,
            "calendar_index": CALENDAR_INDEX_URL,
        },
        "locales": LOCALES,
        "patterns": patterns,
    }


def build_holidays(holidays: dict) -> dict:
    countries = []
    for c in holidays["countries"]:
        countries.append(
            {
                "slug": c["slug"],
                "name_en": c["name_en"],
                "name_zh": c["name_zh"],
                "name_local": c.get("name_local"),
                "locale": c["locale"],
                "lang": c["lang"],
                "timezone": c["timezone"],
                "note": c.get("note", ""),
                "holiday_count": len(c["holidays"]),
                "country_hub_url": COUNTRY_HUB_URL.format(country=c["slug"]),
                "holidays": c["holidays"],
            }
        )
    total = sum(c["holiday_count"] for c in countries)
    return {
        "name": "global-holidays-2027-12countries",
        "version": holidays["version"],
        "license": "CC-BY-4.0",
        "year": 2027,
        "country_count": len(countries),
        "holiday_count": total,
        "source": "jikeyan-research-mcp/datasets/public-holidays-2027-12countries.json; dates are reference values, local official announcements prevail.",
        "countries": countries,
    }


def build_careers(catalog: dict) -> dict:
    family_names = {f["id"]: f["names"] for f in catalog["career_families"]}
    pattern_slug = {t["id"]: t["slug"] for t in catalog["holiday_matrix_2027"]["templates"]}
    pattern_name = {t["id"]: t["name_en"] for t in catalog["holiday_matrix_2027"]["templates"]}
    careers = []
    for c in catalog["career_map"]:
        pid = c["recommended_template_id"]
        slug = c["recommended_template_slug"]
        assert pattern_slug[pid] == slug, (pid, slug)
        careers.append(
            {
                "slug": c["slug"],
                "family": c["family"],
                "family_names": family_names[c["family"]],
                "names": c["names"],
                "recommended_pattern_id": pid,
                "recommended_pattern_slug": slug,
                "recommended_pattern_name_en": pattern_name[pid],
                "career_page_url": CAREER_URL.format(slug=c["slug"]),
                "career_page_url_en": CAREER_URL_EN.format(slug=c["slug"]),
                "recommended_generic_calendar_url": GENERIC_URL.format(slug=slug),
            }
        )
    careers.sort(key=lambda c: (c["family"], c["slug"]))
    return {
        "name": "global-shift-careers-24",
        "version": "1.0.0",
        "license": "CC-BY-4.0",
        "count": len(careers),
        "source": "jipaiban.junshian.cn catalog career_map (24 roles, 7 families, 8 languages)",
        "families": catalog["career_families"],
        "careers": careers,
    }


def build_url_snapshot(sitemap: Path, patterns: dict, holidays: dict, careers: dict) -> str:
    text = sitemap.read_text(encoding="utf-8")
    live = set(re.findall(r"<loc>(.*?)</loc>", text))
    needed = set()
    needed.add(CALENDAR_INDEX_URL)
    for p in patterns["patterns"]:
        needed.add(p["generic_url"])
    for c in holidays["countries"]:
        needed.add(c["country_hub_url"])
        for p in patterns["patterns"]:
            needed.add(COUNTRY_URL.format(country=c["slug"], slug=p["slug"]))
    for c in careers["careers"]:
        needed.add(c["career_page_url"])
        needed.add(c["career_page_url_en"])
    missing = sorted(u for u in needed if u not in live)
    if missing:
        raise SystemExit("URLs missing from sitemap:\n" + "\n".join(missing))
    return "\n".join(sorted(needed)) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="Rebuild derived data files")
    ap.add_argument("--datasets", required=True, type=Path)
    ap.add_argument("--catalog", required=True, type=Path)
    ap.add_argument("--sitemap", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "data")
    args = ap.parse_args()

    templates = load(args.datasets / "shift-work-cycle-templates.json")
    holidays = load(args.datasets / "public-holidays-2027-12countries.json")
    catalog = load(args.catalog / "shift-templates.json")

    patterns = build_patterns(templates, catalog["holiday_matrix_2027"])
    holidays_out = build_holidays(holidays)
    careers_out = build_careers(catalog)
    snapshot = build_url_snapshot(args.sitemap, patterns, holidays_out, careers_out)

    if patterns["count"] != 21:
        raise SystemExit(f"expected 21 patterns, got {patterns['count']}")
    if holidays_out["holiday_count"] != 141:
        raise SystemExit(f"expected 141 holidays, got {holidays_out['holiday_count']}")
    if careers_out["count"] != 24:
        raise SystemExit(f"expected 24 careers, got {careers_out['count']}")

    args.out.mkdir(parents=True, exist_ok=True)
    def dump(name: str, obj: dict) -> None:
        with (args.out / name).open("w", encoding="utf-8") as fh:
            json.dump(obj, fh, ensure_ascii=False, indent=2)
            fh.write("\n")

    dump("shift_patterns_21.json", patterns)
    dump("holidays_2027_12countries.json", holidays_out)
    dump("careers_24.json", careers_out)
    (args.out / "jipaiban_urls_verified.txt").write_text(snapshot, encoding="utf-8")
    print("patterns=21 holidays=141 careers=24 urls=%d" % len(snapshot.splitlines()))


if __name__ == "__main__":
    main()
