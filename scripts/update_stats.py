import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "taha-najaf"
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "workbench.svg"

BG = "#13111c"
PANE = "#1a1726"
CHROME = "#211d30"
STAGE = "#151220"
BORDER = "#312b47"
BORDER_SOFT = "#262138"
TEXT = "#f2eefc"
TEXT_SOFT = "#cfc8e8"
MUTED = "#8e85ad"
DIM = "#6a6287"

PEACH = "#fab387"
GOLD = "#f9e2af"
LAVENDER = "#cba6f7"
TURQUOISE = "#74c7ec"
MINT = "#a6e3a1"
ROSE = "#f38ba8"
BLUE = "#89b4fa"

FONT_MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
REDUCED_MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

LANG_COLORS = {
    "Python": LAVENDER,
    "C#": "#9f87f5",
    "C++": ROSE,
    "PHP": PEACH,
    "MATLAB": GOLD,
    "Go": TURQUOISE,
    "TypeScript": BLUE,
    "JavaScript": GOLD,
    "Shell": MINT,
    "PowerShell": BLUE,
}


def gh_get(url: str):
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", f"{USERNAME}-profile-updater")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def format_uptime(created_at: str) -> str:
    created = datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    months = (now.year - created.year) * 12 + (now.month - created.month)
    if now.day < created.day:
        months -= 1
    years, rem = divmod(max(0, months), 12)
    return f"{years}y {rem}m"


def render(public_repos: int, followers: int, uptime: str, langs: list[tuple[str, float, str]]) -> str:
    lang_bars = []
    for i, (name, pct, col) in enumerate(langs[:5]):
        y = 204 + i * 20
        bw = max(4.0, (pct / 100.0) * 196.0)
        lang_bars.append(
            f'<text x="466" y="{y + 8}" class="mono" font-size="9.8" fill="{TEXT_SOFT}">{esc(name)}</text>'
            f'<rect x="530" y="{y}" width="196" height="8" rx="4" fill="{CHROME}"/>'
            f'<rect x="530" y="{y}" width="{bw:.1f}" height="8" rx="4" fill="{col}"/>'
            f'<text x="736" y="{y + 8}" class="mono" font-size="9.5" fill="{MUTED}">{pct:.1f}%</text>'
        )

    go_chips = [
        ("Go (Golang)", TURQUOISE), ("REST / gRPC", TURQUOISE), ("Concurrency", MINT),
        ("PostgreSQL", LAVENDER), ("SQLite", PEACH), ("Docker", BLUE), ("Linux", GOLD), ("C++ / C#", ROSE),
    ]
    chip_svg = []
    cx, cy = 34, 214
    for nm, col in go_chips:
        w = max(58, len(nm) * 6.4 + 20)
        if cx + w > 416:
            cx = 34
            cy += 28
        chip_svg.append(
            f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="22" rx="6" fill="{STAGE}" stroke="{BORDER}"/>'
            f'<circle cx="{cx + 10:.1f}" cy="{cy + 11}" r="2.6" fill="{col}"/>'
            f'<text x="{cx + 18:.1f}" y="{cy + 14.5}" class="mono" font-size="9.5" fill="{TEXT_SOFT}">{esc(nm)}</text>'
        )
        cx += w + 7

    ds_chips = [
        ("Python", LAVENDER), ("PyTorch", PEACH), ("Scikit-learn", MINT),
        ("Pandas / NumPy", TURQUOISE), ("RL", GOLD), ("LLM Agents", ROSE),
    ]
    ds_svg = []
    dx, dy = 466, 134
    for nm, col in ds_chips:
        w = max(52, len(nm) * 6.4 + 18)
        if dx + w > 848:
            dx = 466
            dy += 27
        ds_svg.append(
            f'<rect x="{dx:.1f}" y="{dy}" width="{w:.1f}" height="21" rx="6" fill="{STAGE}" stroke="{BORDER}"/>'
            f'<circle cx="{dx + 9:.1f}" cy="{dy + 10.5}" r="2.5" fill="{col}"/>'
            f'<text x="{dx + 16:.1f}" y="{dy + 14}" class="mono" font-size="9.2" fill="{TEXT_SOFT}">{esc(nm)}</text>'
        )
        dx += w + 7

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="330" viewBox="0 0 880 330" role="img" aria-label="Go Backend and M.Sc. Data Science Workbench for {USERNAME}">
<defs>
  <clipPath id="wclip"><rect x="0.5" y="0.5" width="879" height="329" rx="14"/></clipPath>
