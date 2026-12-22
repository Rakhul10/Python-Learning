"""
Cricbuzz Cricket Schedule Web Scraper
Scrapes upcoming matches across all Cricbuzz schedule tabs
(International, T20 Leagues, Domestic, Women, All Matches)
and exports each tab to a separate sheet in an Excel workbook.
"""

from datetime import datetime, timezone, timedelta
import json
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

BASE_URL = "https://www.cricbuzz.com"
OUTPUT_FILE = Path(__file__).parent / "cricbuzz_schedule.xlsx"

SCHEDULE_TABS: dict[str, str] = {
    "International": f"{BASE_URL}/cricket-schedule/upcoming-series/international",
    "T20 Leagues": f"{BASE_URL}/cricket-schedule/upcoming-series/league",
    "Domestic": f"{BASE_URL}/cricket-schedule/upcoming-series/domestic",
    "Women": f"{BASE_URL}/cricket-schedule/upcoming-series/women",
    "All Matches": f"{BASE_URL}/cricket-schedule/upcoming-series/all",
}

COLUMNS = [
    "Date",
    "Series",
    "Match",
    "Venue",
    "Start Time (IST)",
    "Start Time (UTC)",
    "Match URL",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


def fetch_page(session: requests.Session, url: str) -> str:
    """Fetch the HTML content of the given URL."""
    response = session.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return response.text


def _collect_sports_events(node: object, results: list[dict]) -> None:
    """Recursively collect all SportsEvent dictionaries from a JSON-LD structure."""
    if isinstance(node, dict):
        if node.get("@type") == "SportsEvent":
            results.append(node)
        for value in node.values():
            _collect_sports_events(value, results)
    elif isinstance(node, list):
        for item in node:
            _collect_sports_events(item, results)


def parse_json_ld_times(soup: BeautifulSoup) -> dict[tuple[str, ...], dict[str, str]]:
    """
    Extract match start times from JSON-LD SportsEvent schema embedded in the page.
    Returns a lookup keyed by (event_name_lower, team1, team2) as well as (team1, team2).
    """
    time_lookup: dict[tuple[str, ...], dict[str, str]] = {}
    ist = timezone(timedelta(hours=5, minutes=30))

    events: list[dict] = []
    for script in soup.find_all("script", type="application/ld+json"):
        raw = script.string
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            continue
        _collect_sports_events(data, events)

    for event in events:
        competitors = event.get("competitor", [])
        start_iso = event.get("startDate", "")
        event_name = event.get("name", "").strip().lower()
        if len(competitors) >= 2 and start_iso:
            t1 = competitors[0].get("name", "").strip().lower()
            t2 = competitors[1].get("name", "").strip().lower()
            try:
                dt_utc = datetime.fromisoformat(start_iso.replace("Z", "+00:00"))
                dt_ist = dt_utc.astimezone(ist)
                info = {
                    "start_utc": dt_utc.strftime("%Y-%m-%d %H:%M UTC"),
                    "start_ist": dt_ist.strftime("%Y-%m-%d %I:%M %p IST"),
                }
                if event_name:
                    time_lookup[(event_name, t1, t2)] = info
                    time_lookup[(event_name, t2, t1)] = info
                time_lookup.setdefault((t1, t2), info)
                time_lookup.setdefault((t2, t1), info)
            except ValueError:
                continue

    return time_lookup


def find_match_time(
    match_title: str,
    series_name: str,
    time_lookup: dict[tuple[str, ...], dict[str, str]],
) -> dict[str, str]:
    """Match a match title & series to its start time from JSON-LD."""
    parts = [part.strip() for part in match_title.split(",", 1)]
    teams_part = parts[0]
    match_desc = parts[1] if len(parts) > 1 else ""

    if " vs " in teams_part:
        t1, t2 = [part.strip().lower() for part in teams_part.split(" vs ", 1)]
        if match_desc and series_name:
            exact_name = f"{match_desc}, {series_name}".lower()
            if (exact_name, t1, t2) in time_lookup:
                return time_lookup[(exact_name, t1, t2)]
        if (t1, t2) in time_lookup:
            return time_lookup[(t1, t2)]
    return {"start_utc": "", "start_ist": ""}


def scrape_cricbuzz_schedule(html: str) -> list[dict[str, str]]:
    """Parse upcoming cricket matches from a Cricbuzz schedule HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    time_lookup = parse_json_ld_times(soup)
    matches: list[dict[str, str]] = []

    # Desktop schedule blocks: <div class="hidden wb:block mt-2">
    date_blocks = soup.find_all(
        "div",
        class_=lambda c: c and "hidden" in c.split() and "wb:block" in c.split() and "mt-2" in c.split(),
    )

    for block in date_blocks:
        date_header = block.find("h3")
        if not date_header:
            continue
        match_date = date_header.get_text(" ", strip=True)

        # Each series row has class "w-full flex items-start"
        series_rows = block.find_all(
            "div",
            class_=lambda c: c and "w-full" in c.split() and "flex" in c.split() and "items-start" in c.split(),
        )

        for row in series_rows:
            series_link = row.find("a", href=lambda h: h and "/cricket-series/" in h)
            series_name = series_link.get_text(" ", strip=True) if series_link else ""

            match_links = row.find_all("a", href=lambda h: h and "/live-cricket-scores/" in h)
            for link in match_links:
                venue_div = link.find("div")
                venue = " ".join(venue_div.get_text(" ", strip=True).split()).replace(" ,", ",") if venue_div else ""

                # Extract match text without the nested venue div
                link_copy = BeautifulSoup(str(link), "html.parser").find("a")
                if link_copy:
                    for inner_div in link_copy.find_all("div"):
                        inner_div.decompose()
                    match_title = " ".join(link_copy.get_text(" ", strip=True).split())
                    match_title = match_title.replace(" ,", ",")
                else:
                    match_title = link.get("title", "").strip()

                href = link.get("href", "")
                match_url = f"{BASE_URL}{href}" if href.startswith("/") else href
                time_info = find_match_time(match_title, series_name, time_lookup)

                matches.append(
                    {
                        "Date": match_date,
                        "Series": series_name,
                        "Match": match_title,
                        "Venue": venue,
                        "Start Time (IST)": time_info["start_ist"],
                        "Start Time (UTC)": time_info["start_utc"],
                        "Match URL": match_url,
                    }
                )

    return matches


def format_worksheet(ws) -> None:
    """Apply header styling, auto-fitted column widths, freeze panes, and filters."""
    header_fill = PatternFill(start_color="009270", end_color="009270", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")

    for col_idx in range(1, ws.max_column + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for col_idx in range(1, ws.max_column + 1):
        col_letter = get_column_letter(col_idx)
        max_len = 0
        for row_idx in range(1, ws.max_row + 1):
            val = ws.cell(row=row_idx, column=col_idx).value
            max_len = max(max_len, len(str(val)) if val is not None else 0)
        ws.column_dimensions[col_letter].width = min(max_len + 4, 65)

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def export_tabs_to_excel(tab_results: dict[str, list[dict[str, str]]], output_path: Path) -> None:
    """Export all scraped tabs to separate formatted sheets in a single Excel workbook."""
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet_name, matches in tab_results.items():
            df = pd.DataFrame(matches, columns=COLUMNS)
            df.to_excel(writer, sheet_name=sheet_name, index=False)
            format_worksheet(writer.sheets[sheet_name])


def main() -> None:
    tab_results: dict[str, list[dict[str, str]]] = {}

    with requests.Session() as session:
        for tab_name, url in SCHEDULE_TABS.items():
            print(f"Fetching [{tab_name}] from: {url}")
            html = fetch_page(session, url)
            matches = scrape_cricbuzz_schedule(html)
            tab_results[tab_name] = matches
            print(f"  -> Found {len(matches)} matches")

    export_tabs_to_excel(tab_results, OUTPUT_FILE)
    total = sum(len(m) for m in tab_results.values())
    print(f"\nDone! Exported {len(tab_results)} sheets ({total} total rows) to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
