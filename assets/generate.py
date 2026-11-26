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


# ---------- project cards ----------
PROJECTS = [  # slug, name, dot colour, lines, stack, link label
    ("toriiway", "ToriiWay", "#ec4899", ["Free Japanese-learning site: kana, kanji,", "a typing game and JLPT practice."], "astro · typescript · drizzle", "toriiway.xyz"),
    ("suvaro", "Suvaro", "#22c55e", ["A calm, simple web app to track", "personal expenses by hand."], "astro · svelte · turso · better auth", "suvaro.xyz"),
    ("cupid", "cupid player", "#8b5cf6", ["A tiny pixel-art music player for Windows", "with offline playback and synced lyrics."], "rust · tauri · typescript", "desktop app"),
    ("binku", "Binku", "#f97316", ["A K-pop photocard binder", "for iOS and Android."], "expo · react native · supabase", "mobile app"),
    ("cache", "Cache", "#06b6d4", ["An art gallery with image embeddings", "and an explorable canvas map."], "astro · react · cloudflare r2", "web app"),
    ("devfolio", "Devfolio", None, ["My portfolio: interactive, creative", "and built with care."], "astro · typescript · three.js", "swogvex.dev"),
]


def card(c, i, name, dot, lines, stack, tag):
    w, h = 400, 132
    dot = dot or c["accent"]
    body = "".join(
        f'<text x="24" y="{70 + j*19}" font-family="{SANS}" font-size="13" fill="{c["muted"]}">{esc(t)}</text>' for j, t in enumerate(lines)
    )
    t0 = 0.25 + i * 0.08
    # GitHub serves README SVGs as <img>, which never receives :hover, so the colour arrives on entrance instead.
    css = (
        f"@keyframes glow{{0%{{stroke:{dot};stroke-opacity:1}}100%{{stroke:{c['border']};stroke-opacity:1}}}}"
        f".glow{{animation:glow 1.8s ease {t0+.3:.2f}s both}}"
        f".sheen{{transform:translateX(-160px);animation:sheen 1.4s cubic-bezier(.4,0,.2,1) {t0+.35:.2f}s forwards}}"
        "@keyframes sheen{to{transform:translateX(560px)}}"
        "@media (prefers-reduced-motion:reduce){.glow{animation:none}.sheen{display:none}}"
    )
    b = (
        f'<defs><linearGradient id="tint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{dot}" stop-opacity=".16"/><stop offset=".6" stop-color="{dot}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="{dot}" stop-opacity="0"/><stop offset=".5" stop-color="{dot}" stop-opacity=".14"/><stop offset="1" stop-color="{dot}" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="box"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs>'
        f'<g class="f"{d(t0)}><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{c["surface"]}"/>'
        f'<rect class="fade" style="animation-delay:{t0+.3:.2f}s" width="{w}" height="{h}" rx="8" fill="url(#tint)"/>'
        f'<g clip-path="url(#box)"><rect class="sheen" x="0" y="-20" width="120" height="{h+40}" fill="url(#shine)" transform="skewX(-20)"/>'
        f'<line class="draw" x1="0" y1="1" x2="{w}" y2="1" stroke="{dot}" stroke-width="2" style="--len:{w};animation-delay:{t0+.3:.2f}s"/></g>'
        f'<rect class="glow" x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="none" stroke="{c["border"]}"/>'
        f'<circle cx="30" cy="36" r="6" fill="{dot}"/><circle cx="30" cy="36" r="11" fill="{dot}" opacity=".18"/>'
        f'<text x="50" y="42" font-family="{SANS}" font-size="17" font-weight="600" fill="{c["fg"]}">{esc(name)}</text>'
        f'<text x="{w-24}" y="41" text-anchor="end" font-family="{MONO}" font-size="11" fill="{c["faint"]}">{esc(tag)} ↗</text>'
        f"{body}"
        f'<text x="24" y="{h-14}" font-family="{MONO}" font-size="11" fill="{c["accent"]}">{esc(stack)}</text></g>'
    )
    return svg(w, h + 10, b, f"{name}: {' '.join(lines)} ({stack})", css)  # +10: gap between card rows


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


CARD_W = ' width="400"'  # fixed width: two per row on desktop, wraps to one per row on phones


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
    cards = "\n".join(
        f'  <a href="{LINKS[s]}">{asset(f"card-{s}.svg", name, CARD_W)}</a>'
        for s, name, *_ in PROJECTS
    )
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

<p>
{cards}
</p>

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
        for i, (slug, name, dot, lines, st, tag) in enumerate(PROJECTS):
            files[f"card-{slug}.svg"] = card(c, i, name, dot, lines, st, tag)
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
