from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

BG, FG, DIM = "#0A0A0A", "#F2F2F2", "#8A8A8A"
_fonts = {}
def font(key):
    if key not in _fonts:
        if key == "mono": _fonts[key] = TTFont(r"C:/Windows/Fonts/consola.ttf")
        else:
            w, wd = key
            _fonts[key] = instantiateVariableFont(TTFont(r"C:/Windows/Fonts/bahnschrift.ttf"), {"wght": w, "wdth": wd})
    return _fonts[key]

def path(text, key, size, x0, base, spacing=0, measure=False):
    f = font(key); gs = f.getGlyphSet(); cm = f.getBestCmap(); s = size / f["head"].unitsPerEm
    pen = SVGPathPen(gs); x = 0
    for ch in text:
        g = cm.get(ord(ch), cm[ord("?")])
        if not measure: gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x0 + x, base)))
        x += gs[g].width * s + spacing
    return pen.getCommands(), x - spacing

# ---------- typing terminal ----------
lines = [
    "building HostDeck: game servers in one click",
    "FiveM / Minecraft / CS2 / Rust / Palworld",
    "Go + React, one binary, runs anywhere",
    "PCBs in KiCad, AI on my own GPU",
]
W, H, SZ = 1280, 64, 26
_, cw = path("M", "mono", SZ, 0, 0, measure=True)
prompt = "> "
per = 5.0; total = per * len(lines)
css, body = [], []
x0 = 40
pp, pw = path(prompt, "mono", SZ, x0, 41)
body.append(f'<path d="{pp}" fill="{DIM}"/>')
tx = x0 + pw
for i, ln in enumerate(lines):
    d, w = path(ln, "mono", SZ, tx, 41)
    n = len(ln)
    a0 = i * per / total * 100; a1 = (i * per + 2.0) / total * 100
    a2 = (i * per + 3.9) / total * 100; a3 = (i * per + 4.6) / total * 100
    end = ((i + 1) * per) / total * 100
    css.append(f"@keyframes v{i}{{0%,{a0:.3f}%{{opacity:0}}{a0+0.01:.3f}%,{a3:.3f}%{{opacity:1}}{a3+0.01:.3f}%,100%{{opacity:0}}}}")
    css.append(f"@keyframes c{i}{{0%,{a0:.3f}%{{transform:translateX(0)}}{a1:.3f}%,{a2:.3f}%{{transform:translateX({w:.1f}px)}}{a3:.3f}%,100%{{transform:translateX(0)}}}}")
    css.append(f".l{i}{{opacity:0;animation:v{i} {total}s linear infinite}}.k{i}{{animation:c{i} {total}s steps({n}) infinite}}")
    body.append(f'<g class="l{i}"><clipPath id="r{i}"><rect class="k{i}" x="{tx-w:.1f}" y="0" width="{w:.1f}" height="{H}"/></clipPath>'
                f'<path d="{d}" fill="{FG}" clip-path="url(#r{i})"/>'
                f'<rect class="k{i}" x="{tx:.1f}" y="16" width="{cw*0.6:.1f}" height="32" fill="{FG}" style="animation-name:c{i},blink"/></g>')
css.append("@keyframes blink{0%,50%{fill-opacity:1}51%,100%{fill-opacity:0}}")
# simpler & robust blink: separate cursor animations are combined below
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>{"".join(css)}</style>
<rect width="{W}" height="{H}" rx="6" fill="{BG}" stroke="#262626"/>
{"".join(body)}
</svg>'''
# cursor: two animations need two durations
svg = svg.replace("animation-name:c", "animation:c").replace(',blink"', f' {total}s steps(1) infinite"')
import re
svg = re.sub(r'style="animation:c(\d+) ([\d.]+)s steps\(1\) infinite"', lambda m: f'style="animation:c{m.group(1)} {total}s steps({len(lines[int(m.group(1))])}) infinite"', svg)
open("typing.svg", "w", encoding="utf-8").write(svg)

# ---------- HostDeck card ----------
W, H = 1280, 300
t, tw = path("HOSTDECK", (700, 75), 92, 0, 0, spacing=6, measure=True)
t, _ = path("HOSTDECK", (700, 75), 92, 60, 130, spacing=6)
s1, _ = path("SELF-HOSTED GAME SERVER MANAGER", (400, 100), 20, 62, 172, spacing=4)
s2, _ = path("ONE BINARY  /  WEB PANEL  /  20 GAMES  /  NO SUBSCRIPTION", (400, 100), 16, 62, 204, spacing=3)
tag, tgw = path("IN DEVELOPMENT", (600, 100), 15, 0, 0, spacing=3, measure=True)
px = W - 60 - tgw - 50
tag, _ = path("IN DEVELOPMENT", (600, 100), 15, px + 32, 77, spacing=3)
games = "MINECRAFT   FIVEM   REDM   CS2   RUST   PALWORLD   VALHEIM   ARK   7 DAYS TO DIE   PROJECT ZOMBOID   SATISFACTORY   ENSHROUDED   GMOD   TERRARIA   VELOCITY   FABRIC   FORGE   "
g, gw = path(games, (500, 100), 18, 0, 0, spacing=2, measure=True)
g1, _ = path(games, (500, 100), 18, 0, 266, spacing=2)
g2, _ = path(games, (500, 100), 18, gw + 2, 266, spacing=2)
card = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.mq{{animation:mq 40s linear infinite}}@keyframes mq{{to{{transform:translateX(-{gw+2:.1f}px)}}}}
.dot{{animation:p 1.6s ease-in-out infinite}}@keyframes p{{50%{{opacity:.2}}}}
.bar{{animation:sw 4s cubic-bezier(.7,0,.2,1) infinite}}@keyframes sw{{0%{{transform:scaleX(0)}}40%,70%{{transform:scaleX(1)}}100%{{transform:scaleX(1);opacity:0}}}}
</style>
<clipPath id="cl"><rect x="0" y="236" width="{W}" height="44"/></clipPath>
<rect width="{W}" height="{H}" rx="8" fill="{BG}" stroke="#262626"/>
<path d="{t}" fill="{FG}"/>
<rect class="bar" x="62" y="146" width="{tw:.1f}" height="3" fill="{FG}" style="transform-origin:62px 0"/>
<path d="{s1}" fill="{FG}"/>
<path d="{s2}" fill="{DIM}"/>
<rect x="{px:.1f}" y="56" width="{tgw+50:.1f}" height="30" rx="15" fill="none" stroke="{FG}" stroke-width="1.5"/>
<circle class="dot" cx="{px+17:.1f}" cy="71" r="4" fill="{FG}"/>
<path d="{tag}" fill="{FG}"/>
<line x1="0" y1="236" x2="{W}" y2="236" stroke="#262626"/>
<g clip-path="url(#cl)"><g class="mq"><path d="{g1}" fill="{DIM}"/><path d="{g2}" fill="{DIM}"/></g></g>
</svg>'''
open("hostdeck.svg", "w", encoding="utf-8").write(card)
print("ok", len(svg), len(card))
