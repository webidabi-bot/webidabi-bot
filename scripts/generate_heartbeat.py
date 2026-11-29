#!/usr/bin/env python3
"""Generate the static AIOS Heartbeat profile graphic.

Directed by webi. Prepared by Codex (AI assistant).

The public pulse is the combined contribution calendar visible to a logged-out
GitHub visitor. It may include anonymized private or internal activity; the
public calendar cannot identify which contributions, if any, are private.

The companion rails use aggregate local-history metadata only. They count
recorded assistant sessions, not GitHub contributions or authored changes.
No prompts, repository paths, messages, or session identifiers are embedded.
"""

from datetime import date, timedelta
from pathlib import Path


SNAPSHOT = {
    "account": "webidabi-bot",
    "retrieved_at": "2026-11-29T22:56:04.231Z",
    "assistant_observed_at": "2026-11-29T22:56:05.952Z",
    "start": date(2025, 11, 30),
    "end": date(2026, 11, 29),
    "displayed_total": 4899,
    "active_days": 136,
    "daily_counts": (
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 3,
        7, 2, 0, 6, 2, 0, 38, 32, 8, 5, 1, 6, 9, 16,
        22, 5, 24, 23, 32, 21, 16, 29, 0, 0, 0, 2, 9, 1,
        11, 1, 5, 1, 2, 0, 0, 0, 15, 19, 1, 0, 0, 0,
        0, 0, 0, 25, 4, 19, 35, 20, 17, 14, 23, 21, 21, 18,
        12, 23, 12, 17, 4, 44, 0, 0, 23, 7, 25, 19, 11, 14,
        15, 2, 2, 10, 93, 71, 65, 79, 165, 0, 12, 2, 2, 2,
        20, 59, 33, 69, 26, 5, 2, 2, 63, 158, 118, 122, 49, 54,
        10, 16, 1, 2, 47, 197, 194, 94, 11, 88, 13, 35, 92, 14,
        30, 1, 1, 0, 0, 0, 0, 0, 16, 23, 11, 16, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0,
        51, 40, 8, 22, 31, 0, 36, 41, 27, 16, 74, 38, 105, 107,
        164, 0, 11, 56, 70, 52, 67, 97, 128, 77, 65, 73, 131, 168,
        123,
    ),
}

COMPANIONS = {
    "codex": {
        "label": "CODEX",
        "color": "#2D8CFF",
        "coverage_start": date(2026, 11, 18),
        "sessions": 17,
        "active_days": 8,
        "weekly_sessions": (
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 3, 12, 2,
        ),
    },
    "claude": {
        "label": "CLAUDE",
        "color": "#C04CFF",
        "coverage_start": date(2026, 6, 23),
        "sessions": 268,
        "active_days": 58,
        "weekly_sessions": (
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 23, 30, 0, 1, 0, 24, 35, 8, 5, 6, 10, 3, 3,
        3, 1, 0, 6, 0, 0, 47, 5, 30, 24, 4,
        ),
    },
}

WIDTH = 960
HEIGHT = 430
CELL = 12
GAP = 4
GRID_X = 70
GRID_Y = 100


def public_color(count: int) -> str:
    if count == 0:
        return "#121A35"
    if count <= 9:
        return "#2D8CFF"
    if count <= 39:
        return "#7657FF"
    if count <= 99:
        return "#C04CFF"
    return "#FFC857"


def calendar_days() -> list[tuple[date, int]]:
    return [
        (SNAPSHOT["start"] + timedelta(days=index), count)
        for index, count in enumerate(SNAPSHOT["daily_counts"])
    ]