</defs>
<style>
  text {{ font-family: {FONT_SANS}; }}
  .mono {{ font-family: {FONT_MONO}; white-space: pre; }}
  @keyframes reqGo {{ 0%{{transform:translateX(0);opacity:0}} 15%{{opacity:1}} 85%{{opacity:1}} 100%{{transform:translateX(190px);opacity:0}} }}
  @keyframes barBeat {{ 0%,100%{{opacity:0.65}} 50%{{opacity:1}} }}
  .rq0 {{ animation: reqGo 2.6s linear infinite; }}
  .rq1 {{ animation: reqGo 2.9s linear 0.9s infinite; }}
  .rq2 {{ animation: reqGo 2.4s linear 1.5s infinite; }}
  .sp {{ animation: barBeat 2.2s ease-in-out infinite; }}
  {REDUCED_MOTION}
</style>
<g clip-path="url(#wclip)">
  <rect width="880" height="330" fill="{BG}"/>

  <rect x="16" y="16" width="414" height="298" rx="11" fill="{PANE}" stroke="{BORDER}"/>
  <rect x="16" y="16" width="414" height="32" rx="11" fill="{CHROME}"/>
  <rect x="16" y="34" width="414" height="14" fill="{CHROME}"/>
  <line x1="16" y1="48" x2="430" y2="48" stroke="{BORDER}"/>
  <circle cx="32" cy="32" r="3.8" fill="{TURQUOISE}"/>
  <text x="43" y="36" class="mono" font-size="10.8" fill="{TEXT}">backend_runtime.go</text>
  <text x="414" y="36" class="mono" font-size="9.5" fill="{TURQUOISE}" text-anchor="end">golang</text>

  <rect x="34" y="64" width="378" height="92" rx="8" fill="{STAGE}" stroke="{BORDER_SOFT}"/>
  <text x="46" y="81" class="mono" font-size="8.8" fill="{MUTED}">HTTP / gRPC  --&gt;  mux  --&gt;  workers  --&gt;  DB / Cache</text>
  <rect x="46" y="96" width="54" height="44" rx="6" fill="{CHROME}" stroke="{TURQUOISE}" stroke-opacity="0.65"/>
  <text x="73" y="116" class="mono" font-size="8.5" fill="{TEXT}" text-anchor="middle">HTTP</text>
  <text x="73" y="128" class="mono" font-size="7.5" fill="{TURQUOISE}" text-anchor="middle">gRPC</text>
  <line x1="102" y1="104" x2="312" y2="104" stroke="{BORDER}" stroke-width="1.2"/>
  <line x1="102" y1="118" x2="312" y2="118" stroke="{BORDER}" stroke-width="1.2"/>
  <line x1="102" y1="132" x2="312" y2="132" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="104" y="100.5" width="16" height="7" rx="3.5" fill="{TURQUOISE}" class="rq0"/>
  <rect x="104" y="114.5" width="16" height="7" rx="3.5" fill="{MINT}" class="rq1"/>
  <rect x="104" y="128.5" width="16" height="7" rx="3.5" fill="{PEACH}" class="rq2"/>
  <rect x="172" y="96" width="66" height="15" rx="4" fill="{PANE}" stroke="{TURQUOISE}" stroke-opacity="0.5"/>
  <text x="205" y="106.5" class="mono" font-size="7.2" fill="{TURQUOISE}" text-anchor="middle">worker #1</text>
  <rect x="172" y="111" width="66" height="15" rx="4" fill="{PANE}" stroke="{MINT}" stroke-opacity="0.5"/>
  <text x="205" y="121.5" class="mono" font-size="7.2" fill="{MINT}" text-anchor="middle">worker #2</text>
  <rect x="172" y="126" width="66" height="15" rx="4" fill="{PANE}" stroke="{PEACH}" stroke-opacity="0.5"/>
  <text x="205" y="136.5" class="mono" font-size="7.2" fill="{PEACH}" text-anchor="middle">worker #3</text>
  <rect x="314" y="96" width="84" height="44" rx="6" fill="{CHROME}" stroke="{MINT}" stroke-opacity="0.6"/>
  <text x="356" y="116" class="mono" font-size="8.2" fill="{MINT}" text-anchor="middle">PostgreSQL</text>
  <text x="356" y="128" class="mono" font-size="7.2" fill="{DIM}" text-anchor="middle">cache · sql</text>

  <text x="34" y="179" class="mono" font-size="9" fill="{MUTED}">p50 <tspan fill="{MINT}">1.4ms</tspan>   ·   p99 <tspan fill="{GOLD}">5.8ms</tspan>   ·   concurrent pipelines</text>
  <g class="sp">
    <rect x="318" y="170" width="5" height="11" rx="2" fill="{MINT}"/>
    <rect x="327" y="166" width="5" height="15" rx="2" fill="{TURQUOISE}"/>
    <rect x="336" y="172" width="5" height="9" rx="2" fill="{MINT}"/>
    <rect x="345" y="163" width="5" height="18" rx="2" fill="{GOLD}"/>
    <rect x="354" y="168" width="5" height="13" rx="2" fill="{TURQUOISE}"/>
    <rect x="363" y="171" width="5" height="10" rx="2" fill="{MINT}"/>
    <rect x="372" y="165" width="5" height="16" rx="2" fill="{PEACH}"/>
    <rect x="381" y="169" width="5" height="12" rx="2" fill="{TURQUOISE}"/>
    <rect x="390" y="173" width="5" height="8" rx="2" fill="{MINT}"/>
    <rect x="399" y="167" width="5" height="14" rx="2" fill="{LAVENDER}"/>
  </g>
  <text x="34" y="203" class="mono" font-size="9.2" fill="{DIM}">BACKEND &amp; SYSTEMS STACK</text>
  {"".join(chip_svg)}

  <rect x="448" y="16" width="416" height="298" rx="11" fill="{PANE}" stroke="{BORDER}"/>
  <rect x="448" y="16" width="416" height="32" rx="11" fill="{CHROME}"/>
  <rect x="448" y="34" width="416" height="14" fill="{CHROME}"/>
  <line x1="448" y1="48" x2="864" y2="48" stroke="{BORDER}"/>
  <circle cx="464" cy="32" r="3.8" fill="{LAVENDER}"/>
  <text x="475" y="36" class="mono" font-size="10.8" fill="{TEXT}">data_science_profile.ipynb</text>
  <text x="848" y="36" class="mono" font-size="9.5" fill="{LAVENDER}" text-anchor="end">live stats</text>

  <text x="466" y="72" class="mono" font-size="10.2" fill="{TEXT_SOFT}"><tspan fill="{PEACH}">degree</tspan>   :  <tspan fill="{MINT}">M.Sc. Data Science</tspan></text>
  <text x="466" y="91" class="mono" font-size="10.2" fill="{TEXT_SOFT}"><tspan fill="{PEACH}">prev</tspan>     :  B.Sc. Computer Engineering · Univ. of Isfahan</text>
  <text x="466" y="110" class="mono" font-size="10.2" fill="{TEXT_SOFT}"><tspan fill="{PEACH}">github</tspan>   :  <tspan fill="{TURQUOISE}">{public_repos} public repos</tspan> · <tspan fill="{GOLD}">{followers} followers</tspan> · up {esc(uptime)}</text>

  <text x="466" y="128" class="mono" font-size="8.6" fill="{DIM}">DATA SCIENCE &amp; AI</text>
  {"".join(ds_svg)}

  <text x="466" y="196" class="mono" font-size="8.6" fill="{DIM}">PUBLIC LANGUAGE FOOTPRINT (AUTO-UPDATED DAILY)</text>
  {"".join(lang_bars)}
</g>
<rect x="0.5" y="0.5" width="879" height="329" rx="13.5" fill="none" stroke="{BORDER}"/>
</svg>
"""


def main():
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    repos = gh_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    lang_bytes: dict[str, int] = {}
    for repo in repos:
        if repo.get("name") == USERNAME:
            continue
        langs_url = repo.get("languages_url")
        if not langs_url:
            continue
        data = gh_get(langs_url)
        for k, v in data.items():
            lang_bytes[k] = lang_bytes.get(k, 0) + int(v)

    total = sum(lang_bytes.values()) or 1
    ordered = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)
    top4 = [(k, v * 100.0 / total, LANG_COLORS.get(k, MUTED)) for k, v in ordered[:4]]
    other_val = sum(v for _, v in ordered[4:])
    if other_val > 0:
        top4.append(("Other", other_val * 100.0 / total, MUTED))

    uptime = format_uptime(user["created_at"])
    svg = render(int(user["public_repos"]), int(user["followers"]), uptime, top4)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Updated {OUT_PATH} ({user['public_repos']} repos, {user['followers']} followers, up {uptime})")


if __name__ == "__main__":
    main()
