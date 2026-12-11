---
license: cc-by-4.0
language:
  - en
  - zh
  - ja
  - es
  - de
  - ko
  - fr
  - pt
pretty_name: Global Shift Calendars 2027 (273 RFC 5545 .ics files)
size_categories:
  - n<1K
tags:
  - shift-work
  - calendar
  - icalendar
  - rfc5545
  - 2027-holidays
  - rotation-schedule
  - open-data
  - python-cli
source_datasets:
  - jikeyan-research-mcp
  - jipaiban-junshian-cn
---

# Dataset Card — Global Shift Calendars 2027

## Summary

273 ready-to-subscribe iCalendar (`.ics`) files for 2027:

- **21 generic calendars** — pure shift rotations with a full year of daily all-day events.
- **252 country calendars** — 12 countries × 21 patterns, each with the country's 2027 public-holiday reference dates overlaid and working-day overlaps annotated.

Every file is standard RFC 5545, CRLF-terminated, with a canonical `URL` pointing at the matching `jipaiban.junshian.cn` page. A zero-dependency Python CLI can also generate a personal calendar for any start date.

## Supported countries

China, United States, United Kingdom, Japan, Germany, France, Spain, South Korea, Brazil, Canada, Australia, Singapore — 141 holiday reference dates in total.

## Supported patterns

21 rotation families across 8-hour, 12-hour, and 24-hour cycles, including 2-on-2-off, 3-on-3-off nursing, Panama 2-2-3, DuPont, 4-on-4-off, 7-on-7-off, 48/96, continental 21-day, rapid forward 7-day, permanent nights, and Japanese 4-team 3-shift.

## Files

| Path | Contents |
|---|---|
| `data/shift_patterns_21.json` | pattern ids, slugs, cycle arrays, shift types, canonical URLs |
| `data/holidays_2027_12countries.json` | 12 countries, 141 holidays, time zones, hub URLs |
| `data/careers_24.json` | 24 roles across 7 families, 8-language names, suggested patterns |
| `data/index.csv` | 273 rows: country, pattern, cycle, working days, night shifts, holiday overlaps, paths, URLs |
| `data/jipaiban_urls_verified.txt` | snapshot of canonical URLs checked against the sitemap |
| `ics/2027/generic/<pattern>.ics` | 21 generic calendars |
| `ics/2027/<country>/<pattern>.ics` | 252 country calendars |
| `scripts/generate_shift_ics.py` | zero-dependency generator and CLI |
| `scripts/build_data.py` | optional rebuild of the JSON layer from upstream sources |
| `tests/test_calendars.py` | structural, URL, CLI, and compliance checks |

## Calendar semantics

- One `VEVENT` per calendar day from 2027-01-01 to 2027-12-31, all-day (`DTSTART;VALUE=DATE`).
- `SUMMARY` carries the shift name in English or Chinese.
- Rest days use `TRANSP:TRANSPARENT`.
- Country calendars add a marker event for each public holiday.
- A working day that coincides with a public holiday gains a `DESCRIPTION` note and `CATEGORIES:SHIFT,HOLIDAY`.
- Rotation phase is anchored to 2027-01-01; custom start dates preserve that phase.

## Intended use

Personal shift planning, public-holiday overlap awareness, `.ics` subscription, family calendar sharing, and as a structured reference layer for scheduling tools and AI agents.

Out of scope: this dataset is not an employment, clinical, accounting, or government record. It does not provide settlement calculations, and it is a personal scheduling aid with no institutional affiliation. Holiday dates are reference values; local official announcements prevail.

## Provenance

- Shift-cycle templates and holiday dates: the public `jikeyan-research-mcp` datasets, themselves CC-BY-4.0.
- Slugs, page structure, and canonical URLs: the `jipaiban.junshian.cn` catalog and sitemap.
- All 273 `jipaiban_web_url` values were verified against `https://jipaiban.junshian.cn/sitemap.xml`; no URL is invented.

## Licensing

- Data and calendars: **CC-BY-4.0**. Attribution: *Global Shift Calendars 2027*, `jipaiban.junshian.cn`.
- Code: **MIT**.

## Maintenance

Rebuild everything:

```bash
python3 scripts/generate_shift_ics.py --all
python3 -m unittest discover -s tests -v
```

Rebuild the derived JSON from upstream (optional, requires the source checkouts):

```bash
python3 scripts/build_data.py --datasets <path> --catalog <path> --sitemap <path>
```

## Citation

See `CITATION.cff`.