def companion_rail(key: str, y: int) -> str:
    companion = COMPANIONS[key]
    counts = companion["weekly_sessions"]
    if len(counts) != 53:
        raise ValueError(f"{key} must contain 53 weekly counts")
    if sum(counts) != companion["sessions"]:
        raise ValueError(f"{key} weekly counts do not match session total")

    peak = max(counts)
    cells = []
    for index, count in enumerate(counts):
        week_start = SNAPSHOT["start"] + timedelta(days=index * 7)
        week_end = min(week_start + timedelta(days=6), SNAPSHOT["end"])
        covered = week_end >= companion["coverage_start"]
        x = GRID_X + index * (CELL + GAP)
        if not covered:
            fill, opacity, label = "#080C1B", "1", "no local record coverage"
        elif count == 0:
            fill, opacity, label = "#121A35", "1", "0 recorded sessions"
        else:
            fill = companion["color"]
            opacity = f"{0.3 + 0.7 * count / peak:.2f}"
            noun = "session" if count == 1 else "sessions"
            label = f"{count} recorded {noun}"
        cells.append(
            f'    <rect x="{x}" y="{y}" width="{CELL}" height="9" rx="3" '
            f'fill="{fill}" fill-opacity="{opacity}">'
            f'<title>{companion["label"]}, week of {week_start.isoformat()}: '
            f'{label}</title></rect>'
        )
    return "\n".join(cells)


