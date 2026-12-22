"""Draws the two graphics of the profile README that change: the pipeline header and the contribution skyline.

Sources are public: the status.json of the portfolio, its Uptime Kuma badge and the GitHub GraphQL API.
Standard library only. If a source is unreachable, the script fails and the last graphics stay in place.
"""

import base64
import datetime
import json
import math
import os
import re
import sys
import urllib.request
from html import escape
from pathlib import Path

LOGIN = "PhilippKlinger"
STATUS_URL = "https://philipp-klinger.com/status.json"
UPTIME_URL = "https://status.philipp-klinger.com/api/badge/3/uptime/720"
ROOT = Path(__file__).resolve().parent.parent
ROLE = "Software Engineer · Full-Stack & DevSecOps"

ACCENT, BASE, GLOW, IDLE, WARN = "#3dcfb6", "#1c1c1c", "#0b4036", "#4a5a57", "#f5bd4f"
DARK = {"bg": "#1f2e2b", "line": "#3f5f58", "fg": "#ffffff", "muted": "#c6c6c6", "accent": ACCENT,
        "ramp": ["#26332f", "#1d5f53", "#249180", "#30b39d", "#5ff0d7"]}
LIGHT = {"bg": "#f7faf8", "line": "#cedbd5", "fg": "#202822", "muted": "#52615a", "accent": "#087766",
         "ramp": ["#e3ece8", "#a6dccf", "#5dbba8", "#1f9680", "#087766"]}
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
FONTS = {"kb": ("Karla Bold", "karla-700", "sans-serif"), "k": ("Karla Medium", "karla-500", "sans-serif"),
         "f": ("Fira Code", "fira-code-500", "monospace")}
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  totalCommitContributions totalPullRequestContributions
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount contributionLevel } } } } } }"""


# ---------------------------------------------------------------- data
def fetch(url, data=None, headers=None):
    request = urllib.request.Request(url, data=data, headers={"User-Agent": "profile-readme", **(headers or {})})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def stations(portfolio, uptime_badge):
    """The six pipeline stations as (name, value, ok), in the order of the portfolio."""
    checks = {w["file"]: w.get("conclusion") for w in portfolio["checks"]["signals"]["workflows"]}
    supply = portfolio["supplyChain"]["signals"]["repos"][0]
    signed = supply["attestation"].get("provenanceCount", 0) > 0 and supply["sbom"].get("reachable") is True
    passing = checks.get("ci.yml") == checks.get("codeql.yml") == "success"
    preview = checks.get("deploy.yml") == "success"
    sha = portfolio["live"]["signals"]["components"][0].get("deployedSha")
    stability = portfolio["stability"]["signals"]
    uptime = re.search(r"([\d.]+)%", uptime_badge)
    return [
        ("Code", f'{portfolio["code"]["signals"]["repos"][0]["mergedPullRequests"]} merged PRs', True),
        ("Tests & Security", "CI + CodeQL pass" if passing else "check failing", passing),
        ("Signed Build", "Attested + SBOM" if signed else "not verified", signed),
        ("Preview", "deployed" if preview else "not deployed", preview),
        ("Production", sha[:7] if sha else "unknown", bool(sha)),
        ("Monitoring", f"{float(uptime[1]):g} % up" if uptime else "no data",
         bool(uptime) and stability["monitorsUp"] == stability["monitorsTotal"]),
    ]


# ---------------------------------------------------------------- SVG helpers
def text(style, x, y, size, fill, content, extra=""):
    return f'<text class="{style}" x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(content))}</text>'


def write(path, width, height, title, body, css):
    faces = ""
    for style, (family, file, fallback) in FONTS.items():
        if f'class="{style}"' in body:
            data = base64.b64encode((Path(__file__).parent / "fonts" / f"{file}.woff2").read_bytes()).decode()
            faces += f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{data}) format('woff2')}}.{style}{{font-family:'{family}',{fallback}}}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title><style>{faces}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.go{{display:none}}}}</style>{body}</svg>\n",
        encoding="utf-8", newline="\n")


APPEAR = ("@keyframes in{from{opacity:0}}@keyframes up{from{opacity:0;transform:translateY(14px)}}"
          ".i{animation:in .4s both}.u{animation:up .5s cubic-bezier(.2,.8,.2,1) both}")


# ---------------------------------------------------------------- header
def header(path, items, mobile):
    width, height = (380, 560) if mobile else (1000, 400)
    glows = [(330, 60, 260), (60, 520, 240)] if mobile else [(800, 70, 380), (360, 430, 300), (980, 360, 260)]
    body = (f'<defs><radialGradient id="r"><stop offset="0" stop-color="#1f8f7b" stop-opacity=".75"/><stop offset=".5" stop-color="#0f5b4c" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></radialGradient><clipPath id="c"><rect width="{width}" height="{height}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="{width}" height="{height}" fill="{BASE}"/>')
    body += "".join(f'<circle class="d{i % 2 + 1}" cx="{x}" cy="{y}" r="{r}" fill="url(#r)"/>' for i, (x, y, r) in enumerate(glows))
    last = len(items) - 1
    if mobile:
        body += text("kb", 26, 74, 47, "#fff", "Philipp Klinger", 'letter-spacing="-1"')
        body += text("f", 28, 110, 18, ACCENT, "Software Engineer") + text("f", 28, 136, 18, ACCENT, "Full-Stack & DevSecOps")
        points = [(44, 196 + i * 62) for i in range(last + 1)]
    else:
        body += text("f", 58, 88, 25, "#c6c6c6", ROLE) + text("kb", 52, 184, 104, "#fff", "Philipp Klinger", 'letter-spacing="-3"')
        points = [(70 + i * 163, 290) for i in range(last + 1)]
    (x0, y0), (x1, y1) = points[0], points[-1]
    run = max(x1 - x0, y1 - y0)
    move = f"0,{run}px" if mobile else f"{run}px,0"
    css = APPEAR + (
        "@keyframes d1{to{transform:translate(-90px,40px) scale(1.15)}}@keyframes d2{to{transform:translate(110px,-30px) scale(.9)}}"
        ".d1{animation:d1 11s ease-in-out infinite alternate}.d2{animation:d2 14s ease-in-out infinite alternate}"
        f"@keyframes go{{0%{{transform:translate(0,0);opacity:0}}4%,60%{{opacity:1}}66%,100%{{transform:translate({move});opacity:0}}}}.go{{animation:go 7s 4s linear infinite both}}"
        f"@keyframes ln{{from{{stroke-dashoffset:{run}}}}}.ln{{stroke-dasharray:{run};animation:ln 3s .4s linear both}}"
        "@keyframes ring{0%{opacity:0;transform:scale(1)}2%{opacity:.9}14%,100%{opacity:0;transform:scale(2.3)}}"
        ".ring{transform-box:fill-box;transform-origin:center;opacity:0;animation:ring 7s linear infinite}")
    line = f'd="M{x0} {y0}L{x1} {y1}" stroke-width="2"'
    body += f'<path {line} stroke="{IDLE}"/><path class="ln" {line} stroke="{ACCENT}"/>'
    body += f'<g class="go"><circle cx="{x0}" cy="{y0}" r="22" fill="{ACCENT}" opacity=".18"/><circle cx="{x0}" cy="{y0}" r="6" fill="#eafffb"/></g>'
    for i, ((x, y), (name, value, ok)) in enumerate(zip(points, items)):
        delay, color = .4 + 3 * i / last, ACCENT if ok else WARN
        if not ok:
            mark = f'<path d="M{x} {y - 7}v8m0 5v.5" fill="none" stroke="{BASE}" stroke-width="3" stroke-linecap="round"/>'
        elif i == last:
            mark = f'<path d="M{x - 9} {y + 1}h4.5l3-7 4 12 2.6-5h4" fill="none" stroke="{BASE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            mark = f'<path d="M{x - 6} {y + .5}l4.3 4.5 8-9" fill="none" stroke="{BASE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        body += f'<circle cx="{x}" cy="{y}" r="15" fill="{BASE}" stroke="{IDLE}" stroke-width="2"/>'
        body += f'<circle class="ring" cx="{x}" cy="{y}" r="15" fill="none" stroke="{color}" stroke-width="2" style="animation-delay:{4.1 + 4.2 * i / last:.2f}s"/>'
        body += f'<g class="i" style="animation-delay:{delay:.2f}s"><circle cx="{x}" cy="{y}" r="16" fill="{color}"/>{mark}</g>'
        tx, ty = (x + 34, y - 3) if mobile else (x - 16, y + 48)
        body += f'<g class="u" style="animation-delay:{delay + .1:.2f}s">{text("kb", tx, ty, 19, "#fff", name)}{text("f", tx, ty + 23, 14.5, color, value)}</g>'
    values = ", ".join(f"{name}: {value}" for name, value, _ in items)
    write(path, width, height, f"Philipp Klinger, {ROLE}. {values}", body + "</g>", css)


# ---------------------------------------------------------------- skyline
def shade(color, amount):
    return "#" + "".join(f"{round(int(color[i:i + 2], 16) * (1 - amount)):02x}" for i in (1, 3, 5))


def skyline(path, collection, theme, mobile=False):
    """One tower per day in an isometric grid of weeks and weekdays."""
    calendar = collection["contributionCalendar"]
    weeks, total = calendar["weeks"], calendar["totalContributions"]
    commits, pulls = collection["totalCommitContributions"], collection["totalPullRequestContributions"]
    peak = max(1, *(d["contributionCount"] for w in weeks for d in w["contributionDays"]))
    width, height = (380, 330) if mobile else (1000, 430)
    ax, ay, bx, by = (5.7, 1.9, -4.4, 3.2) if mobile else (15.6, 4.5, -10, 6.6)
    ox, oy = (44, 128) if mobile else (100, 72)
    low, top, tile = (4, 56, .86) if mobile else (8, 100, .86)
    body = f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="12" fill="{theme["bg"]}" stroke="{theme["line"]}"/>'

    def area(points):
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + "Z"

    for i, week in enumerate(weeks):
        towers = ""
        for day in week["contributionDays"]:
            weekday = datetime.date.fromisoformat(day["date"]).isoweekday() % 7
            count, color = day["contributionCount"], theme["ramp"][LEVELS.index(day["contributionLevel"])]
            rise = low + top * math.sqrt(count / peak) if count else 2
            x, y = ox + i * ax + weekday * bx, oy + i * ay + weekday * by
            ground = [(x, y), (x + ax * tile, y + ay * tile), (x + (ax + bx) * tile, y + (ay + by) * tile), (x + bx * tile, y + by * tile)]
            roof = [(px, py - rise) for px, py in ground]
            towers += (f'<path d="{area([roof[3], roof[2], ground[2], ground[3]])}" fill="{shade(color, .28)}"/>'
                       f'<path d="{area([roof[2], roof[1], ground[1], ground[2]])}" fill="{shade(color, .45)}"/><path d="{area(roof)}" fill="{color}"/>')
        body += f'<g class="sk" style="animation-delay:{i * .035:.2f}s">{towers}</g>'
    if mobile:
        big, small, side, anchor = (22, 56, 44), (22, 82, 17), (22, 106, 282, 304, 25, 16), ""
    else:
        big, small, side, anchor = (960, 76, 54), (960, 106, 20), (40, 140, 360, 385, 30, 17), 'text-anchor="end"'
    body += f'<g class="u" style="animation-delay:1.4s">{text("kb", *big, theme["accent"], f"{total:,}", anchor)}{text("k", *small, theme["muted"], "contributions in the last 12 months", anchor)}</g>'
    x1, x2, y1, y2, s1, s2 = side
    body += (f'<g class="u" style="animation-delay:1.7s">{text("kb", x1, y1, s1, theme["fg"], commits)}{text("k", x1, y2, s2, theme["muted"], "commits")}'
             f'{text("kb", x2, y1, s1, theme["fg"], pulls)}{text("k", x2, y2, s2, theme["muted"], "pull requests")}</g>')
    css = APPEAR + "@keyframes sk{from{opacity:0;transform:translateY(-46px)}}.sk{animation:sk .7s cubic-bezier(.2,.9,.3,1.2) both}"
    write(path, width, height, f"{total} contributions in the last 12 months, {commits} commits and {pulls} pull requests", body, css)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets"
    items = stations(json.loads(fetch(STATUS_URL))["projects"]["portfolio"], fetch(UPTIME_URL))
    answer = json.loads(fetch("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
                              {"Authorization": f'Bearer {os.environ["GITHUB_TOKEN"]}'}))
    collection = answer["data"]["user"]["contributionsCollection"]
    header(out / "header.svg", items, mobile=False)
    header(out / "header-mobile.svg", items, mobile=True)
    skyline(out / "activity-dark.svg", collection, DARK)
    skyline(out / "activity-light.svg", collection, LIGHT)
    skyline(out / "activity-mobile.svg", collection, DARK, mobile=True)
    for name, value, ok in items:
        print(f"{'ok  ' if ok else 'WARN'} {name}: {value}")
    print(f'{collection["contributionCalendar"]["totalContributions"]} contributions')


if __name__ == "__main__":
    main()
