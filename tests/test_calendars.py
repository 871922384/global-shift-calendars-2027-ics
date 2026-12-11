"""Automated checks for the 2027 global shift calendar dataset.

Run with:
    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICS_ROOT = ROOT / "ics" / "2027"
INDEX = ROOT / "data" / "index.csv"
PATTERNS = ROOT / "data" / "shift_patterns_21.json"
HOLIDAYS = ROOT / "data" / "holidays_2027_12countries.json"
CAREERS = ROOT / "data" / "careers_24.json"
VERIFIED_URLS = ROOT / "data" / "jipaiban_urls_verified.txt"
SITEMAP = Path("/Users/rex/code/astro_junshian/site-icon18/dist/jipaiban/sitemap.xml")

REQUIRED_HEADERS = [
    "country", "pattern", "cycle_days", "work_days",
    "night_shifts", "holiday_overlaps", "ics_path",
    "raw_github_url", "jipaiban_web_url",
]

# Compliance terms are checked case-insensitively for Latin scripts and as
# plain substrings for CJK scripts. tests/ is excluded because this list is
# its own source. Keep in sync with DATASET_CARD.md and README.md.
FORBIDDEN_LATIN = [
    "salary", "salaries", "payroll", "wage", "wages", "overtime",
    "timesheet", "hourly rate", "hourly pay", "shift differential",
    "night differential", "time clock", "punch clock", "pay calculator",
    "gehalt", "lohn", "überstunden", "stundenlohn", "zuschlag",
    "salaire", "paie", "heures supplémentaires", "prime de nuit",
    "salario", "sueldo", "nómina", "horas extra", "plus nocturno",
    "salário", "folha de pagamento", "hora extra", "adicional noturno",
]
FORBIDDEN_CJK = [
    "工资", "薪资", "薪水", "薪酬", "加班费", "加班", "时薪", "津贴",
    "考勤", "打卡", "給与", "給料", "残業代", "残業", "時給", "手当",
    "급여", "임금", "야간수당", "초과근무", "시급",
]


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def unfold(text: str) -> str:
    """RFC 5545 unfolding, tolerant of CRLF or LF after text-mode reads."""
    return text.replace("\r\n ", "").replace("\n ", "")


def sitemap_urls() -> set[str]:
    """Live sitemap when present, otherwise the committed verified snapshot."""
    if SITEMAP.exists():
        text = SITEMAP.read_text(encoding="utf-8")
        return set(re.findall(r"<loc>(.*?)</loc>", text))
    return set(VERIFIED_URLS.read_text(encoding="utf-8").split())


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.patterns = load_json(PATTERNS)
        cls.holidays = load_json(HOLIDAYS)
        cls.careers = load_json(CAREERS)

    # ---- structure and counts -------------------------------------------
    def test_dataset_meta(self) -> None:
        self.assertEqual(self.patterns["count"], 21)
        self.assertEqual(len(self.patterns["patterns"]), 21)
        self.assertEqual(self.holidays["country_count"], 12)
        self.assertEqual(self.holidays["holiday_count"], 141)
        self.assertEqual(self.careers["count"], 24)
        self.assertEqual(len(self.careers["careers"]), 24)

    def test_exactly_273_ics_files(self) -> None:
        files = sorted(ICS_ROOT.rglob("*.ics"))
        self.assertEqual(len(files), 273, f"expected 273 .ics, found {len(files)}")
        generic = sorted((ICS_ROOT / "generic").glob("*.ics"))
        self.assertEqual(len(generic), 21)
        country_dirs = sorted(p for p in ICS_ROOT.iterdir() if p.is_dir() and p.name != "generic")
        self.assertEqual(len(country_dirs), 12)
        slugs = {c["slug"] for c in self.holidays["countries"]}
        self.assertEqual({p.name for p in country_dirs}, slugs)
        for cdir in country_dirs:
            self.assertEqual(len(list(cdir.glob("*.ics"))), 21, cdir)

    def test_pattern_slugs_match_files(self) -> None:
        slugs = {p["slug"] for p in self.patterns["patterns"]}
        generic = {p.stem for p in (ICS_ROOT / "generic").glob("*.ics")}
        self.assertEqual(generic, slugs)

    # ---- RFC 5545 basics ------------------------------------------------
    def test_rfc5545_structure_all_files(self) -> None:
        files = sorted(ICS_ROOT.rglob("*.ics"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(path=str(path.relative_to(ROOT))):
                raw = path.read_bytes()
                self.assertTrue(raw.startswith(b"BEGIN:VCALENDAR\r\n"), "must start with BEGIN:VCALENDAR + CRLF")
                self.assertTrue(raw.endswith(b"END:VCALENDAR\r\n"), "must end with END:VCALENDAR + CRLF")
                self.assertNotIn(b"\n", raw.replace(b"\r\n", b""), "bare LF found; RFC 5545 requires CRLF")
                for token in (b"VERSION:2.0", b"PRODID:", b"BEGIN:VEVENT", b"END:VEVENT"):
                    self.assertIn(token, raw, f"missing {token!r}")
                text = raw.decode("utf-8")
                # Every VEVENT must carry a non-empty DTSTART and UID.
                events = unfold(text).split("BEGIN:VEVENT")[1:]
                self.assertGreater(len(events), 0)
                for event in events:
                    self.assertRegex(event, r"(?m)^DTSTART;VALUE=DATE:\d{8}\r?$", "missing/empty DTSTART")
                    self.assertRegex(event, r"(?m)^UID:.+\r?$", "missing/empty UID")
                    self.assertRegex(event, r"(?m)^DTSTAMP:\d{8}T\d{6}Z\r?$", "missing/empty DTSTAMP")
                self.assertIn("END:VCALENDAR", text)
                self.assertNotIn("DTSTART:\r\n", text)

    def test_max_line_length(self) -> None:
        """RFC 5545 asks that content lines stay within 75 octets."""
        offenders = []
        for path in sorted(ICS_ROOT.rglob("*.ics")):
            for line in path.read_bytes().split(b"\r\n"):
                if len(line) > 75:
                    offenders.append(f"{path.name}:{len(line)}")
        self.assertEqual(offenders, [], offenders[:10])

    def test_uid_unique_within_file(self) -> None:
        for path in sorted(ICS_ROOT.rglob("*.ics")):
            text = unfold(path.read_text(encoding="utf-8"))
            uids = re.findall(r"(?m)^UID:(\S+)\r?$", text)
            self.assertEqual(len(uids), len(set(uids)), f"duplicate UID in {path}")

    def test_calendar_points_at_real_jipaiban_url(self) -> None:
        urls = sitemap_urls()
        for path in sorted(ICS_ROOT.rglob("*.ics")):
            text = unfold(path.read_text(encoding="utf-8"))
            m = re.search(r"(?m)^URL:(\S+)\r?$", text)
            self.assertIsNotNone(m, f"no URL property in {path}")
            self.assertIn(m.group(1), urls, f"{m.group(1)} not in sitemap")

    # ---- index.csv ------------------------------------------------------
    def test_index_csv(self) -> None:
        with INDEX.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, REQUIRED_HEADERS)
            rows = list(reader)
        self.assertEqual(len(rows), 273)
        self.assertEqual(sum(1 for r in rows if r["country"] == "generic"), 21)
        countries = sorted({r["country"] for r in rows if r["country"] != "generic"})
        self.assertEqual(len(countries), 12)
        for row in rows:
            self.assertTrue((ROOT / row["ics_path"]).exists(), row["ics_path"])
            self.assertTrue(row["raw_github_url"].endswith(row["ics_path"]))
            self.assertEqual(int(row["cycle_days"]) > 0, True)
            self.assertGreaterEqual(int(row["work_days"]), 0)
            self.assertLessEqual(int(row["work_days"]), 365)
            self.assertGreaterEqual(int(row["night_shifts"]), 0)
            self.assertGreaterEqual(int(row["holiday_overlaps"]), 0)
            if row["country"] == "generic":
                self.assertEqual(int(row["holiday_overlaps"]), 0)

    def test_every_index_url_is_in_sitemap(self) -> None:
        urls = sitemap_urls()
        with INDEX.open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        missing = [r["jipaiban_web_url"] for r in rows if r["jipaiban_web_url"] not in urls]
        self.assertEqual(missing, [], f"dead links: {missing[:5]}")
        # Every country/pattern pair must map to a distinct canonical page.
        self.assertEqual(len({r["jipaiban_web_url"] for r in rows}), 273)

    def test_career_links_are_real(self) -> None:
        urls = sitemap_urls()
        for career in self.careers["careers"]:
            self.assertIn(career["career_page_url"], urls)
            self.assertIn(career["career_page_url_en"], urls)

    # ---- CLI ------------------------------------------------------------
    def test_cli_custom_generation(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="gsc2027-"))
        try:
            out = tmp / "test_shift.ics"
            proc = subprocess.run(
                [
                    sys.executable, str(ROOT / "scripts" / "generate_shift_ics.py"),
                    "--pattern", "two-shift-12h-2on2off",
                    "--country", "cn",
                    "--start-date", "2027-01-15",
                    "--output", str(out),
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(out.exists())
            raw = out.read_bytes()
            self.assertTrue(raw.startswith(b"BEGIN:VCALENDAR\r\n"))
            self.assertTrue(raw.endswith(b"END:VCALENDAR\r\n"))
            text = unfold(raw.decode("utf-8"))
            first = re.search(r"(?m)^DTSTART;VALUE=DATE:(\d{8})", text)
            self.assertEqual(first.group(1), "20270115")
            self.assertIn("https://jipaiban.junshian.cn/calendars-2027/country/china/two-shift-12h-2on2off/", text)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_cli_zh_and_stdout(self) -> None:
        proc = subprocess.run(
            [
                sys.executable, str(ROOT / "scripts" / "generate_shift_ics.py"),
                "--pattern", "three-shift-8h", "--country", "jp",
                "--start-date", "2027-03-01", "--days", "10", "--lang", "zh",
            ],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("BEGIN:VCALENDAR", proc.stdout)
        self.assertIn("END:VCALENDAR", proc.stdout)
        self.assertIn("早班", proc.stdout)

    def test_cli_rejects_unknown_pattern(self) -> None:
        proc = subprocess.run(
            [
                sys.executable, str(ROOT / "scripts" / "generate_shift_ics.py"),
                "--pattern", "does-not-exist", "--output", "/tmp/never.ics",
            ],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("unknown pattern", proc.stderr)
        self.assertFalse(Path("/tmp/never.ics").exists())

    # ---- holiday overlap correctness ------------------------------------
    def test_china_overlap_count_matches_ics(self) -> None:
        with INDEX.open(encoding="utf-8", newline="") as fh:
            row = next(
                r for r in csv.DictReader(fh)
                if r["country"] == "china" and r["pattern"] == "two-shift-12h-2on2off"
            )
        self.assertEqual(int(row["holiday_overlaps"]), 5)
        text = (ROOT / row["ics_path"]).read_text(encoding="utf-8")
        marked = text.count("CATEGORIES:SHIFT,HOLIDAY")
        self.assertEqual(marked, 5)

    # ---- compliance -----------------------------------------------------
    def test_compliance_denylist_zero_hits(self) -> None:
        skip_dirs = {".git", "tests", "__pycache__", "node_modules", ".github"}
        text_suffixes = {".md", ".json", ".csv", ".py", ".yml", ".yaml", ".txt", ".cff", ".ics"}
        hits: list[str] = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if any(part in skip_dirs for part in path.relative_to(ROOT).parts):
                continue
            if path.suffix not in text_suffixes:
                continue
            content = path.read_text(encoding="utf-8", errors="ignore").lower()
            for term in FORBIDDEN_LATIN:
                if re.search(rf"\b{re.escape(term)}\b", content):
                    hits.append(f"{path.relative_to(ROOT)}: {term}")
            for term in FORBIDDEN_CJK:
                if term in content:
                    hits.append(f"{path.relative_to(ROOT)}: {term}")
        self.assertEqual(hits, [], "compliance terms found:\n" + "\n".join(hits[:20]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
