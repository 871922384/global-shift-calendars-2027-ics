#!/usr/bin/env python3
"""Generate RFC 5545 shift-work calendars for 2027.

This is a zero-dependency tool: it only imports from the Python standard
library. It can rebuild the full public dataset (273 .ics files: 21 generic
patterns + 12 countries x 21 patterns) or export a single personalised
calendar for any start date.

Examples
--------
Rebuild every file and data/index.csv:

    python3 scripts/generate_shift_ics.py --all

Export one calendar to a file:

    python3 scripts/generate_shift_ics.py \
        --pattern two-shift-12h-2on2off --country cn \
        --start-date 2027-01-15 --output ~/Desktop/my-shift.ics

Print a calendar to stdout:

    python3 scripts/generate_shift_ics.py --pattern three-shift-8h --lang zh

Canonical page URLs come from data/*.json and are all present in
https://jipaiban.junshian.cn/sitemap.xml. No URL is fabricated by this script.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
ICS_ROOT = ROOT / "ics" / "2027"
PRODID = "-//Tembri//Global Shift Calendars 2027//EN"
DTSTAMP = "20261212T000000Z"
REPO = "871922384/global-shift-calendars-2027-ics"
RAW_BASE = f"https://raw.githubusercontent.com/{REPO}/main/"
PAGE_BASE = "https://jipaiban.junshian.cn"

# Short country aliases accepted on the command line. The canonical slug is
# always stored in index.csv so nothing ambiguous leaks into published data.
COUNTRY_ALIASES = {
    "cn": "china", "china": "china", "zh-cn": "china",
    "us": "usa", "usa": "usa", "united-states": "usa",
    "uk": "uk", "gb": "uk", "united-kingdom": "uk",
    "jp": "japan", "japan": "japan",
    "de": "germany", "germany": "germany",
    "fr": "france", "france": "france",
    "es": "spain", "spain": "spain",
    "kr": "south-korea", "korea": "south-korea", "south-korea": "south-korea",
    "br": "brazil", "brazil": "brazil",
    "ca": "canada", "canada": "canada",
    "au": "australia", "australia": "australia",
    "sg": "singapore", "singapore": "singapore",
}

REST_SUMMARY = {"en": "Rest day", "zh": "休息"}


class CalendarError(Exception):
    pass


# --------------------------------------------------------------------------
# RFC 5545 helpers
# --------------------------------------------------------------------------
def escape_text(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("\n", "\\n")
        .replace(";", "\\;")
        .replace(",", "\\,")
    )


def fold_line(line: str) -> str:
    """Fold a content line to at most 75 octets, never splitting UTF-8."""
    if not line:
        return ""
    out = []
    current = ""
    limit = 74  # first line may reach 75 octets; continuation adds one space
    for ch in line:
        if len((current + ch).encode("utf-8")) > limit:
            out.append(current)
            current = " " + ch
            limit = 74
        else:
            current += ch
    out.append(current)
    return "\r\n".join(out)


def content_line(name: str, value: str) -> str:
    return fold_line(f"{name}:{value}")


# --------------------------------------------------------------------------
# Data loading
# --------------------------------------------------------------------------
def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def load_patterns() -> dict:
    return load_json(DATA / "shift_patterns_21.json")


def load_holidays() -> dict:
    return load_json(DATA / "holidays_2027_12countries.json")


def resolve_pattern(token: str, patterns: dict) -> dict:
    token = token.strip()
    key = token.replace("_", "-").lower()
    for p in patterns["patterns"]:
        if key in (p["slug"].lower(), p["id"].replace("_", "-").lower()):
            return p
    ids = ", ".join(p["slug"] for p in patterns["patterns"])
    raise CalendarError(f"unknown pattern '{token}'. Known slugs: {ids}")


def resolve_country(token: str, holidays: dict) -> dict:
    key = token.strip().lower()
    slug = COUNTRY_ALIASES.get(key, key)
    for c in holidays["countries"]:
        if c["slug"] == slug:
            return c
    known = ", ".join(c["slug"] for c in holidays["countries"])
    raise CalendarError(f"unknown country '{token}'. Known countries: {known}")


def holiday_map(country: dict | None) -> dict[str, dict]:
    if not country:
        return {}
    return {h["date"]: h for h in country["holidays"]}


def shift_index(date: dt.date, pattern: dict, anchor: dt.date) -> int:
    return (date - anchor).days % pattern["cycle_length_days"]


def shift_for(date: dt.date, pattern: dict, anchor: dt.date) -> dict:
    code = pattern["cycle"][shift_index(date, pattern, anchor)]
    for st in pattern["shift_types"]:
        if st["code"] == code:
            return st
    raise CalendarError(f"cycle code '{code}' missing from shift_types")


def is_working(shift: dict) -> bool:
    return bool(shift.get("hours")) and shift.get("code") not in ("O", "R", "OFF")


def shift_label(shift: dict, lang: str) -> str:
    if not is_working(shift):
        return REST_SUMMARY[lang]
    return shift["name_zh"] if lang == "zh" else shift["name_en"]


# --------------------------------------------------------------------------
# Calendar construction
# --------------------------------------------------------------------------
def build_ics(
    pattern: dict,
    country: dict | None,
    start: dt.date,
    end: dt.date,
    lang: str = "en",
) -> tuple[str, dict]:
    """Return (ics_text, stats) for one pattern, optionally overlaid on a country."""
    anchor = dt.date(2027, 1, 1)
    holidays = holiday_map(country)
    lines: list[str] = []

    if country:
        cal_name = (
            f"{pattern['name_zh']} · {country['name_zh']} 2027"
            if lang == "zh"
            else f"{pattern['name_en']} · {country['name_en']} 2027"
        )
        web_url = pattern["country_url_template"].format(country=country["slug"])
        tz = country["timezone"]
        desc = (
            f"2027 shift calendar for {country['name_en']} with {len(holidays)} public-holiday reference dates overlaid on the {pattern['slug']} rotation."
            if lang == "en"
            else f"2027 年{country['name_zh']}倒班日历，{pattern['name_zh']}循环，叠加 {len(holidays)} 个法定节假日参考日期。"
        )
    else:
        cal_name = (
            f"{pattern['name_zh']} · 2027 通用班制"
            if lang == "zh"
            else f"{pattern['name_en']} · 2027 generic"
        )
        web_url = pattern["generic_url"]
        tz = "UTC"
        desc = (
            f"Generic 2027 shift calendar for the {pattern['slug']} rotation ({pattern['cycle_length_days']}-day cycle), starting 2027-01-01."
            if lang == "en"
            else f"2027 年通用倒班日历：{pattern['name_zh']}，{pattern['cycle_length_days']} 天循环，自 2027-01-01 起。"
        )

    lines.append("BEGIN:VCALENDAR")
    lines.append("VERSION:2.0")
    lines.append(f"PRODID:{PRODID}")
    lines.append("CALSCALE:GREGORIAN")
    lines.append("METHOD:PUBLISH")
    lines.append(content_line("X-WR-CALNAME", escape_text(cal_name)))
    lines.append(content_line("X-WR-CALDESC", escape_text(desc)))
    lines.append(f"X-WR-TIMEZONE:{tz}")
    lines.append(content_line("URL", web_url))
    lines.append("REFRESH-INTERVAL;VALUE=DURATION:P1D")
    lines.append("X-PUBLISHED-TTL:P1D")
    lines.append("X-WR-X-SHIFT-PATTERN:" + pattern["slug"])
    lines.append("X-WR-X-SHIFT-CYCLE:" + ",".join(pattern["cycle"]))
    lines.append("X-WR-X-DATA-LICENSE:CC-BY-4.0")

    work_days = 0
    night_shifts = 0
    overlaps = 0
    day = start
    while day <= end:
        shift = shift_for(day, pattern, anchor)
        iso = day.strftime("%Y%m%d")
        uid = f"{iso}-{pattern['slug']}-{country['slug'] if country else 'generic'}@gsc2027"
        working = is_working(shift)
        if working:
            work_days += 1
            if shift.get("overnight"):
                night_shifts += 1
        holiday = holidays.get(day.isoformat())
        if holiday and working:
            overlaps += 1

        lines.append("BEGIN:VEVENT")
        lines.append(f"UID:{uid}")
        lines.append(f"DTSTAMP:{DTSTAMP}")
        lines.append(f"DTSTART;VALUE=DATE:{iso}")
        lines.append(f"DTEND;VALUE=DATE:{(day + dt.timedelta(days=1)).strftime('%Y%m%d')}")
        lines.append(content_line("SUMMARY", escape_text(shift_label(shift, lang))))
        if holiday and working:
            mark = f"Public holiday overlap: {holiday['en']} ({holiday['local']})" if lang == "en" else f"与法定节假日重合：{holiday['local']}"
            lines.append(content_line("DESCRIPTION", escape_text(mark)))
            lines.append("CATEGORIES:SHIFT,HOLIDAY")
            lines.append("TRANSP:OPAQUE")
        elif not working:
            lines.append("TRANSP:TRANSPARENT")
        lines.append("END:VEVENT")
        day += dt.timedelta(days=1)

    # One extra all-day marker per statutory holiday so the dates are visible
    # even when they fall on a rest day.
    for h in (country["holidays"] if country else []):
        hd = dt.date.fromisoformat(h["date"])
        if not (start <= hd <= end):
            continue
        lines.append("BEGIN:VEVENT")
        lines.append(f"UID:holiday-{hd.strftime('%Y%m%d')}-{country['slug']}@gsc2027")
        lines.append(f"DTSTAMP:{DTSTAMP}")
        lines.append(f"DTSTART;VALUE=DATE:{hd.strftime('%Y%m%d')}")
        label = f"Holiday · {h['en']}" if lang == "en" else f"节假日 · {h['local']}"
        lines.append(content_line("SUMMARY", escape_text(label)))
        lines.append(content_line("DESCRIPTION", escape_text(f"{h['local']} / {h['en']}")))
        lines.append("CATEGORIES:HOLIDAY")
        lines.append("TRANSP:TRANSPARENT")
        lines.append("END:VEVENT")

    lines.append("END:VCALENDAR")
    text = "\r\n".join(flatten(lines)) + "\r\n"
    stats = {
        "work_days": work_days,
        "night_shifts": night_shifts,
        "holiday_overlaps": overlaps,
        "days": (end - start).days + 1,
    }
    return text, stats


def flatten(lines: list[str]) -> list[str]:
    out: list[str] = []
    for line in lines:
        if "\r\n" in line:
            out.extend(line.split("\r\n"))
        else:
            out.append(line)
    return out


# --------------------------------------------------------------------------
# Batch build
# --------------------------------------------------------------------------
def generate_all(lang: str = "en", quiet: bool = False) -> dict:
    patterns = load_patterns()
    holidays = load_holidays()
    start = dt.date(2027, 1, 1)
    end = dt.date(2027, 12, 31)

    rows: list[dict] = []
    total_bytes = 0

    generic_dir = ICS_ROOT / "generic"
    generic_dir.mkdir(parents=True, exist_ok=True)
    for p in patterns["patterns"]:
        text, stats = build_ics(p, None, start, end, lang)
        path = generic_dir / f"{p['slug']}.ics"
        path.write_text(text, encoding="utf-8", newline="")
        total_bytes += len(text.encode("utf-8"))
        rows.append(make_row("generic", p, stats, path, p["generic_url"]))

    for c in holidays["countries"]:
        cdir = ICS_ROOT / c["slug"]
        cdir.mkdir(parents=True, exist_ok=True)
        for p in patterns["patterns"]:
            text, stats = build_ics(p, c, start, end, lang)
            path = cdir / f"{p['slug']}.ics"
            path.write_text(text, encoding="utf-8", newline="")
            total_bytes += len(text.encode("utf-8"))
            web = p["country_url_template"].format(country=c["slug"])
            rows.append(make_row(c["slug"], p, stats, path, web))

    rows.sort(key=lambda r: (r["country"] != "generic", r["country"], r["pattern"]))
    write_index(rows)

    if not quiet:
        print(f"generated {len(rows)} .ics files, {total_bytes / 1024:.1f} KiB total")
    return {"count": len(rows), "bytes": total_bytes}


def make_row(country: str, pattern: dict, stats: dict, path: Path, web: str) -> dict:
    rel = path.relative_to(ROOT).as_posix()
    return {
        "country": country,
        "pattern": pattern["slug"],
        "cycle_days": pattern["cycle_length_days"],
        "work_days": stats["work_days"],
        "night_shifts": stats["night_shifts"],
        "holiday_overlaps": stats["holiday_overlaps"],
        "ics_path": rel,
        "raw_github_url": RAW_BASE + rel,
        "jipaiban_web_url": web,
    }


INDEX_FIELDS = [
    "country", "pattern", "cycle_days", "work_days",
    "night_shifts", "holiday_overlaps", "ics_path",
    "raw_github_url", "jipaiban_web_url",
]


def write_index(rows: list[dict]) -> None:
    path = DATA / "index.csv"
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=INDEX_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def default_end(start: dt.date, year: int | None, days: int | None) -> dt.date:
    if days:
        return start + dt.timedelta(days=days - 1)
    target_year = year or start.year
    return dt.date(target_year, 12, 31)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="generate_shift_ics.py",
        description="Generate RFC 5545 2027 shift-work calendars (zero dependencies).",
        epilog="Run with --all to rebuild the 273 published files and data/index.csv.",
    )
    ap.add_argument("--all", action="store_true", help="rebuild all 273 .ics files and data/index.csv")
    ap.add_argument("--pattern", help="pattern slug or id, e.g. two-shift-12h-2on2off")
    ap.add_argument("--country", help="country slug or alias (cn, us, uk, jp, de, fr, es, kr, br, ca, au, sg)")
    ap.add_argument("--start-date", help="first day, YYYY-MM-DD (default 2027-01-01)")
    ap.add_argument("--year", type=int, default=2027, help="calendar year (default 2027)")
    ap.add_argument("--days", type=int, help="number of days to emit instead of the full year")
    ap.add_argument("--lang", choices=["en", "zh"], default="en", help="event language (default en)")
    ap.add_argument("--output", help="output .ics path; omit to print to stdout")
    ap.add_argument("--quiet", action="store_true", help="suppress progress output")
    args = ap.parse_args(argv)

    if args.all or (not args.pattern and not args.output):
        generate_all(lang=args.lang, quiet=args.quiet)
        return 0

    if not args.pattern:
        ap.error("--pattern is required unless --all or --output is given")

    patterns = load_patterns()
    holidays = load_holidays()
    try:
        pattern = resolve_pattern(args.pattern, patterns)
        country = resolve_country(args.country, holidays) if args.country else None
    except CalendarError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    start = dt.date.fromisoformat(args.start_date) if args.start_date else dt.date((args.year or 2027), 1, 1)
    end = default_end(start, args.year, args.days)
    text, stats = build_ics(pattern, country, start, end, args.lang)

    if args.output:
        out = Path(args.output).expanduser()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="")
        if not args.quiet:
            where = country["slug"] if country else "generic"
            print(
                f"wrote {out} · pattern={pattern['slug']} · {where} · "
                f"{stats['days']} days · {stats['holiday_overlaps']} holiday overlaps"
            )
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
