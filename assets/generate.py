"""Generates the animated SVG components for the swogvex profile README.

Usage (from the repo root): python assets/generate.py .
Writes assets/{dark,light}/*.svg and README.md. Edit PROJECTS / SOCIALS / LINKS here, never the outputs.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(sys.argv[1]) / "assets"

# Palette taken from swogvex.dev (accent) + GitHub's own neutrals so cards sit naturally on the page.
THEMES = {
    "dark": dict(fg="#e6edf3", muted="#8b949e", faint="#6e7681", border="#30363d", surface="#161b22", accent="#e4a178"),
    "light": dict(fg="#1f2328", muted="#59636e", faint="#818b98", border="#d1d9e0", surface="#f6f8fa", accent="#9c4c24"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
JP = "'Hiragino Sans', 'Yu Gothic UI', 'Yu Gothic', 'Meiryo', 'Noto Sans JP', sans-serif"

BASE_CSS = """
.f{opacity:0;animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}
.fade{opacity:0;animation:fade 1s ease forwards}
.draw{stroke-dasharray:var(--len);stroke-dashoffset:var(--len);animation:draw 1.1s cubic-bezier(.6,0,.2,1) forwards}
.tw{transform-box:fill-box;transform-origin:center;animation:tw 2.8s ease-in-out infinite}
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
@keyframes fade{to{opacity:1}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes tw{0%,100%{opacity:.25;transform:scale(.7)}50%{opacity:1;transform:scale(1)}}
@media (max-width:560px){.m1{font-size:22px}.m2{font-size:26px}.m3{font-size:22px}.m4{font-size:24px}.m5{font-size:54px}}
@media (prefers-reduced-motion:reduce){.f,.fade{animation:none;opacity:1}.draw{animation:none;stroke-dashoffset:0}.tw{animation:none;opacity:.8}}
"""


def svg(w, h, body, title, extra_css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
        f"<title>{esc(title)}</title><style>{BASE_CSS}{extra_css}</style>{body}</svg>\n"
    )


def d(t):
    return f' style="animation-delay:{t:.2f}s"'


def star(x, y, r, color, delay):
    # four-point sparkle
    p = f"M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r}Z"
    return f'<path class="tw" d="{p}" fill="{color}" style="animation-delay:{delay:.2f}s"/>'


ROLE = "full stack developer  ·  it systems &amp; networks technician"
TAGLINE = "i build calm, minimal things for the web, and sometimes for your phone."


# ---------- headers ----------
def header_minimal(c):
    w, h = 840, 230
    b = (
        f'<text class="f m1"{d(0)} x="420" y="44" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{c["accent"]}" letter-spacing="2">hello, world</text>'
        f'<text class="f m5"{d(.15)} x="420" y="108" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="700" fill="{c["fg"]}" letter-spacing="-1">hey, i\'m <tspan fill="{c["accent"]}">swogvex</tspan>.</text>'
        f'<text class="f m2"{d(.35)} x="420" y="148" text-anchor="middle" font-family="{SANS}" font-size="17" fill="{c["fg"]}" opacity=".9">{ROLE}</text>'
        f'<text class="f m3"{d(.55)} x="420" y="180" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{c["muted"]}">{TAGLINE}</text>'
        f'<line class="draw" x1="390" y1="208" x2="450" y2="208" stroke="{c["accent"]}" stroke-width="2.5" stroke-linecap="round" style="--len:60;animation-delay:.8s"/>'
        + star(655, 66, 9, c["accent"], 0.9)
        + star(186, 104, 6, c["accent"], 1.6)
        + star(678, 94, 4, c["muted"], 2.2)
    )
    return svg(w, h, b, "hey, i'm swogvex. full stack developer and IT systems & networks technician")


# ---------- socials ----------
GLOBE = "M12 2a10 10 0 100 20 10 10 0 000-20zm6.9 6h-2.95a15.6 15.6 0 00-1.38-3.56A8.03 8.03 0 0118.9 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a8.2 8.2 0 010-4h3.38a16.5 16.5 0 000 4H4.26zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.99 7.99 0 015.08 16zm2.95-8H5.08a7.99 7.99 0 014.33-3.56A15.6 15.6 0 008.03 8zM12 19.96A14.1 14.1 0 0110.09 16h3.82A14.1 14.1 0 0112 19.96zM14.34 14H9.66a14.7 14.7 0 010-4h4.68a14.7 14.7 0 010 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 01-4.33 3.56zM16.36 14a16.5 16.5 0 000-4h3.38a8.2 8.2 0 010 4h-3.38z"
X = "M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"
DISCORD = "M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"
SPOTIFY = "M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"

SOCIALS = [  # slug, label, icon path, brand colour (None = accent / fg)
    ("portfolio", "swogvex.dev", GLOBE, None),
    ("x", "@swogvex", X, "fg"),
    ("discord", "swogvex", DISCORD, "#5865F2"),
    ("spotify", "on repeat", SPOTIFY, "#1DB954"),
]


def social(c, i, label, path, color):
    w = int(56 + len(label) * 7.6)
    col = c["accent"] if color is None else c["fg"] if color == "fg" else color
    b = (
        f'<g class="f"{d(.7 + i*.1)}><rect x=".5" y=".5" width="{w-1}" height="35" rx="6" fill="{c["surface"]}" stroke="{c["border"]}"/>'
        f'<path d="{path}" fill="{col}" transform="translate(15 10) scale(.667)"/>'
        f'<text x="40" y="23" font-family="{SANS}" font-size="13" fill="{c["fg"]}">{esc(label)}</text></g>'
    )
    return svg(w, 36, b, label)


# ---------- section titles ----------
def title(c, text, delay):
    w, h = 840, 44
    tw = len(text) * 8.4
    b = (
        f'<g class="f"{d(delay)}>' + star(420 - tw / 2 - 18, 24, 5, c["accent"], delay + 1)
        + f'<text class="m4" x="420" y="29" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{c["fg"]}" letter-spacing="3">{esc(text)}</text></g>'
        f'<line class="draw" x1="{420-14}" y1="40" x2="{420+14}" y2="40" stroke="{c["accent"]}" stroke-width="2" stroke-linecap="round" style="--len:28;animation-delay:{delay+.3:.2f}s"/>'
    )
    return svg(w, h, b, text)


# ---------- projects terminal ----------
PROJECTS = [  # slug, name, kind, one-line description, link label
    ("toriiway", "ToriiWay", "web", "learn japanese: kana, kanji, typing & jlpt", "toriiway.xyz"),
    ("suvaro", "Suvaro", "web", "a calm way to track your expenses by hand", "suvaro.xyz"),
    ("cupid", "cupid player", "desktop", "pixel-art music player with offline playback", "cupid player"),
    ("binku", "Binku", "mobile", "a k-pop photocard binder for your phone", "binku"),
    ("cache", "Cache", "web", "an art gallery on an explorable canvas", "cache"),
    ("devfolio", "Devfolio", "web", "my interactive portfolio, built with care", "swogvex.dev"),
]
# soft, desaturated project colours per theme (same order as PROJECTS)
SOFT = {
    "dark": ["#f2a7c3", "#93d6a9", "#b9a8f0", "#f3bd8f", "#92cfdc", "#e4a178"],
    "light": ["#b9577f", "#3d8a5c", "#7562b8", "#b56a2e", "#2e8396", "#9c4c24"],
}


def typed(x, y, text, size, color, begin, cid, cps=18):
    """Typewriter: a clip rect grows one monospace character at a time (SMIL works inside <img>)."""
    cw = size * 0.6
    vals = ";".join(f"{k*cw:.1f}" for k in range(len(text) + 1))
    return (
        f'<clipPath id="{cid}"><rect x="{x}" y="{y-size}" width="0" height="{size*1.5}">'
        f'<animate attributeName="width" values="{vals}" dur="{len(text)/cps:.2f}s" begin="{begin:.2f}s" fill="freeze" calcMode="discrete"/></rect></clipPath>'
        f'<text clip-path="url(#{cid})" x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{color}">{esc(text)}</text>'
    )


def projects_terminal(c, theme):
    w, top, step = 840, 124, 30
    h = top + len(PROJECTS) * step + 36
    soft = SOFT[theme]
    cmd = "ls -l ~/projects"
    rows_at = 0.35 + len(cmd) / 18 + 0.15  # rows appear once the command is typed
    t = lambda x, y, s, size, fill, fam=MONO, extra="": f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
    frame = (
        f'<g class="fade"{d(0)}><rect x="20.5" y="10.5" width="799" height="{h-21}" rx="8" fill="{c["surface"]}" stroke="{c["border"]}"/>'
        + "".join(f'<circle cx="{44+k*20}" cy="34" r="6" fill="{soft[n]}"/>' for k, n in enumerate([0, 3, 1]))
        + t(420, 39, "swogvex@github: ~/projects", 12, c["faint"], extra='text-anchor="middle" class="desk"')
        + f'<line x1="21" y1="56.5" x2="819" y2="56.5" stroke="{c["border"]}"/></g>'
    )
    # desktop: permissions, kind, name, description
    desk = '<g class="desk">' + t(48, 90, "$", 14, c["accent"]) + typed(66, 90, cmd, 14, c["fg"], 0.35, "cmdd")
    # phones: bigger type, only name and description (the media query below swaps the two groups)
    mob = '<g class="mob">' + t(48, 92, "$", 22, c["accent"]) + typed(76, 92, cmd, 22, c["fg"], 0.35, "cmdm")
    for i, (slug, name, kind, short, _) in enumerate(PROJECTS):
        y, dl = top + i * step, d(rows_at + i * 0.1)
        desk += (
            f'<g class="f"{dl}>' + t(48, y, "drwxr-xr-x", 13, c["faint"]) + t(150, y, kind, 13, c["muted"])
            + t(236, y, esc(slug) + "/", 13, soft[i], extra='font-weight="700"') + t(356, y, esc(short), 13, c["muted"], SANS) + "</g>"
        )
        mob += (
            f'<g class="f"{dl}>' + t(48, y + 4, esc(slug) + "/", 21, soft[i], extra='font-weight="700"')
            + t(238, y + 4, esc(short), 20, c["muted"], SANS) + "</g>"
        )
    end = rows_at + len(PROJECTS) * 0.1 + 0.2

    def prompt(size, x, cls):
        return (
            f'<g class="fade {cls}"{d(end)}>' + t(48, h - 30, "$", size, c["accent"])
            + f'<rect class="blink" x="{x}" y="{h-30-size+2}" width="{size*.55:.0f}" height="{size+2}" fill="{c["accent"]}"/></g>'
        )

    b = frame + desk + "</g>" + mob + "</g>" + prompt(14, 66, "desk") + prompt(22, 76, "mob")
    css = (
        ".mob{display:none}@media (max-width:560px){.desk{display:none}.mob{display:inline}}"
        f".blink{{animation:blink 1.1s steps(1) {end+.3:.2f}s infinite}}@keyframes blink{{50%{{opacity:0}}}}"
        "@media (prefers-reduced-motion:reduce){.blink{animation:none}}"
    )
    return svg(w, h, b, "ls ~/projects: " + "; ".join(f"{p[1]}, {p[2]} app: {p[3]}" for p in PROJECTS), css)


# ---------- footer ----------
def footer(c):
    w, h = 840, 96
    b = (
        f'<line class="draw" x1="402" y1="20" x2="120" y2="20" stroke="{c["border"]}" stroke-width="1" style="--len:282;animation-delay:.1s"/>'
        f'<line class="draw" x1="438" y1="20" x2="720" y2="20" stroke="{c["border"]}" stroke-width="1" style="--len:282;animation-delay:.1s"/>'
        + star(420, 20, 7, c["accent"], .3)
        + f'<text class="f m4"{d(.5)} x="420" y="62" text-anchor="middle" font-family="{SANS}" font-size="15" font-style="italic" fill="{c["muted"]}">stay hungry, stay foolish.</text>'
        f'<text class="f m1"{d(.7)} x="420" y="88" text-anchor="middle" font-family="{JP}" font-size="12" fill="{c["faint"]}" letter-spacing="3">またね</text>'
    )
    return svg(w, h, b, "stay hungry, stay foolish. またね (see you)")


# ---------- README ----------
LINKS = {
    "portfolio": "https://swogvex.dev",
    "x": "https://x.com/swogvex",
    "discord": "https://discord.com/users/472829324555190272",
    "spotify": "https://open.spotify.com/user/9o270oz74n16000wi5fj7dvux",
    "toriiway": "https://toriiway.xyz",
    "suvaro": "https://suvaro.xyz",
    "cupid": "https://github.com/swogvex/cupid-player",
    "binku": "https://github.com/swogvex/binku",
    "cache": "https://cache-ochre.vercel.app",
    "devfolio": "https://swogvex.dev",
}
STATS = "https://github-stats-extended.vercel.app/api"
SNAKE = "https://raw.githubusercontent.com/swogvex/swogvex/output"
# commas are %2C: a raw comma would split the URL inside <source srcset>
ICONS = "https://skillicons.dev/icons?i=" + "%2C".join("ts js py react nextjs astro svelte nodejs tailwind rust tauri supabase cloudflare vercel git linux".split()) + "&perline=8"


def pic(dark, light, alt, attrs=""):
    """<picture> that follows the visitor's GitHub theme."""
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}">'
        f'<img src="{light}" alt="{esc(alt)}"{attrs}></picture>'
    )


