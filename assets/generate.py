"""Generates the animated SVG components for the swogvex profile README.

Usage (from the repo root): python assets/generate.py .
Writes assets/{dark,light}/*.svg and README.md. Edit PROJECTS / SOCIALS / LINKS / STACK here, never the outputs.
"""
import sys
from pathlib import Path
from urllib.parse import quote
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


ROLE = "full stack developer  ·  it systems &amp; networks technician"
TAGLINE = "i build calm, minimal things for the web, and sometimes for your phone."


# ---------- icons ----------
GLOBE = "M12 2a10 10 0 100 20 10 10 0 000-20zm6.9 6h-2.95a15.6 15.6 0 00-1.38-3.56A8.03 8.03 0 0118.9 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a8.2 8.2 0 010-4h3.38a16.5 16.5 0 000 4H4.26zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.99 7.99 0 015.08 16zm2.95-8H5.08a7.99 7.99 0 014.33-3.56A15.6 15.6 0 008.03 8zM12 19.96A14.1 14.1 0 0110.09 16h3.82A14.1 14.1 0 0112 19.96zM14.34 14H9.66a14.7 14.7 0 010-4h4.68a14.7 14.7 0 010 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 01-4.33 3.56zM16.36 14a16.5 16.5 0 000-4h3.38a8.2 8.2 0 010 4h-3.38z"
X = "M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"
DISCORD = "M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"
SPOTIFY = "M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"

SOCIALS = [  # slug, label, icon path
    ("portfolio", "swogvex.dev", GLOBE),
    ("x", "@swogvex", X),
    ("discord", "swogvex", DISCORD),
    ("spotify", "on repeat", SPOTIFY),
]
LINKS = {
    "portfolio": "https://swogvex.dev",
    "x": "https://x.com/swogvex",
    "discord": "https://discord.com/users/472829324555190272",
    "spotify": "https://open.spotify.com/user/9o270oz74n16000wi5fj7dvux",
}
PROJECTS = [  # key in the code, link label, one-line comment, url
    ("toriiway", "toriiway.xyz", "learn japanese: kana, kanji, typing & jlpt", "https://toriiway.xyz"),
    ("orquel", "gh/orquel", "local-first AI workspace, models side by side", "https://github.com/swogvex/orquel"),
    ("suvaro", "suvaro.xyz", "a calm way to track your expenses by hand", "https://suvaro.xyz"),
    ("cupid_player", "gh/cupid-player", "pixel-art music player, offline playback", "https://github.com/swogvex/cupid-player"),
    ("binku", "gh/binku", "a k-pop photocard binder for your phone", "https://github.com/swogvex/binku"),
    ("cache", "cache-ochre.vercel.app", "an art gallery on an explorable canvas", "https://cache-ochre.vercel.app"),
]
STACK = [  # name, simple-icons slug, brand colour
    ("TypeScript", "typescript", "3178C6"), ("JavaScript", "javascript", "F7DF1E"), ("Python", "python", "3776AB"),
    ("React", "react", "61DAFB"), ("Next.js", "nextdotjs", "000000"), ("Astro", "astro", "BC52EE"),
    ("Svelte", "svelte", "FF3E00"), ("Node.js", "nodedotjs", "5FA04E"), ("Tailwind", "tailwindcss", "06B6D4"),
    ("Rust", "rust", "000000"), ("Tauri", "tauri", "24C8D8"), ("Supabase", "supabase", "3FCF8E"),
    ("Cloudflare", "cloudflare", "F38020"), ("Vercel", "vercel", "000000"), ("Git", "git", "F05032"), ("Linux", "linux", "FCC624"),
]
# GitHub's own syntax colours, so the editor looks native on either theme
SYNTAX = {
    "dark": dict(kw="#ff7b72", st="#a5d6ff", pr="#d2a8ff", bg="#0d1117"),
    "light": dict(kw="#cf222e", st="#0a3069", pr="#8250df", bg="#ffffff"),
}


