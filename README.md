# Global Shift Calendars 2027 · 273 ready-to-subscribe `.ics` files

**21 shift-rotation patterns × 12 countries = 252 holiday-aware 2027 calendars, plus 21 generic calendars.** Every file is a standard RFC 5545 `.ics` you can subscribe to in Apple Calendar, Google Calendar, Outlook, or any iCalendar client — and a zero-dependency Python CLI can generate a personal calendar from any start date.

- Website & live browser: **https://jipaiban.junshian.cn/en/calendars-2027/**
- Dataset index: [`data/index.csv`](data/index.csv) (273 rows)
- Machine-readable data: [`data/shift_patterns_21.json`](data/shift_patterns_21.json), [`data/holidays_2027_12countries.json`](data/holidays_2027_12countries.json), [`data/careers_24.json`](data/careers_24.json)
- License: code **MIT**, data and calendars **CC-BY-4.0**

This is a calendar and scheduling utility only. It focuses on personal shift planning, public-holiday overlap awareness, `.ics` subscription, and family calendar sharing. Dates are reference values; local official announcements prevail.

---

## Why this exists

Shift workers do not need another roster spreadsheet. They need the next twelve months of their rotation on the phone they already carry, with public holidays visible on the same grid. This repository publishes that layer as plain files:

- **252 country calendars** — one per country × pattern, with that country's 2027 statutory holiday dates overlaid on the rotation.
- **21 generic calendars** — the pure rotation with no country overlay, useful when you live somewhere outside the twelve countries or want a neutral base.
- **273 index rows** — cycle length, working days, night shifts, holiday overlaps, raw URL, and the canonical human-readable page.
- **A CLI** — `--pattern`, `--country`, `--start-date`, `--year`, `--lang en|zh`, `--output`, so a nurse on a 3-on-3-off cycle starting mid-month can export an exact personal file in one command.

All 273 canonical `jipaiban_web_url` values are checked against the live sitemap at `https://jipaiban.junshian.cn/sitemap.xml`. There are no invented URLs.

---

## 8-language search guide · 8 語種検索ガイド · 8 语言检索导览

Use the language closest to you; all sections point to the same files. The keyword lines are the natural phrases people actually type into search engines and AI assistants.