def asset(name, alt, attrs=' width="100%"'):
    return pic(f"assets/dark/{name}", f"assets/light/{name}", alt, attrs)


def stats_url(kind, theme):
    a, t = (THEMES[theme]["accent"][1:], THEMES[theme]["fg"][1:])
    q = f"username=swogvex&hide_border=true&hide_title=true&bg_color=00000000&title_color={a}&icon_color={a}&text_color={t}"
    if kind == "stats":
        return f"{STATS}?{q}&show_icons=true&hide_rank=true&hide=stars%2Cissues%2Ccontribs&show=prs_merged"  # %2C: commas would split srcset
    return f"{STATS}/top-langs/?{q}&layout=compact&langs_count=6"


def readme():
    socials = "\n".join(
        f'  <a href="{LINKS[s]}">{asset(f"social-{s}.svg", f"{s}: {label}", "")}</a>' for s, label, *_ in SOCIALS
    )
    # the terminal is one image, so each project gets its own link underneath
    links = " &nbsp;·&nbsp; ".join(f'<a href="{LINKS[s]}"><code>{label} ↗</code></a>' for s, _, _, _, label in PROJECTS)
    projects_alt = "ls ~/projects: " + "; ".join(f"{p[1]}: {p[3]}" for p in PROJECTS)
    stats = "\n".join(
        "  " + pic(stats_url(k, "dark"), stats_url(k, "light"), alt, f' height="{h}"')
        # same 1.11x scale for both cards (intrinsic heights 115 and 135) so their text matches
        for k, alt, h in [("stats", "GitHub stats", 128), ("langs", "Most used languages", 150)]
    )
    return f"""<div align="center">

{asset("header.svg", "hey, i'm swogvex. full stack developer and IT systems & networks technician")}

<p>
{socials}
</p>

<br>

{asset("title-projects.svg", "projects")}

{asset("projects.svg", projects_alt)}

<sub>{links}</sub>

{asset("title-stack.svg", "stack")}

<p>
  {pic(ICONS + "&theme=dark", ICONS + "&theme=light", "TypeScript, JavaScript, Python, React, Next.js, Astro, Svelte, Node.js, Tailwind, Rust, Tauri, Supabase, Cloudflare, Vercel, Git, Linux")}
</p>

{asset("title-stats.svg", "stats")}

<p>
{stats}
</p>

{asset("title-activity.svg", "activity")}

{pic(SNAKE + "/snake-dark.svg", SNAKE + "/snake-light.svg", "contribution snake", ' width="100%"')}

{asset("footer.svg", "stay hungry, stay foolish. see you")}

<img src="https://komarev.com/ghpvc/?username=swogvex&style=flat-square&color=9c4c24&label=views" alt="profile views">

</div>
<!-- generated by assets/generate.py: edit that file, then run `python assets/generate.py .` -->
"""


def main():
    for theme, c in THEMES.items():
        out = OUT / theme
        out.mkdir(parents=True, exist_ok=True)
        files = {"header.svg": header_minimal(c), "footer.svg": footer(c)}
        for t, dl in [("projects", .05), ("stack", .05), ("stats", .05), ("activity", .05)]:
            files[f"title-{t}.svg"] = title(c, t, dl)
        for i, (slug, label, path, col) in enumerate(SOCIALS):
            files[f"social-{slug}.svg"] = social(c, i, label, path, col)
        files["projects.svg"] = projects_terminal(c, theme)
        for name, content in files.items():
            (out / name).write_text(content, encoding="utf-8")
    (OUT.parent / "README.md").write_text(readme(), encoding="utf-8")
    # self-check: every file is well-formed XML
    import xml.dom.minidom
    for f in OUT.rglob("*.svg"):
        xml.dom.minidom.parse(str(f))
    print("ok", len(list(OUT.rglob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()