# ---------- socials: flat key-like buttons ----------
def social(c, i, kind, label, path):
    w = int(40 + (len(kind) + len(label) + 3) * 7.6 + 12)
    b = (
        f'<g class="f"{d(.15 + i*.08)}><rect width="{w}" height="36" rx="6" fill="{c["border"]}"/>'
        f'<rect x="1" y="1" width="{w-2}" height="32" rx="5" fill="{c["surface"]}"/>'
        f'<path d="{path}" fill="{c["accent"]}" transform="translate(13 9) scale(.667)"/>'
        f'<text x="38" y="22" font-family="{MONO}" font-size="12.5" fill="{c["muted"]}">{kind} '
        f'<tspan fill="{c["fg"]}">{esc(label)}</tspan><tspan fill="{c["faint"]}"> ↗</tspan></text></g>'
    )
    return svg(w, 36, b, f"{kind}: {label}")


# ---------- the editor ----------
def code_lines():
    s = lambda v: (f'"{v}"', "st")
    key_w = max(len(k) for k, *_ in PROJECTS) + 6
    val_w = max(len(l) for _, l, *_ in PROJECTS) + 4
    return [
        [("// hey, i'm swogvex", "cm")],
        [("const ", "kw"), ("swogvex", "pr"), (" = {", "fg")],
        [("  role: [", "fg"), s("full stack developer"), (", ", "fg"), s("it systems & networks technician"), ("],", "fg")],
        [("  motto: ", "fg"), s(TAGLINE), (",", "fg")],
        [("  building: ", "fg"), ('"orquel"', "ac"), (",  ", "fg"), ("// AI models side by side, one permission manager", "cm")],
        [("  projects: {", "fg")],
        *[[(f"    {k}: ".ljust(key_w), "fg"), (f'"{l}",'.ljust(val_w), "st"), (f"// {cm}", "cm")] for k, l, cm, _ in PROJECTS],
        [("  },", "fg")],
        [("  stack: [", "fg"), *[t for n in ["ts", "react", "next", "astro", "svelte", "rust", "tauri", "supabase"] for t in (s(n), (", ", "fg"))][:-1], ("],", "fg")],
        [("  links: { web: ", "fg"), s("swogvex.dev"), (", x: ", "fg"), s("@swogvex"), (", discord: ", "fg"), s("swogvex"), (" },", "fg")],
        [("} ", "fg"), ("as const", "kw"), (";", "fg")],
    ]


def editor(c, theme):
    sx = SYNTAX[theme]
    col = dict(fg=c["fg"], cm=c["faint"], ac=c["accent"], **sx)
    lines = code_lines()
    w, top, step = 840, 74, 22
    code_bottom = top + (len(lines) - 1) * step + 16
    h = code_bottom + 26 + 11
    t = lambda x, y, s, fill, extra="": f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="12.5" fill="{fill}" {extra}>{s}</text>'
    b = f'<clipPath id="fr"><rect x="20.5" y="10.5" width="799" height="{h-21}" rx="8"/></clipPath><g class="fade"{d(0)} clip-path="url(#fr)">'
    b += f'<rect x="20" y="10" width="800" height="{h-20}" fill="{sx["bg"]}"/><rect x="20" y="10" width="800" height="36" fill="{c["surface"]}"/>'
    x = 21
    for i, tab in enumerate(["swogvex.ts", "projects.json", "README.md"]):
        tw = len(tab) * 7.6 + 34
        if i == 0:
            b += f'<rect x="{x}" y="10" width="{tw}" height="37" fill="{sx["bg"]}"/><rect x="{x}" y="10" width="{tw}" height="2" fill="{c["accent"]}"/>'
        b += t(x + 17, 33, tab, c["fg"] if i == 0 else c["muted"]) + f'<line x1="{x+tw+.5}" y1="10" x2="{x+tw+.5}" y2="46" stroke="{c["border"]}"/>'
        x += tw
    b += f'<line x1="{x}" y1="46.5" x2="820" y2="46.5" stroke="{c["border"]}"/><line x1="21" y1="46.5" x2="{21+len("swogvex.ts")*7.6+34}" y2="46.5" stroke="{sx["bg"]}"/>'
    b += f'<line x1="62.5" y1="47" x2="62.5" y2="{code_bottom}" stroke="{c["border"]}"/><line x1="758.5" y1="47" x2="758.5" y2="{code_bottom}" stroke="{c["border"]}"/>'
    # status bar
    b += f'<rect x="20" y="{code_bottom}" width="800" height="26" fill="{c["accent"]}"/>'
    b += t(34, code_bottom + 17, "main ✓  ·  0 problems  ·  swogvex.dev", sx["bg"])
    b += t(806, code_bottom + 17, "TypeScript  ·  UTF-8  ·  LF", sx["bg"], 'text-anchor="end"') + "</g>"
    for i, toks in enumerate(lines):
        y, dl = top + i * step, d(.25 + i * .12)
        spans = "".join(f'<tspan fill="{col[k]}">{esc(s)}</tspan>' for s, k in toks)
        length = sum(len(s) for s, _ in toks)
        b += f'<g class="f"{dl}>' + t(52, y, str(i + 1), c["faint"], 'text-anchor="end"')
        b += f'<text x="76" y="{y}" font-family="{MONO}" font-size="12.5" xml:space="preserve">{spans}</text>'
        b += f'<rect x="768" y="{56 + i*5}" width="{max(6, min(42, length*.48)):.0f}" height="2.5" rx="1" fill="{c["border"]}"/></g>'
    end = .25 + len(lines) * .12
    last = sum(len(s) for s, _ in lines[-1])
    cy = top + (len(lines) - 1) * step
    b += f'<rect class="blink" x="{76 + last*7.55:.0f}" y="{cy-12}" width="7" height="15" fill="{c["accent"]}" style="opacity:0"/>'
    css = (
        "text{white-space:pre}"
        f".blink{{animation:blink 1.1s steps(1) {end:.2f}s infinite}}@keyframes blink{{0%{{opacity:1}}50%{{opacity:0}}}}"
        "@media (prefers-reduced-motion:reduce){.blink{animation:none;opacity:1!important}}"
    )
    alt = f"swogvex.ts: hey, i'm swogvex, {ROLE.replace('&amp;', '&')}. building orquel. projects: " + ", ".join(k for k, *_ in PROJECTS)
    return svg(w, h, b, alt, css)


