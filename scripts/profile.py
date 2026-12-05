#!/usr/bin/env python3
"""Regenerate the profile stat cards, year progress bar and cache-busting versions.

Run locally:       python3 scripts/profile.py
In GitHub Actions: GITHUB_TOKEN is provided automatically.

Writes:
  assets/stats/data.json
  assets/stats/{year,overview,languages}-{light,dark}.svg
and bumps ?v=<digits> in README.md / README.en.md so GitHub's image proxy refetches.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import time
import urllib.error
import urllib.request

LOGIN = "zxinyu-robot"
ROOT = pathlib.Path(__file__).resolve().parent.parent
STATS = ROOT / "assets" / "stats"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()

LANG_COLORS = {
    "Python": "#3572A5", "C++": "#f34b7d", "C": "#555555", "CMake": "#DA3434",
    "Shell": "#89e051", "Dockerfile": "#384d54", "Jupyter Notebook": "#DA5B0B",
    "HTML": "#e34c26", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
    "Rust": "#dea584", "Go": "#00ADD8", "Cuda": "#3A4E3A", "MATLAB": "#e16737",
}
FALLBACK = "#8b949e"
THEMES = {
    "light": {"text": "#1f2328", "muted": "#57606a", "line": "#d8dee4", "track": "#eaeef2",
              "accent": "#0d7f76", "accent2": "#2563eb"},
    "dark": {"text": "#e6edf3", "muted": "#9198a1", "line": "#30363d", "track": "#21262d",
             "accent": "#5eead4", "accent2": "#93c5fd"},
}
FONT = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"


def request(url: str, retries: int = 3) -> dict:
    last: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "profile-stats")
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            last = exc
            if exc.code not in (403, 429, 500, 502, 503):
                raise
            time.sleep(2 + attempt * 3)
        except (urllib.error.URLError, TimeoutError) as exc:
            last = exc
            time.sleep(2 + attempt * 3)
    raise last if last else RuntimeError(f"request failed: {url}")


def graphql(query: str, variables: dict) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=payload)
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "profile-stats")
    req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.loads(resp.read().decode())
    if "errors" in body:
        raise RuntimeError(body["errors"])
    return body["data"]


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def collect() -> dict:
    user = request(f"{API}/users/{LOGIN}")
    repos = [
        r for r in request(f"{API}/users/{LOGIN}/repos?per_page=100&sort=pushed")
        if not r["fork"] and not r["archived"]
    ]

    bytes_by_lang: dict[str, int] = {}
    attempted = ok = 0
    for repo in repos[:40]:
        attempted += 1
        try:
            langs = request(repo["languages_url"])
        except Exception as exc:  # noqa: BLE001 - one flaky repo must not skew the card
            print(f"skipped languages for {repo['name']}: {exc}")
            continue
        ok += 1
        for name, size in langs.items():
            bytes_by_lang[name] = bytes_by_lang.get(name, 0) + size

    # A partial run would publish misleading percentages; fail loudly instead.
    if attempted and ok < attempted * 0.6:
        raise SystemExit(f"language lookup incomplete ({ok}/{attempted}); not publishing stats")

    total = sum(bytes_by_lang.values()) or 1
    languages = [
        {"name": name, "color": LANG_COLORS.get(name, FALLBACK),
         "share": round(size * 100 / total, 1)}
        for name, size in sorted(bytes_by_lang.items(), key=lambda kv: -kv[1])[:5]
    ]

    contributions = 0
    if TOKEN:
        try:
            data = graphql(
                "query($login: String!) { user(login: $login) { contributionsCollection "
                "{ contributionCalendar { totalContributions } } } }",
                {"login": LOGIN},
            )
            contributions = data["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        except Exception as exc:  # noqa: BLE001 - stats are best effort
            print(f"contributions unavailable: {exc}")

    return {
        "fetchedAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "followers": user["followers"],
        "publicRepos": user["public_repos"],
        "totalStars": sum(r["stargazers_count"] for r in repos),
        "totalContributions": contributions,
        "languages": languages,
    }


def year_svg(theme: dict, now: dt.datetime) -> str:
    start = dt.datetime(now.year, 1, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime(now.year + 1, 1, 1, tzinfo=dt.timezone.utc)
    done = max(0.0, min(1.0, (now - start).total_seconds() / (end - start).total_seconds()))
    pct = f"{done * 100:.1f}%"
    bar_x, bar_w, bar_y, bar_h = 24, 832, 74, 10
    fill = max(bar_h, bar_w * done)
    ticks = "".join(
        f'<line x1="{bar_x + bar_w * m / 12:.1f}" y1="{bar_y - 6}" x2="{bar_x + bar_w * m / 12:.1f}" '
        f'y2="{bar_y + bar_h + 4}" stroke="{theme["line"]}" stroke-width="1"/>' for m in range(13)
    )
    labels = "".join(
        f'<text x="{bar_x + bar_w * m / 12:.1f}" y="{bar_y + bar_h + 22}" font-family="{FONT}" '
        f'font-size="10" fill="{theme["muted"]}" text-anchor="middle">{m}</text>' for m in range(1, 13)
    )
    return f"""<svg width="880" height="116" viewBox="0 0 880 116" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{now.year} progress {pct}">
  <defs>
    <linearGradient id="y" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{theme["accent"]}"/>
      <stop offset="1" stop-color="{theme["accent2"]}"/>
    </linearGradient>
  </defs>
  <text x="{bar_x}" y="34" font-family="{FONT}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{theme["accent"]}">{now.year} PROGRESS</text>
  <text x="{bar_x + bar_w}" y="34" font-family="{FONT}" font-size="12" font-weight="600" fill="{theme["muted"]}" text-anchor="end">{pct}</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{theme["track"]}"/>
  <rect x="{bar_x}" y="{bar_y}" width="{fill:.1f}" height="{bar_h}" rx="5" fill="url(#y)"/>
  {ticks}
  {labels}