def render() -> str:
    days = calendar_days()
    if len(days) != 365:
        raise ValueError(f"expected 365 dates, found {len(days)}")
    if days[-1][0] != SNAPSHOT["end"]:
        raise ValueError("calendar period does not end on the declared date")
    total = sum(count for _, count in days)
    active_days = sum(count > 0 for _, count in days)
    if total != SNAPSHOT["displayed_total"]:
        raise ValueError("daily sum does not match displayed public total")
    if active_days != SNAPSHOT["active_days"]:
        raise ValueError("active-day count does not match snapshot metadata")

    cells = []
    for index, (day, count) in enumerate(days):
        column, row = divmod(index, 7)
        x = GRID_X + column * (CELL + GAP)
        y = GRID_Y + row * (CELL + GAP)
        label = "contribution" if count == 1 else "contributions"
        active_class = ' class="active"' if count else ""
        cells.append(
            f'    <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" '
            f'rx="3" fill="{public_color(count)}"{active_class}>'
            f'<title>{day.isoformat()}: {count} {label}</title></rect>'
        )

    codex = COMPANIONS["codex"]
    claude = COMPANIONS["claude"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">
  <title id="title">AIOS Heartbeat: public contributions and workshop companions</title>
  <desc id="desc">A 365-day public GitHub contribution calendar for webidabi-bot with separate aggregate rails for recorded Codex and Claude sessions. The public calendar totals {SNAPSHOT["displayed_total"]} contributions across {SNAPSHOT["active_days"]} active days and may include anonymized private activity. Codex has {codex["sessions"]} recorded sessions across {codex["active_days"]} active days. Claude has {claude["sessions"]} recorded sessions across {claude["active_days"]} active days. Assistant sessions are not GitHub contributions.</desc>
  <defs>
    <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#07122F"/>
      <stop offset="0.56" stop-color="#0B0D27"/>
      <stop offset="1" stop-color="#170B2B"/>
    </linearGradient>
    <linearGradient id="signal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2D8CFF"/>
      <stop offset="0.58" stop-color="#C04CFF"/>
      <stop offset="1" stop-color="#FFC857"/>
    </linearGradient>
    <linearGradient id="border" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2D8CFF" stop-opacity="0.65"/>
      <stop offset="0.55" stop-color="#7657FF" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#FFC857" stop-opacity="0.72"/>
    </linearGradient>
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      text {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}
      .active {{ filter: url(#glow); }}
    </style>
  </defs>

  <rect width="960" height="430" rx="22" fill="#040817"/>
  <rect x="2" y="2" width="956" height="426" rx="20" fill="url(#panel)" stroke="url(#border)" stroke-width="2"/>
  <circle cx="878" cy="47" r="30" fill="#FFC857" opacity="0.06"/>
  <path d="M858 69V30Q858 22 866 22H893Q901 22 901 30V69" fill="none" stroke="#FFC857" stroke-width="2" opacity="0.75"/>
  <path d="M865 69V31H894V69" fill="#FFC857" opacity="0.08" stroke="#FFC857"/>
  <circle cx="888" cy="51" r="2" fill="#FFC857"/>

  <text x="38" y="43" fill="#F7F4FF" font-size="25" font-weight="700" letter-spacing="1.5">AIOS HEARTBEAT</text>
  <text x="39" y="67" fill="#AAB7DE" font-size="13" letter-spacing="2.4">SIGNALS FROM THE WORKSHOP</text>
  <path d="M337 50H382L391 39L402 61L413 47H446" fill="none" stroke="url(#signal)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>

  <text x="38" y="111" fill="#8290B8" font-size="10">SUN</text>
  <text x="38" y="143" fill="#8290B8" font-size="10">TUE</text>
  <text x="38" y="175" fill="#8290B8" font-size="10">THU</text>
  <text x="38" y="207" fill="#8290B8" font-size="10">SAT</text>
{chr(10).join(cells)}

  <line x1="38" y1="224" x2="922" y2="224" stroke="#FFFFFF" stroke-opacity="0.08"/>
  <text x="38" y="247" fill="#AAB7DE" font-size="12">365 DAYS  ·  {SNAPSHOT["displayed_total"]:,} PUBLICLY VISIBLE CONTRIBUTIONS  ·  {SNAPSHOT["active_days"]} ACTIVE DAYS</text>
  <text x="922" y="247" fill="#8290B8" font-size="11" text-anchor="end">SNAPSHOT 29 NOV 2026 22:56 UTC</text>
  <rect x="642" y="239" width="8" height="8" rx="2" fill="#121A35"/>
  <rect x="656" y="239" width="8" height="8" rx="2" fill="#2D8CFF"/>
  <rect x="670" y="239" width="8" height="8" rx="2" fill="#7657FF"/>
  <rect x="684" y="239" width="8" height="8" rx="2" fill="#C04CFF"/>
  <rect x="698" y="239" width="8" height="8" rx="2" fill="#FFC857"/>

  <line x1="38" y1="268" x2="922" y2="268" stroke="#FFFFFF" stroke-opacity="0.08"/>
  <text x="38" y="291" fill="#F7F4FF" font-size="12" font-weight="700" letter-spacing="1.8">WORKSHOP COMPANIONS</text>
  <text x="922" y="291" fill="#8290B8" font-size="10" text-anchor="end">WEEKLY BRIGHTNESS IS NORMALIZED PER COMPANION</text>

  <text x="38" y="315" fill="#2D8CFF" font-size="11" font-weight="700">CODEX</text>
  <text x="922" y="315" fill="#AAB7DE" font-size="10" text-anchor="end">{codex["sessions"]} RECORDED SESSIONS · {codex["active_days"]} ACTIVE DAYS · COVERAGE FROM 18 NOV</text>
{companion_rail("codex", 324)}

  <text x="38" y="357" fill="#C04CFF" font-size="11" font-weight="700">CLAUDE</text>
  <text x="922" y="357" fill="#AAB7DE" font-size="10" text-anchor="end">{claude["sessions"]} RECORDED SESSIONS · {claude["active_days"]} ACTIVE DAYS · COVERAGE FROM 23 JUN</text>
{companion_rail("claude", 366)}

  <path d="M38 397H420L432 388L444 406L456 394H922" fill="none" stroke="url(#signal)" stroke-width="1.5" opacity="0.7"/>
  <rect x="423" y="384" width="116" height="25" rx="12" fill="#0B0D27" stroke="#FFC857" stroke-opacity="0.75"/>
  <text x="481" y="400" fill="#FFC857" font-size="10" font-weight="700" text-anchor="middle" letter-spacing="1.4">WEBI DIRECTS</text>
  <text x="38" y="419" fill="#8290B8" font-size="9">PUBLIC PROFILE + LOCAL HISTORY METADATA · AGGREGATE COUNTS ONLY · ASSISTANT SESSIONS ARE NOT GITHUB CONTRIBUTIONS</text>
</svg>
'''


def main() -> None:
    output = Path(__file__).resolve().parents[1] / "assets" / "aios-heartbeat.svg"
    output.write_text(render(), encoding="utf-8")
    print(f"wrote {output}")


if __name__ == "__main__":
    main()