# ---------- README ----------
def pic(dark, light, alt, attrs=""):
    """<picture> that follows the visitor's GitHub theme."""
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}">'
        f'<img src="{light}" alt="{esc(alt)}"{attrs}></picture>'
    )


def asset(name, alt, attrs=' width="100%"'):
    return pic(f"assets/dark/{name}", f"assets/light/{name}", alt, attrs)


def badge(name, slug, color):
    return f'<img src="https://img.shields.io/badge/-{quote(name)}-{color}?style=flat-square&logo={slug}&logoColor=white&labelColor=555" alt="{name}">'


def readme():
    socials = "\n".join(f'  <a href="{LINKS[s]}">{asset(f"social-{s}.svg", f"{s}: {label}", "")}</a>' for s, label, _ in SOCIALS)
    # the editor is one image, so each project gets its own link underneath
    links = " &nbsp;·&nbsp; ".join(f'<a href="{url}"><code>{label} ↗</code></a>' for _, label, _, url in PROJECTS)
    half = len(STACK) // 2  # two even rows instead of a 13 + 3 wrap
    badges = "\n  <br>\n".join("\n".join("  " + badge(*s) for s in row) for row in (STACK[:half], STACK[half:]))
    alt = f"swogvex.ts: hey, i'm swogvex, {ROLE.replace('&amp;', '&')}. " + "; ".join(f"{k}: {cm}" for k, _, cm, _ in PROJECTS)
    return f"""<div align="center">

{asset("editor.svg", alt)}

<sub>{links}</sub>

<p>
{badges}
</p>

<p>
{socials}
</p>

<img src="https://komarev.com/ghpvc/?username=swogvex&style=flat-square&color=9c4c24&label=views" alt="profile views">

</div>
<!-- generated by assets/generate.py: edit that file, then run `python assets/generate.py .` -->
"""


def main():
    for theme, c in THEMES.items():
        out = OUT / theme
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.svg"):  # outputs only ever come from here, so stale ones can go
            old.unlink()
        files = {"editor.svg": editor(c, theme)}
        for i, (slug, label, path) in enumerate(SOCIALS):
            files[f"social-{slug}.svg"] = social(c, i, slug, label, path)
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