### English
2027 shift work calendar, nurse schedule 2027, ICU rotation calendar, firefighter 48/96 schedule, SRE on-call calendar, 12-hour shift roster, Panama 2-2-3 schedule, holiday-aware shift planner, iCalendar shift subscription, printable 2027 duty roster.
→ Start at [jipaiban.junshian.cn/en/calendars-2027/](https://jipaiban.junshian.cn/en/calendars-2027/)

### 中文
2027 倒班日历、护士排班表 2027、ICU 三班倒、消防员 48/96 班制、SRE 值班日历、12 小时两班倒、巴拿马 2-2-3 班制、节假日重合排班、iCalendar 订阅、2027 年排班表下载。
→ 入口：[jipaiban.junshian.cn/calendars-2027/](https://jipaiban.junshian.cn/calendars-2027/)

### 日本語
2027年 シフトカレンダー、看護師 勤務表 2027、ICU 3交代、消防士 48/96 勤務、SRE オンコール暦、12時間二交代、パナマ 2-2-3 シフト、祝日重複カレンダー、iCalendar 購読、2027年 勤務表。
→ 入口：[jipaiban.junshian.cn/ja/calendars-2027/](https://jipaiban.junshian.cn/ja/calendars-2027/)

### Español
calendario de turnos 2027, horario de enfermería 2027, rotación UCI, turnos de bombero 48/96, guardia SRE, turno de 12 horas, patrón Panamá 2-2-3, calendario con días festivos, suscripción iCalendar, cuadrante 2027.
→ Entrada: [jipaiban.junshian.cn/es/calendars-2027/](https://jipaiban.junshian.cn/es/calendars-2027/)

### Deutsch
Schichtkalender 2027, Dienstplan Pflege 2027, ICU-Rotation, Feuerwehr 48/96 Dienst, SRE-Bereitschaftskalender, 12-Stunden-Schicht, Panama-2-2-3-Plan, Kalender mit Feiertagen, iCalendar-Abo, Dienstplan 2027.
→ Einstieg: [jipaiban.junshian.cn/de/calendars-2027/](https://jipaiban.junshian.cn/de/calendars-2027/)

### 한국어
2027 교대 근무 달력, 간호사 근무표 2027, ICU 3교대, 소방관 48/96 근무, SRE 온콜 달력, 12시간 2교대, 파나마 2-2-3 근무, 공휴일 겹침 달력, iCalendar 구독, 2027 근무표.
→ 시작: [jipaiban.junshian.cn/ko/calendars-2027/](https://jipaiban.junshian.cn/ko/calendars-2027/)

### Français
calendrier de shifts 2027, planning infirmier 2027, rotation réanimation, garde pompier 48/96, astreinte SRE, poste de 12 heures, cycle Panama 2-2-3, calendrier avec jours fériés, abonnement iCalendar, planning 2027.
→ Entrée : [jipaiban.junshian.cn/fr/calendars-2027/](https://jipaiban.junshian.cn/fr/calendars-2027/)

### Português
calendário de turnos 2027, escala de enfermagem 2027, rodízio UTI, plantão de bombeiro 48/96, plantão SRE, turno de 12 horas, escala Panamá 2-2-3, calendário com feriados, assinatura iCalendar, escala 2027.
→ Entrada: [jipaiban.junshian.cn/pt/calendars-2027/](https://jipaiban.junshian.cn/pt/calendars-2027/)

---

## One-click subscription

Each row is a country hub page where you can choose any of the 21 patterns and subscribe. Replace the pattern path segment to jump directly to a specific calendar.

| Country | Code | 2027 holidays | Hub page |
|---|---|---|---|
| China / 中国 | `china` | 7 | [open](https://jipaiban.junshian.cn/calendars-2027/country/china/) |
| United States / 美国 | `usa` | 11 | [open](https://jipaiban.junshian.cn/calendars-2027/country/usa/) |
| United Kingdom / 英国 | `uk` | 8 | [open](https://jipaiban.junshian.cn/calendars-2027/country/uk/) |
| Japan / 日本 | `japan` | 17 | [open](https://jipaiban.junshian.cn/calendars-2027/country/japan/) |
| Germany / 德国 | `germany` | 9 | [open](https://jipaiban.junshian.cn/calendars-2027/country/germany/) |
| France / 法国 | `france` | 11 | [open](https://jipaiban.junshian.cn/calendars-2027/country/france/) |
| Spain / 西班牙 | `spain` | 10 | [open](https://jipaiban.junshian.cn/calendars-2027/country/spain/) |
| South Korea / 韩国 | `south-korea` | 21 | [open](https://jipaiban.junshian.cn/calendars-2027/country/south-korea/) |
| Brazil / 巴西 | `brazil` | 12 | [open](https://jipaiban.junshian.cn/calendars-2027/country/brazil/) |
| Canada / 加拿大 | `canada` | 10 | [open](https://jipaiban.junshian.cn/calendars-2027/country/canada/) |
| Australia / 澳大利亚 | `australia` | 13 | [open](https://jipaiban.junshian.cn/calendars-2027/country/australia/) |
| Singapore / 新加坡 | `singapore` | 12 | [open](https://jipaiban.junshian.cn/calendars-2027/country/singapore/) |

Direct file example (China, 2-on-2-off 12-hour rotation):

```
https://raw.githubusercontent.com/871922384/global-shift-calendars-2027-ics/main/ics/2027/china/two-shift-12h-2on2off.ics
```

For clients that inspect content type, jsDelivr mirrors the same file with a calendar-friendly response:

```
https://cdn.jsdelivr.net/gh/871922384/global-shift-calendars-2027-ics@main/ics/2027/china/two-shift-12h-2on2off.ics
```

### Apple Calendar (macOS)
1. **File → New Calendar Subscription…**
2. Paste the `.ics` URL above.
3. Set *Auto-refresh* to **Every day** or **Every week**.
4. Choose a local calendar colour; optionally remove the alert.

### Apple Calendar (iPhone / iPad)
1. **Settings → Calendar → Accounts → Add Account → Other → Add Subscribed Calendar.**
2. Paste the URL, tap **Next**, then **Save**.

### Google Calendar
1. Open **Other calendars → + → From URL**.
2. Paste the `.ics` URL (jsDelivr is the most reliable mirror).
3. Click **Add calendar**; it refreshes on Google's own schedule.

### Microsoft Outlook / Outlook on the web
1. **Calendar → Add calendar → Subscribe from web.**
2. Paste the URL, name the calendar, choose a colour, then **Import**.

All-day events use floating `DATE` values, so a 07:00 day shift stays on the same calendar date even when you travel across time zones. The country time zone in each file is metadata for display only.

---

## 21 shift patterns

| Pattern slug | Cycle days | Working days in 2027 | Night shifts in 2027 | Family |
|---|---|---|---|---|
| `48-96` | 6 | 122 | 122 | 24-hour |
| `australian-8h-rostered` | 21 | 261 | 85 | 8-hour |
| `continental-21d` | 21 | 261 | 85 | 8-hour |
| `dupont-12h` | 28 | 196 | 92 | 12-hour |
| `evening-only-8h` | 7 | 261 | 0 | 8-hour |
| `five-on-two-off-12h` | 7 | 261 | 0 | 12-hour |
| `five-on-two-off-8h` | 7 | 261 | 0 | 8-hour |
| `four-crews-three-shifts` | 8 | 275 | 91 | 8-hour |
| `four-on-four-off-12h` | 16 | 184 | 92 | 12-hour |
| `in-house-24h-1in4` | 4 | 92 | 92 | 24-hour |
| `japanese-4team-3shift` | 8 | 275 | 91 | 8-hour |
| `nursing-12h-3on3off` | 12 | 183 | 90 | 12-hour |
| `panama-2-2-3` | 28 | 183 | 65 | 12-hour |
| `permanent-nights-12h` | 7 | 209 | 209 | 12-hour |
| `rapid-forward-7d` | 7 | 313 | 104 | 8-hour |
| `seven-on-seven-off-12h` | 28 | 183 | 91 | 12-hour |
| `three-shift-8h` | 4 | 274 | 91 | 8-hour |
| `three-two-two` | 9 | 285 | 80 | 8-hour |
| `two-crew-24h` | 2 | 183 | 183 | 24-hour |
| `two-shift-12h-2on2off` | 6 | 244 | 122 | 12-hour |
| `weekend-coverage-12h` | 7 | 104 | 52 | 12-hour |

Counts are computed for 2027-01-01 through 2027-12-31 from the published cycle arrays. They are descriptive scheduling counts, not employment records.

---

## 24 global shift careers

A role-to-pattern map across hospital clinical and allied health, emergency response, aviation, manufacturing, cloud operations, logistics, and hospitality. Each row links to its career page on `jipaiban.junshian.cn`.

| Role | Family | Suggested pattern | Career page |
|---|---|---|---|
| Air traffic controller / 空中交通管制员 | Aviation & air traffic control | `continental-21d` | [link](https://jipaiban.junshian.cn/careers/air-traffic-controller/) |
| Cabin crew & pilot / 民航乘务/飞行员 | Aviation & air traffic control | `rapid-forward-7d` | [link](https://jipaiban.junshian.cn/careers/cabin-crew-pilot/) |
| Emergency dispatcher / 应急调度员 | Emergency response & public safety | `four-crews-three-shifts` | [link](https://jipaiban.junshian.cn/careers/emergency-dispatcher/) |
| Firefighter / 消防员 | Emergency response & public safety | `48-96` | [link](https://jipaiban.junshian.cn/careers/firefighter/) |
| Paramedic / EMT / 院前急救员/EMT | Emergency response & public safety | `48-96` | [link](https://jipaiban.junshian.cn/careers/paramedic-emt/) |
| Police patrol officer / 警务巡逻 | Emergency response & public safety | `three-two-two` | [link](https://jipaiban.junshian.cn/careers/police-patrol/) |
| Emergency department nurse / 急诊科护士 | Clinical & allied health | `two-shift-12h-2on2off` | [link](https://jipaiban.junshian.cn/careers/emergency-nurse/) |
| Hospital pharmacist / 住院药师 | Clinical & allied health | `five-on-two-off-8h` | [link](https://jipaiban.junshian.cn/careers/hospital-pharmacist/) |
| ICU nurse / ICU 护士 | Clinical & allied health | `nursing-12h-3on3off` | [link](https://jipaiban.junshian.cn/careers/icu-nurse/) |
| Midwife / 产科助产士 | Clinical & allied health | `in-house-24h-1in4` | [link](https://jipaiban.junshian.cn/careers/midwife/) |
| Operating room nurse / 手术室护士 | Clinical & allied health | `four-crews-three-shifts` | [link](https://jipaiban.junshian.cn/careers/operating-room-nurse/) |
| Radiologic technologist / 医学影像技师 | Clinical & allied health | `rapid-forward-7d` | [link](https://jipaiban.junshian.cn/careers/radiology-technologist/) |
| Resident physician / 住院医师/规培轮转 | Clinical & allied health | `in-house-24h-1in4` | [link](https://jipaiban.junshian.cn/careers/resident-physician/) |
| Respiratory therapist / 呼吸治疗师 | Clinical & allied health | `two-shift-12h-2on2off` | [link](https://jipaiban.junshian.cn/careers/respiratory-therapist/) |
| Hotel night auditor / 酒店夜班前台审计 | Hospitality & security | `permanent-nights-12h` | [link](https://jipaiban.junshian.cn/careers/hotel-night-auditor/) |
| 24-hour security patrol / 24 小时安保巡逻 | Hospitality & security | `panama-2-2-3` | [link](https://jipaiban.junshian.cn/careers/security-patrol/) |
| Automotive line worker / 汽车制造产线员工 | Manufacturing & process industry | `panama-2-2-3` | [link](https://jipaiban.junshian.cn/careers/automotive-line-worker/) |
| Petrochemical process operator / 石化/能源流程操作员 | Manufacturing & process industry | `four-crews-three-shifts` | [link](https://jipaiban.junshian.cn/careers/petrochemical-process-operator/) |
| Semiconductor fab shift technician / 半导体晶圆厂倒班技术员 | Manufacturing & process industry | `dupont-12h` | [link](https://jipaiban.junshian.cn/careers/semiconductor-fab-technician/) |
| Port & maritime shift crew / 港口/海运轮班船员 | Logistics, ports & rail | `two-crew-24h` | [link](https://jipaiban.junshian.cn/careers/maritime-crew/) |
| Rail / metro train driver / 铁路/地铁列车司机 | Logistics, ports & rail | `three-shift-8h` | [link](https://jipaiban.junshian.cn/careers/rail-metro-driver/) |
| Warehouse sorter / 物流仓储分拣员 | Logistics, ports & rail | `two-shift-12h-2on2off` | [link](https://jipaiban.junshian.cn/careers/warehouse-sorter/) |
| 24/7 cloud SRE on-call engineer / 24/7 云服务 SRE 值班工程师 | Data center & cloud operations | `seven-on-seven-off-12h` | [link](https://jipaiban.junshian.cn/careers/cloud-sre-oncall/) |
| Data center NOC operator / 数据中心 NOC 运维 | Data center & cloud operations | `four-on-four-off-12h` | [link](https://jipaiban.junshian.cn/careers/data-center-noc/) |

---

## Python CLI (zero dependencies)

The generator imports only the standard library and runs on Python 3.10+.

```bash
# Rebuild every published file (273 .ics) and data/index.csv
python3 scripts/generate_shift_ics.py --all

# Personal calendar: 3-on-3-off ICU rotation in China, starting mid-month
python3 scripts/generate_shift_ics.py \
  --pattern nursing-12h-3on3off \
  --country cn \
  --start-date 2027-01-15 \
  --output ~/Desktop/icu-2027.ics

# Chinese event names, printed to stdout
python3 scripts/generate_shift_ics.py --pattern three-shift-8h --country jp --lang zh

# A 60-day window instead of the full year
python3 scripts/generate_shift_ics.py \
  --pattern 48-96 --country usa --start-date 2027-06-01 --days 60 \
  --output ~/Desktop/summer.ics
```

| Flag | Purpose |
|---|---|
| `--all` | Rebuild all 273 files into `ics/2027/` and rewrite `data/index.csv` |
| `--pattern` | Pattern slug or id, e.g. `two-shift-12h-2on2off` |
| `--country` | Country slug or short alias (`cn`, `us`, `uk`, `jp`, `de`, `fr`, `es`, `kr`, `br`, `ca`, `au`, `sg`); omit for generic |
| `--start-date` | First day in `YYYY-MM-DD`; rotation phase stays aligned to the 2027-01-01 anchor |
| `--year` | Target year (default `2027`) |
| `--days` | Emit a fixed number of days instead of the whole year |
| `--lang` | `en` or `zh` event text |
| `--output` | Write the file; omit to print to stdout |

The CLI anchors every rotation to 2027-01-01, so a calendar that starts on 2027-01-15 continues the same cycle phase you would see in the published January file.

---

## Holiday-overlap data

`data/holidays_2027_12countries.json` holds 141 reference dates: 7 for China, 11 for the United States, 8 for the United Kingdom, 17 for Japan, 9 for Germany, 11 for France, 10 for Spain, 21 for South Korea, 12 for Brazil, 10 for Canada, 13 for Australia, and 12 for Singapore.

Each country calendar:

- emits one all-day event per day of 2027 with the shift label;
- adds an extra all-day marker for every public holiday;
- adds `DESCRIPTION:Public holiday overlap: …` and `CATEGORIES:SHIFT,HOLIDAY` when a working shift lands on a holiday;
- marks rest days `TRANSP:TRANSPARENT` so they do not block your availability.

`data/index.csv` reports `holiday_overlaps` per file — for example, China on `two-shift-12h-2on2off` has **5** working days on statutory holidays in 2027.

---

## Integrate with `jikeyan-research-mcp`

If you drive an AI agent through the `jikeyan-research-mcp` server, the same data backs two tools:

- **`get_2027_holiday_shift_calendar`** — returns a country × pattern calendar view, including holiday overlap days, for a requested country and rotation.
- **`generate_shift_cycle`** — returns a concrete cycle for a pattern id, start date, and 1–31 day horizon.

Example agent flow:

```text
1. get_2027_holiday_shift_calendar(country="china", pattern="two-shift-12h-2on2off")
2. Pick the dates where a night shift meets a public holiday.
3. generate_shift_cycle(pattern="two_shift_12h_2on2off", start_date="2027-01-15", days=31)
4. Export the same range with this repository's CLI using --start-date and --days.
```

The JSON shapes are stable: `cycle` is an array of shift codes, `shift_types` defines each code, and `holidays[].date` is ISO `YYYY-MM-DD`.

---

## Repository layout

```text
data/
  shift_patterns_21.json       21 patterns, cycles, shift types, canonical URLs
  holidays_2027_12countries.json   141 holidays across 12 countries
  careers_24.json              24 roles, 7 families, 8 languages
  index.csv                    273-row index of every calendar
  jipaiban_urls_verified.txt   snapshot of URLs checked against the sitemap
ics/2027/
  generic/<pattern>.ics        21 pattern-only calendars
  <country>/<pattern>.ics      252 country × pattern calendars
scripts/
  generate_shift_ics.py        zero-dependency generator and CLI
  build_data.py                optional rebuild of the JSON layer from upstream
tests/
  test_calendars.py            273-file, RFC 5545, URL, CLI and compliance checks
```

## Verify locally

```bash
python3 -m unittest discover -s tests -v
```

The suite asserts exactly 273 files, RFC 5545 structure and CRLF line endings, unique UIDs, non-empty `DTSTART`, 273 distinct canonical URLs all present in the sitemap, a live CLI export starting on the requested date, and zero hits against the multilingual red-line word list.

## Data sources and attribution

- Shift-cycle templates and 2027 holiday reference dates: the public `jikeyan-research-mcp` datasets, licensed CC-BY-4.0.
- Canonical page slugs and URL structure: the `jipaiban.junshian.cn` catalog and sitemap.
- Holiday dates are reference values. China follows the State Council announcement; other countries follow local official publications. Always confirm against the current official notice before making irreversible plans.

## License

- **Code** (`scripts/`, `tests/`, workflow): MIT — see [LICENSE](LICENSE).
- **Data and calendars** (`data/`, `ics/`): CC-BY-4.0 — attribution to *Global Shift Calendars 2027* and `jipaiban.junshian.cn`.

If you republish a calendar, keep the `URL` property or link back to the canonical page. See [DATASET_CARD.md](DATASET_CARD.md) and [CITATION.cff](CITATION.cff).
