#!/usr/bin/env python3
"""Render GitHub profile cards from live API data. Requires only Python stdlib."""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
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
                weeks { contributionDays { date weekday contributionCount } }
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
        ("贡献次数", calendar["totalContributions"]),
        ("提交次数", collection["totalCommitContributions"]),
        ("活跃天数", active),
        ("最长连续贡献", f"{longest} 天"),
    ], calendar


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


def text(x, y, value, color, size=13, bold=False, anchor="start"):
    weight = ' font-weight="600"' if bold else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}"{weight}>'
            f'{escape(str(value))}</text>')


def rect(x, y, width, height, color, radius=0):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{radius}" fill="{color}"/>')


def shell(title, label, theme, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="450" height="215" viewBox="0 0 450 215" '
            f'role="img" aria-label="{escape(label, quote=True)}">'
            f'<title>{escape(label)}</title>'
            f'<rect x="0.5" y="0.5" width="449" height="214" rx="11" fill="{theme["bg"]}" stroke="{theme["border"]}"/>'
            '<g font-family="system-ui, -apple-system, Segoe UI, Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif">'
            f'{text(24, 32, title, theme["fg"], 17, True)}{body}</g></svg>')


def overview_card(metrics, theme):
    parts = [text(24, 51, "过去一年", theme["muted"], 12)]
    for index, (label, value) in enumerate(metrics):
        x = 24 + (index % 2) * 209
        y = 72 + (index // 2) * 66
        parts.append(rect(x, y, 193, 57, theme["track"], 7))
        parts.append(text(x + 11, y + 19, label, theme["muted"], 11))
        display = f"{value:,}" if isinstance(value, int) else value
        parts.append(text(x + 11, y + 44, display, theme["accent"], 23, True))
    description = "，".join(f"{label}：{value}" for label, value in metrics)
    return shell("贡献统计", description, theme, "".join(parts))


def language_card(values, theme):
    total = sum(value for _, value in values)
    parts = [text(24, 51, "公开源码 · 按字节统计", theme["muted"], 12)]
    if not total:
        parts.append(text(24, 103, "暂无公开源码", theme["muted"]))
        return shell("编程语言分布", "暂无公开源码", theme, "".join(parts))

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
        label = "其他" if language == "Other" else language
        parts.append(text(x + 16, y, f"{label}  {percentage:.1f}%", theme["fg"], 13, True))
    description = "，".join(f"{'其他' if language == 'Other' else language} {value / total * 100:.1f}%" for language, value in values)
    return shell("编程语言分布", description, theme, "".join(parts))


def label_snake(svg, calendar, theme):
    """Annotate Platane/snk's original SVG without changing its CSS animation."""
    root = ET.fromstring(svg)
    old_x, old_y, old_width, old_height = map(float, root.attrib["viewBox"].split())
    cells = {
        (float(node.attrib["x"]), float(node.attrib["y"]))
        for node in root.iter()
        if node.tag.endswith("}rect") and node.attrib.get("class", "").split()[:1] == ["c"]
    }
    columns = sorted({x for x, _ in cells})
    rows = sorted({y for _, y in cells})
    weeks = calendar["weeks"]
    if len(columns) != len(weeks) or len(rows) != 7:
        raise ValueError("The contribution calendar does not match the generated snake")

    expected = {(columns[index], rows[day["weekday"]])
                for index, week in enumerate(weeks) for day in week["contributionDays"]}
    if cells != expected:
        raise ValueError("Contribution dates changed while the snake was being generated")

    # The snake can leave the calendar itself. Keep static labels outside its original viewport.
    left = min(old_x - 44, columns[0] - 48)
    top = old_y - 48
    right = old_x + old_width
    original_bottom = old_y + old_height
    bottom = original_bottom + 30
    width, height = right - left, bottom - top
    total = calendar["totalContributions"]
    title = f"过去一年共 {total:,} 次贡献"
    labels = [text(left + 10, top + 21, title, theme["fg"], 16, True)]

    # The contribution API enumerates weeks in the same order as snk.
    month_labels = []
    last_month = None
    for index, week in enumerate(weeks):
        for day in week["contributionDays"]:
            month_key = day["date"][:7]
            if month_key != last_month:
                month_labels.append((columns[index], f"{int(month_key[-2:])}月"))
                last_month = month_key
    if len(month_labels) > 1 and month_labels[1][0] - month_labels[0][0] < 30:
        month_labels.pop(0)
    previous = -9999
    for x, month in month_labels:
        if x - previous >= 30 and x + 27 <= right:
            labels.append(text(x, old_y - 9, month, theme["muted"], 12))
            previous = x
    for weekday, label in [(1, "周一"), (3, "周三"), (5, "周五")]:
        labels.append(text(old_x - 6, rows[weekday] + 10, label, theme["muted"], 12, anchor="end"))

    legend_x = right - 185
    legend_y = original_bottom + 17
    labels.append(text(legend_x, legend_y, "更少", theme["muted"], 12))
    for index in range(5):
        color = re.search(rf"--c{index}:([^;}}]+)", svg).group(1)
        labels.append(rect(legend_x + 32 + index * 16, legend_y - 10, 12, 12, color, 2))
    labels.append(text(legend_x + 114, legend_y, "更多", theme["muted"], 12))

    # Modify the viewport only, so original cell positions and keyframes remain intact.
    opening_end = svg.index(">") + 1
    opening = svg[:opening_end]
    opening = re.sub(r'viewBox="[^"]+"', f'viewBox="{left:g} {top:g} {width:g} {height:g}"', opening, count=1)
    opening = re.sub(r'width="[^"]+"', f'width="{width:g}"', opening, count=1)
    opening = re.sub(r'height="[^"]+"', f'height="{height:g}"', opening, count=1)
    overlay = ('<g font-family="system-ui, -apple-system, Segoe UI, Microsoft YaHei, PingFang SC, '
               'Noto Sans CJK SC, sans-serif">' + "".join(labels) + '</g>')
    original_body = svg[opening_end:svg.rindex("</svg>")]
    return opening + f"<title>{escape(title)} · 动态贪吃蛇</title>" + original_body + overlay + "</svg>"


def annotate_snake_files():
    calendar = json.loads((OUT / "calendar.json").read_text(encoding="utf-8"))
    for name, theme in [("contribution-snake.svg", THEMES["light"]),
                        ("contribution-snake-dark.svg", THEMES["dark"])]:
        path = OUT / name
        path.write_text(label_snake(path.read_text(encoding="utf-8"), calendar, theme), encoding="utf-8")


def main():
    if "--label-snake" in sys.argv:
        annotate_snake_files()
        return
    user = os.environ["PROFILE_USER"]
    token = os.environ["GITHUB_TOKEN"]
    metrics, calendar = contribution_data(user, token)
    distribution = languages(user, token)
    OUT.mkdir(exist_ok=True)
    (OUT / "calendar.json").write_text(json.dumps(calendar), encoding="utf-8")
    for name, theme in THEMES.items():
        (OUT / f"overview-{name}.svg").write_text(overview_card(metrics, theme), encoding="utf-8")
        (OUT / f"languages-{name}.svg").write_text(language_card(distribution, theme), encoding="utf-8")
    print("Generated four cards from GitHub APIs.")


if __name__ == "__main__":
    main()
