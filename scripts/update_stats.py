import json
import os
import urllib.request
from datetime import datetime
from pathlib import Path

USERNAME = "taha-najaf"
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "telemetry.svg"

BG = "#0b0f17"
BORDER = "#1f2937"
BORDER_HI = "#283548"
TEXT_SOFT = "#cbd5e1"
DIM = "#64748b"
EMERALD = "#10b981"
EMERALD_SOFT = "#34d399"
CYAN = "#38bdf8"
AMBER = "#f59e0b"
ROSE = "#f43f5e"
FONT_MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

LANG_COLORS = {
    "Python": "#3572A5",
    "C#": "#7355dd",
    "C++": "#f34b7d",
    "PHP": "#4F5D95",
    "MATLAB": "#e16737",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "Go": "#00ADD8",
    "HTML": "#e34c26",
    "Shell": "#89e051",
    "PowerShell": "#012456",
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
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(public_repos: int, followers: int, joined: str, langs: list[tuple[str, float, str]]) -> str:
    bar_x, bar_w = 468, 376
    cur = bar_x
    segs = []
    for _, pct, col in langs:
        w = max(2.0, bar_w * (pct / 100.0))
        if cur + w > bar_x + bar_w:
            w = (bar_x + bar_w) - cur
        if w > 0:
            segs.append(f'<rect x="{cur:.1f}" y="156" width="{w:.1f}" height="10" fill="{col}"/>')
            cur += w

    legend_items = []
    for i, (name, pct, col) in enumerate(langs[:6]):
        col_idx = i % 3
        row_idx = i // 3
        lx = 468 + col_idx * 126
        ly = 188 + row_idx * 22
        legend_items.append(
            f'<circle cx="{lx + 4}" cy="{ly - 4}" r="3.8" fill="{col}"/>'
            f'<text x="{lx + 13}" y="{ly}" class="mono" font-size="10.5" fill="{TEXT_SOFT}">{esc(name)} <tspan fill="{DIM}">{pct:.1f}%</tspan></text>'
        )

    rows = [
        ("AI &amp; ML", [("PyTorch", EMERALD), ("TensorFlow", AMBER), ("Gymnasium", CYAN), ("LLMs", EMERALD_SOFT)]),
        ("Systems", [("TCP/IP", CYAN), ("OpenGL", ROSE), ("SQLite", TEXT_SOFT), ("Linux", AMBER)]),
        ("Languages", [("Python", "#3572A5"), ("C++", "#f34b7d"), ("C#", "#7355dd"), ("TypeScript", "#3178c6")]),
    ]
    stack_svg = []
    for ri, (label, chips) in enumerate(rows):
        ry = 68 + ri * 52
        stack_svg.append(f'<text x="36" y="{ry}" class="mono" font-size="9.5" fill="{DIM}" letter-spacing="1">{label}</text>')
        cx = 36
        for cname, ccol in chips:
            cw = max(62, len(cname) * 7.2 + 22)
            stack_svg.append(
                f'<rect x="{cx:.1f}" y="{ry + 9}" width="{cw:.1f}" height="24" rx="6" fill="#0d1320" stroke="{BORDER_HI}"/>'
                f'<circle cx="{cx + 11:.1f}" cy="{ry + 21}" r="2.8" fill="{ccol}"/>'
                f'<text x="{cx + 19:.1f}" y="{ry + 25}" class="mono" font-size="10.5" fill="{TEXT_SOFT}">{esc(cname)}</text>'
            )
            cx += cw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="240" viewBox="0 0 880 240" role="img" aria-label="Tech stack and live GitHub telemetry for {USERNAME}">
<defs>
  <linearGradient id="tbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#111827"/>
    <stop offset="100%" stop-color="{BG}"/>
  </linearGradient>
  <clipPath id="barClip"><rect x="{bar_x}" y="156" width="{bar_w}" height="10" rx="5"/></clipPath>
</defs>
<style>
  text {{ font-family: {FONT_SANS}; }}
  .mono {{ font-family: {FONT_MONO}; }}
</style>
<rect width="880" height="240" rx="14" fill="url(#tbg)"/>
<rect x="0" y="0" width="880" height="38" rx="14" fill="{BG}" opacity="0.65"/>
<rect x="0" y="24" width="880" height="14" fill="{BG}" opacity="0.65"/>
<line x1="0" y1="38" x2="880" y2="38" stroke="{BORDER}"/>
<circle cx="24" cy="19" r="3.8" fill="{EMERALD}"/>
<text x="36" y="23" class="mono" font-size="10.5" fill="{TEXT_SOFT}">STACK &amp; TELEMETRY</text>
<text x="854" y="23" class="mono" font-size="10" fill="{DIM}" text-anchor="end">PUBLIC REPOS · AUTO-SYNCED</text>
{"".join(stack_svg)}
<line x1="436" y1="54" x2="436" y2="218" stroke="{BORDER}"/>
<text x="468" y="68" class="mono" font-size="9.5" fill="{DIM}" letter-spacing="1">GITHUB METRICS</text>
<rect x="468" y="80" width="118" height="52" rx="8" fill="#0d1320" stroke="{BORDER_HI}"/>
<text x="482" y="100" class="mono" font-size="9" fill="{DIM}">PUBLIC REPOS</text>
<text x="482" y="122" font-size="20" font-weight="700" fill="{EMERALD_SOFT}">{public_repos}</text>
<rect x="597" y="80" width="118" height="52" rx="8" fill="#0d1320" stroke="{BORDER_HI}"/>
<text x="611" y="100" class="mono" font-size="9" fill="{DIM}">FOLLOWERS</text>
<text x="611" y="122" font-size="20" font-weight="700" fill="{CYAN}">{followers}</text>
<rect x="726" y="80" width="118" height="52" rx="8" fill="#0d1320" stroke="{BORDER_HI}"/>
<text x="740" y="100" class="mono" font-size="9" fill="{DIM}">JOINED</text>
<text x="740" y="120" font-size="16" font-weight="700" fill="{AMBER}">{esc(joined)}</text>
<text x="468" y="149" class="mono" font-size="9" fill="{DIM}" letter-spacing="1">LANGUAGE FOOTPRINT</text>
<rect x="{bar_x}" y="156" width="{bar_w}" height="10" rx="5" fill="#1e293b"/>
<g clip-path="url(#barClip)">
{"".join(segs)}
</g>
{"".join(legend_items)}
<rect x="0.5" y="0.5" width="879" height="239" rx="13.5" fill="none" stroke="{BORDER_HI}"/>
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
    top5 = [(k, v * 100.0 / total, LANG_COLORS.get(k, "#64748b")) for k, v in ordered[:5]]
    other_val = sum(v for _, v in ordered[5:])
    if other_val > 0:
        top5.append(("Other", other_val * 100.0 / total, "#64748b"))

    created = datetime.strptime(user["created_at"], "%Y-%m-%dT%H:%M:%SZ")
    joined = created.strftime("%b %Y")
    svg = render(int(user["public_repos"]), int(user["followers"]), joined, top5)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Updated {OUT_PATH} ({user['public_repos']} repos, {user['followers']} followers)")


if __name__ == "__main__":
    main()
