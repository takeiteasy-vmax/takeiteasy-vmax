#!/usr/bin/env python3
"""Render the Linux workbench and live public language distribution."""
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


def request(path, token):
    req = Request(API + path, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-workbench-workflow",
    })
    with urlopen(req, timeout=30) as response:
        return json.load(response)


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


def terminal_card(theme):
    """Illustrate a Linux boot sequence with no live device or account metrics."""
    stages = [
        ("U-Boot", "加载内核镜像与 DTB"),
        ("Kernel", "初始化内核及设备子系统"),
        ("Drivers", "设备树匹配、驱动 probe"),
        ("Rootfs", "挂载根文件系统"),
        ("User space", "启动用户态应用与服务"),
    ]
    parts = [text(426, 31, "流程示意", theme["muted"], 11, anchor="end"),
             rect(16, 45, 418, 155, theme["track"], 8)]
    rules = [".boot-line{opacity:1;animation-duration:12s;animation-iteration-count:infinite;animation-timing-function:steps(1,end)}",
             "@keyframes cursor{0%,49%{opacity:1}50%,100%{opacity:0}}",
             ".cursor{animation:cursor 1s step-end infinite}"]
    for index, (stage, explanation) in enumerate(stages):
        start = index * 11
        rules.append(f"@keyframes boot{index}{{0%{{opacity:0}}{start + 1}%{{opacity:1}}94%{{opacity:1}}100%{{opacity:0}}}}")
        rules.append(f".boot{index}{{animation-name:boot{index}}}")
        y = 67 + index * 23
        parts.append(f'<g class="boot-line boot{index}">')
        parts.append(text(27, y, f"[{index + 1:02d}]", theme["accent"], 11, True))
        parts.append(text(66, y, stage, theme["fg"], 12, True))
        parts.append(text(155, y, explanation, theme["muted"], 12))
        parts.append('</g>')
    rules.append("@media (prefers-reduced-motion:reduce){.boot-line,.cursor{animation:none;opacity:1}}")
    parts.append(text(27, 189, "$", theme["accent"], 13, True))
    parts.append(text(42, 189, "dmesg | tail", theme["fg"], 12))
    parts.append(f'<g class="cursor">{rect(124, 178, 7, 12, theme["accent"], 1)}</g>')
    parts.insert(0, "<style>" + "".join(rules) + "</style>")
    return shell("Linux 启动终端", "Linux 启动链路动画：从 U-Boot、Kernel、Drivers、Rootfs 到用户态应用的流程示意", theme, "".join(parts))


def main():
    user = os.environ["PROFILE_USER"]
    token = os.environ["GITHUB_TOKEN"]
    distribution = languages(user, token)
    OUT.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (OUT / f"linux-terminal-{name}.svg").write_text(terminal_card(theme), encoding="utf-8")
        (OUT / f"languages-{name}.svg").write_text(language_card(distribution, theme), encoding="utf-8")
    print("Generated boot animation and live GitHub language cards.")


if __name__ == "__main__":
    main()