</svg>
"""


def overview_svg(theme: dict, data: dict) -> str:
    cells = [("Followers", data["followers"]), ("Public repos", data["publicRepos"]),
             ("Stars", data["totalStars"]), ("Contributions", data["totalContributions"])]
    body = "".join(
        f'<text x="{24 + i * 196}" y="46" font-family="{FONT}" font-size="11" font-weight="600" '
        f'letter-spacing="1.2" fill="{theme["muted"]}">{k.upper()}</text>'
        f'<text x="{24 + i * 196}" y="84" font-family="{FONT}" font-size="30" font-weight="800" '
        f'fill="{theme["text"]}">{v}</text>'
        for i, (k, v) in enumerate(cells)
    )
    return f"""<svg width="808" height="112" viewBox="0 0 808 112" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub overview">
  <rect x="0.5" y="0.5" width="807" height="111" rx="14" fill="none" stroke="{theme["line"]}"/>
  {body}
</svg>
"""


def languages_svg(theme: dict, data: dict) -> str:
    rows, y = [], 46
    for lang in data["languages"]:
        rows.append(
            f'<circle cx="30" cy="{y - 4}" r="5" fill="{lang["color"]}"/>'
            f'<text x="46" y="{y}" font-family="{FONT}" font-size="12" font-weight="600" '
            f'fill="{theme["text"]}">{esc(lang["name"])}</text>'
            f'<text x="782" y="{y}" font-family="{FONT}" font-size="12" fill="{theme["muted"]}" '
            f'text-anchor="end">{lang["share"]:.1f}%</text>'
            f'<rect x="46" y="{y + 8}" width="736" height="5" rx="2.5" fill="{theme["track"]}"/>'
            f'<rect x="46" y="{y + 8}" width="{max(3, 736 * lang["share"] / 100):.1f}" height="5" '
            f'rx="2.5" fill="{lang["color"]}"/>'
        )
        y += 34
    height = 44 + 34 * max(1, len(data["languages"]))
    return f"""<svg width="808" height="{height}" viewBox="0 0 808 {height}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Repository languages">
  <rect x="0.5" y="0.5" width="807" height="{height - 1}" rx="14" fill="none" stroke="{theme["line"]}"/>
  <text x="24" y="26" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{theme["muted"]}">REPOSITORY LANGUAGES</text>
  {''.join(rows)}
</svg>
"""


def bump_versions(stamp: str) -> None:
    for name in ("README.md", "README.en.md"):
        path = ROOT / name
        if path.exists():
            text = path.read_text(encoding="utf-8")
            new = re.sub(r"\?v=\d+", f"?v={stamp}", text)
            if new != text:
                path.write_text(new, encoding="utf-8")


def main() -> None:
    """Write only what actually changed, so a scheduled run stays quiet."""
    STATS.mkdir(parents=True, exist_ok=True)
    data = collect()
    now = dt.datetime.now(dt.timezone.utc)

    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    previous = STATS / "data.json"
    # fetchedAt always differs; compare only the numbers that matter
    def comparable(d: dict) -> dict:
        return {k: v for k, v in d.items() if k != "fetchedAt"}

    stats_changed = not previous.exists() or comparable(json.loads(previous.read_text(encoding="utf-8"))) != comparable(data)

    rendered: dict[str, str] = {}
    for name, theme in THEMES.items():
        rendered[f"year-{name}"] = year_svg(theme, now)
        rendered[f"overview-{name}"] = overview_svg(theme, data)
        rendered[f"languages-{name}"] = languages_svg(theme, data)

    drawn = False
    for stem, content in rendered.items():
        path = STATS / f"{stem}.svg"
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            drawn = True

    if stats_changed:
        previous.write_text(payload, encoding="utf-8")
    if stats_changed or drawn:
        bump_versions(now.strftime("%Y%m%d%H%M"))
        print(f"updated stats: followers={data['followers']} repos={data['publicRepos']} "
              f"stars={data['totalStars']} contributions={data['totalContributions']}")
    else:
        print("stats unchanged; cache key left alone")


if __name__ == "__main__":
    main()
