#!/usr/bin/env python3
"""Render GitHub profile cards from live API data. Requires only Python stdlib."""
import json
import os
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

API = "https://api.github.com"
OUT = Path("dist")
COLORS = {
    "C": "#555555", "C++": "#f34b7d", "Python": "#3572A5", "Shell": "#89e051",
    "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "HTML": "#e34c26",
    "CSS": "#563d7c", "Rust": "#dea584", "Go": "#00add8", "Makefile": "#427819",
    "CMake": "#DA3434", "QMake": "#41cd52", "Other": "#8b949e",
}
THEMES = {
    "light": {"bg": "#ffffff", "border": "#d8dee4", "fg": "#24292f", "muted": "#57606a",
              "accent": "#7047cb", "track": "#eaeef2"},
    "dark": {"bg": "#0d1117", "border": "#30363d", "fg": "#e6edf3", "muted": "#8b949e",
             "accent": "#bc9cff", "track": "#21262d"},
}


def request(path, token, payload=None):
    body = json.dumps(payload).encode() if payload is not None else None
    req = Request(API + path, data=body, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "profile-activity-workflow",
    })
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def contribution_data(user, token):
    result = request("/graphql", token, {"query": """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              contributionCalendar {
                totalContributions
                weeks { contributionDays { date contributionCount } }
              }
            }
          }
        }
        """, "variables": {"login": user}})
    if result.get("errors"):
        raise RuntimeError(f"GitHub GraphQL failed: {result['errors']}")
    collection = result["data"]["user"]["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    days = sorted((day["date"], day["contributionCount"])
                  for week in calendar["weeks"] for day in week["contributionDays"])
    active = longest = streak = 0
    for _, count in days:
        if count > 0:
            active += 1
            streak += 1
            longest = max(longest, streak)
        else:
            streak = 0
    return [
        ("Contributions", calendar["totalContributions"]),
        ("Commits", collection["totalCommitContributions"]),
        ("Active days", active),
        ("Longest streak", f"{longest}d"),
    ]


def languages(user, token):
    counts = Counter()
    page = 1
    while True:
        query = urlencode({"type": "owner", "per_page": 100, "page": page})
        repos = request(f"/users/{quote(user)}/repos?{query}", token)
        for repo in repos:
            if repo["fork"] or repo["private"] or repo["name"].lower() == user.lower():
                continue
            owner, name = repo["full_name"].split("/", 1)
            counts.update(request(f"/repos/{quote(owner)}/{quote(name)}/languages", token))
        if len(repos) < 100:
            break
        page += 1
    common = counts.most_common(5)
    remainder = sum(counts.values()) - sum(value for _, value in common)
    if remainder:
        common.append(("Other", remainder))
    return common


def text(x, y, value, color, size=13, bold=False):
    weight = ' font-weight="600"' if bold else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}"{weight}>'
            f'{escape(str(value))}</text>')


def rect(x, y, width, height, color, radius=0):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{radius}" fill="{color}"/>')


def shell(title, label, theme, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="450" height="215" viewBox="0 0 450 215" '
            f'role="img" aria-label="{escape(label, quote=True)}">'
            f'<title>{escape(label)}</title>'
            f'<rect x="0.5" y="0.5" width="449" height="214" rx="11" fill="{theme["bg"]}" stroke="{theme["border"]}"/>'
            '<g font-family="system-ui, -apple-system, Segoe UI, Arial, sans-serif">'
            f'{text(24, 32, title, theme["fg"], 17, True)}{body}</g></svg>')


def overview_card(metrics, theme):
    parts = [text(24, 51, "Past 12 months", theme["muted"], 12)]
    for index, (label, value) in enumerate(metrics):
        x = 24 + (index % 2) * 209
        y = 72 + (index // 2) * 66
        parts.append(rect(x, y, 193, 57, theme["track"], 7))
        parts.append(text(x + 11, y + 19, label, theme["muted"], 11))
        display = f"{value:,}" if isinstance(value, int) else value
        parts.append(text(x + 11, y + 44, display, theme["accent"], 23, True))
    description = ", ".join(f"{label}: {value}" for label, value in metrics)
    return shell("Contribution overview", description, theme, "".join(parts))


def language_card(values, theme):
    total = sum(value for _, value in values)
    parts = [text(24, 51, "Public source code · by bytes", theme["muted"], 12)]
    if not total:
        parts.append(text(24, 103, "No public source code yet", theme["muted"]))
        return shell("Language distribution", "No public source code yet", theme, "".join(parts))

    parts.append('<defs><clipPath id="bar"><rect x="24" y="67" width="402" height="12" rx="6"/></clipPath></defs>')
    parts.append('<g clip-path="url(#bar)">')
    x = 24.0
    for language, value in values:
        width = value / total * 402
        parts.append(rect(round(x, 3), 67, round(width, 3), 12, COLORS.get(language, "#7d8590")))
        x += width
    parts.append("</g>")
    for i, (language, value) in enumerate(values):
        x = 24 + (i % 2) * 202
        y = 111 + (i // 2) * 31
        percentage = value / total * 100
        parts.append(f'<circle cx="{x + 5}" cy="{y - 4}" r="5" fill="{COLORS.get(language, "#7d8590")}"/>')
        parts.append(text(x + 16, y, f"{language}  {percentage:.1f}%", theme["fg"], 13, True))
    description = ", ".join(f"{language} {value / total * 100:.1f}%" for language, value in values)
    return shell("Language distribution", description, theme, "".join(parts))


def main():
    user = os.environ["PROFILE_USER"]
    token = os.environ["GITHUB_TOKEN"]
    metrics = contribution_data(user, token)
    distribution = languages(user, token)
    OUT.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (OUT / f"overview-{name}.svg").write_text(overview_card(metrics, theme), encoding="utf-8")
        (OUT / f"languages-{name}.svg").write_text(language_card(distribution, theme), encoding="utf-8")
    print("Generated four cards from GitHub APIs.")


if __name__ == "__main__":
    main()
