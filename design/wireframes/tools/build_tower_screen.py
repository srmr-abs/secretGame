#!/usr/bin/env python3
"""Generate the Stage 3 "Tower Build vs Defend" gameplay mockup.

Re-uses the sprite / gradient vocabulary of 4-screen-03-vanishing-bridge.svg
(read only) so both Stage 3 variants share one visual format: 640x360 canvas,
dark top HUD bar, cartoon trees/bushes/rocks, pB / pR player sprites, dirt
trails and rounded name tags.

    python3 -I design/wireframes/tools/build_tower_screen.py
"""
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "finalGameFlowchart"
SRC = ROOT / "4-screen-03-vanishing-bridge.svg"
OUT = ROOT / "4-screen-03a-tower-build-vs-defend.svg"

FONT = "DejaVu Sans, Arial, sans-serif"

# --------------------------------------------------------------------------
# 1. borrow shared defs from the Vanishing Bridge screen
# --------------------------------------------------------------------------
src = SRC.read_text(encoding="utf-8")
defs = src[src.index("<defs>") + 6: src.index('<linearGradient id="gGorge"')]
blocks = re.split(r'\n(?= ?<(?:g|linearGradient|radialGradient|pattern) id=)', defs)
KEEP = ("gHud", "gGold", "gGold2", "gVig", "gGlow", "gTrunk", "gBlue", "gRed",
        "pGrass", "gGrass", "gSand", "pSand", "gTimer",
        "tree", "pine", "bush", "rock", "mush", "flower", "pB", "pR", "iWeb", "iShield", "iJelly", "gJelly")
shared = []
for b in blocks:
    m = re.match(r'\s*<\w+ id="(\w+)"', b)
    if m and m.group(1) in KEEP:
        shared.append(b.strip())
if len(shared) != len(KEEP):
    raise SystemExit("missing shared defs: %d/%d" % (len(shared), len(KEEP)))
# gPlank lives after gGorge in the source
plank = re.search(r'<linearGradient id="gPlank".*?</linearGradient>', src, re.S).group(0)
shared.append(plank)

# --------------------------------------------------------------------------
# 2. new defs for this screen
# --------------------------------------------------------------------------
new_defs = r'''
<linearGradient id="gTimer2" gradientUnits="userSpaceOnUse" x1="266" y1="0" x2="378" y2="0"><stop offset="0" stop-color="#ffe45c"/><stop offset=".55" stop-color="#ff9a2e"/><stop offset="1" stop-color="#e0483b"/></linearGradient>
<radialGradient id="gArena" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#9ae07a"/><stop offset=".75" stop-color="#6cbd52"/><stop offset="1" stop-color="#58a843"/></radialGradient>
<radialGradient id="gPadB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#bfe0ff" stop-opacity=".95"/><stop offset=".7" stop-color="#7fb8ff" stop-opacity=".55"/><stop offset="1" stop-color="#5a9bff" stop-opacity="0"/></radialGradient>
<radialGradient id="gPadR" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd0c8" stop-opacity=".9"/><stop offset=".7" stop-color="#ff8f80" stop-opacity=".5"/><stop offset="1" stop-color="#e0483b" stop-opacity="0"/></radialGradient>
<radialGradient id="gStn" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#e6e6de"/><stop offset="1" stop-color="#8d8d86"/></radialGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6b062"/><stop offset="1" stop-color="#b67e3a"/></linearGradient>
<linearGradient id="gRock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4d4cb"/><stop offset="1" stop-color="#9d9d94"/></linearGradient>

<!-- one throwable stone (centred) -->
<g id="stn"><ellipse cx=".6" cy="2.6" rx="4" ry="1.4" fill="#000" opacity=".28"/><path d="M-4,1.5 Q-4.6,-3 -.5,-3.8 Q4.4,-3.6 4.2,1 Q2,3.2 -1.5,3Z" fill="url(#gStn)" stroke="#5a5a54" stroke-width=".9"/><ellipse cx="-1.3" cy="-1.5" rx="1.5" ry=".9" fill="#fff" opacity=".7"/></g>

<!-- tower piece: wooden block with blue builder band (origin = ground centre) -->
<g id="blk"><ellipse cx="1" cy="1" rx="10.5" ry="2.8" fill="#000" opacity=".28"/>
 <rect x="-9" y="-10" width="18" height="11" rx="2" fill="url(#gWood)" stroke="#6a4018" stroke-width="1.1"/>
 <rect x="-8" y="-9" width="16" height="2.6" rx="1" fill="#fff" opacity=".28"/>
 <path d="M-3,-6 V0 M3,-6 V0" stroke="#8a5a32" stroke-width=".6" opacity=".6"/>
 <rect x="-9" y="-5" width="18" height="2.4" fill="#3b7de0" stroke="#173670" stroke-width=".6"/></g>

<!-- stone station: open crate heaped with stones (origin = ground centre) -->
<g id="crate"><ellipse cx="1" cy="2" rx="15" ry="3.6" fill="#000" opacity=".3"/>
 <rect x="-13" y="-10" width="26" height="12" rx="2" fill="#a8702f" stroke="#4a2c14" stroke-width="1.2"/>
 <path d="M-13,-5 H13 M-13,-1 H13" stroke="#6a4018" stroke-width=".7" opacity=".7"/>
 <rect x="-13" y="-10" width="26" height="2.6" fill="#e0483b" stroke="#70201a" stroke-width=".6"/>
 <circle cx="-7" cy="-12" r="4.2" fill="url(#gStn)" stroke="#5a5a54" stroke-width=".9"/>
 <circle cx="0" cy="-14" r="4.6" fill="url(#gStn)" stroke="#5a5a54" stroke-width=".9"/>
 <circle cx="7" cy="-12" r="4.2" fill="url(#gStn)" stroke="#5a5a54" stroke-width=".9"/>
 <circle cx="-1.6" cy="-15.6" r="1.3" fill="#fff" opacity=".7"/></g>

<g id="lock"><rect x="-4" y="-1" width="8" height="6.5" rx="1.5" fill="url(#gGold2)" stroke="#8a5a10" stroke-width=".9"/><path d="M-2.4,-1 V-3 Q0,-6.2 2.4,-3 V-1" fill="none" stroke="#8a5a10" stroke-width="1.2"/><circle cx="0" cy="2.2" r=".9" fill="#8a5a10"/></g>
'''

parts = []
add = parts.append


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def chip(cx, cy, text, fill="gBlue", stroke="#fff", fs=6.4, h=10, tc="#fff"):
    w = len(text) * fs * 0.66 + 10
    return (f'<g><rect x="{f(cx - w/2)}" y="{f(cy - h/2)}" width="{f(w)}" height="{h}" rx="{h/2}" fill="url(#{fill})" '
            f'stroke="{stroke}" stroke-width="1"/><text x="{f(cx)}" y="{f(cy + fs*0.36)}" font-size="{fs}" fill="{tc}" '
            f'text-anchor="middle" font-family="{FONT}" font-weight="700">{text}</text></g>')


def dark_pill(x, y, text, color, fs=7.2, stroke="#ffd84a", anchor="start", extra=0):
    w = len(text) * fs * 0.64 + 12 + extra
    return (f'<g><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="14" rx="7" fill="#1e1a15" stroke="{stroke}" '
            f'stroke-opacity=".7" stroke-width="1"/><text x="{f(x + 6 + extra)}" y="{f(y + 10)}" font-size="{fs}" fill="{color}" '
            f'font-family="{FONT}" font-weight="700">{text}</text></g>'), w


def act_bubble(x, y, text, side="below"):
    """Interaction hint: [ACT] + verb.  side='below' -> bubble hangs under (x,y)
    with its tail pointing up at the actor; side='right' -> bubble sits to the
    right of (x,y) with its tail pointing left."""
    w = 28
    if side == "below":
        x0, y0 = x - w / 2, y + 5
        tail = f'<path d="M{f(x-3)},{f(y0+1)} l3,-6 l3,6Z" fill="#33302a" stroke="#ffd84a" stroke-width="1" stroke-linejoin="round"/>'
    else:
        x0, y0 = x + 6, y - 7.5
        tail = f'<path d="M{f(x0+1)},{f(y0+4)} l-6,3.5 l6,3.5Z" fill="#33302a" stroke="#ffd84a" stroke-width="1" stroke-linejoin="round"/>'
    return (f'<g><rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="15" rx="7.5" fill="#33302a" stroke="#ffd84a" stroke-width="1.3"/>{tail}'
            f'<rect x="{f(x0+3)}" y="{f(y0+2.5)}" width="22" height="10" rx="3" fill="url(#gGold2)" stroke="#8a5a10" stroke-width=".8"/>'
            f'<text x="{f(x0+14)}" y="{f(y0+10)}" font-size="6.8" fill="#4a2c08" text-anchor="middle" font-family="{FONT}" font-weight="700">ACT</text>'
            f'</g>'), w


def player(kind, x, y, name, hp=None, carry=False, scale=.74):
    """kind 'B' or 'R'.  (x,y) = ground contact point."""
    out = [f'<use xlink:href="#p{kind}" transform="translate({x},{y}) scale({scale})"/>']
    th = 34 * scale
    top = y - th
    if carry:
        out.append(f'<use xlink:href="#blk" transform="translate({x},{f(top+3)}) scale(.78)"/>')
        top -= 9
    fill = "gBlue" if kind == "B" else "gRed"
    w = len(name) * 4.6 + 9
    ty = top - 12
    out.append(f'<rect x="{f(x - w/2)}" y="{f(ty)}" width="{f(w)}" height="10" rx="5" fill="url(#{fill})" stroke="#fff" stroke-width="1"/>'
               f'<text x="{x}" y="{f(ty+7.4)}" font-size="6.4" fill="#fff" text-anchor="middle" font-family="{FONT}" font-weight="700">{name}</text>')
    return "".join(out)


# --------------------------------------------------------------------------
# geometry
# --------------------------------------------------------------------------
CX, CY = 320, 198            # centre of arena / construction circle
ARX, ARY = 296, 150          # outer rim of the oval
IRX, IRY = 290, 144          # playable grass
RRX, RRY = 230, 120          # ring road
PADS = {"T": (320, 72), "B": (320, 322), "L": (90, 198), "R": (550, 198)}
STNS = {"N": (370, 106), "S": (270, 290), "W": (208, 198), "E": (432, 198)}

# --------------------------------------------------------------------------
# 3. ground
# --------------------------------------------------------------------------
add('<rect width="640" height="360" fill="url(#gGrass)"/><rect width="640" height="360" fill="url(#pGrass)"/>')
add('<rect width="640" height="360" fill="#14502a" opacity=".28"/>')
# rim (dark ground edge, wooden fence, inner grass)
add(f'<ellipse cx="{CX}" cy="{CY+3}" rx="{ARX+4}" ry="{ARY+4}" fill="#0c2a14" opacity=".35"/>')
add(f'<ellipse cx="{CX}" cy="{CY}" rx="{ARX}" ry="{ARY}" fill="#8a6034" stroke="#4a2c14" stroke-width="3"/>')
add(f'<ellipse cx="{CX}" cy="{CY}" rx="{IRX}" ry="{IRY}" fill="url(#gArena)" stroke="#5a3a1c" stroke-width="1.5"/>')
add(f'<ellipse cx="{CX}" cy="{CY}" rx="{IRX}" ry="{IRY}" fill="url(#pGrass)"/>')
# mowed stripes
for k in range(1, 7, 2):
    add(f'<ellipse cx="{CX}" cy="{CY}" rx="{IRX - k*36}" ry="{IRY - k*18}" fill="#fff" opacity=".045"/>')
add(f'<ellipse cx="{CX}" cy="{CY}" rx="{IRX-4}" ry="{IRY-4}" fill="none" stroke="#b6ee8f" stroke-width="2" opacity=".7"/>')
# fence posts
posts = []
for i in range(0, 360, 8):
    a = math.radians(i)
    px, py = CX + (ARX + 1) * math.cos(a), CY + (ARY + 1) * math.sin(a)
    posts.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="2.1" fill="#c98f4a" stroke="#4a2c14" stroke-width=".9"/>')
add("<g id=\"fence-posts\">" + "".join(posts) + "</g>")

# --------------------------------------------------------------------------
# 4. paths: ring road + 4 spokes (centre -> station -> pad)
# --------------------------------------------------------------------------
def trail(shape):
    return (f'<g fill="none">'
            f'{shape.format(w=24, c="#6e5230", o=".55")}{shape.format(w=21, c="#9c7a48", o="1")}'
            f'{shape.format(w=17, c="#cda86c", o="1")}'
            f'{shape.format(w=8, c="#dcc08a", o=".8").replace("/>", " stroke-dasharray=" + chr(34) + "3 10" + chr(34) + "/>")}</g>')


ring = f'<ellipse cx="{CX}" cy="{CY}" rx="{RRX}" ry="{RRY}" stroke="{{c}}" stroke-width="{{w}}" opacity="{{o}}"/>'
v_spoke = f'<path d="M{CX},{PADS["T"][1]} V{PADS["B"][1]}" stroke="{{c}}" stroke-width="{{w}}" opacity="{{o}}"/>'
h_spoke = f'<path d="M{PADS["L"][0]},{CY} H{PADS["R"][0]}" stroke="{{c}}" stroke-width="{{w}}" opacity="{{o}}"/>'
add('<g id="walking-paths">' + trail(ring) + trail(v_spoke) + trail(h_spoke) + "</g>")

# --------------------------------------------------------------------------
# 5. scenery inside the arena (cover to dodge behind) and outside
# --------------------------------------------------------------------------
add('<g id="outside-scenery">')
for sprite, x, y in [("pine", 22, 130), ("tree", 14, 262), ("pine", 618, 138), ("tree", 626, 262),
                     ("tree", 214, 52), ("pine", 428, 52), ("tree", 160, 346), ("pine", 478, 348),
                     ("bush", 200, 336), ("bush", 436, 338), ("bush", 40, 100), ("bush", 604, 96),
                     ("rock", 44, 296), ("rock", 600, 292), ("mush", 140, 330), ("mush", 520, 336)]:
    add(f'<use xlink:href="#{sprite}" x="{x}" y="{y}"/>')
add("</g>")
add('<g id="arena-cover">')
for sprite, x, y in [("rock", 192, 138), ("bush", 212, 112), ("bush", 472, 118), ("rock", 502, 142),
                     ("bush", 436, 262), ("rock", 494, 262), ("bush", 228, 276), ("rock", 236, 246),
                     ("rock", 120, 150), ("bush", 126, 244), ("bush", 520, 158)]:
    add(f'<use xlink:href="#{sprite}" x="{x}" y="{y}"/>')
add('<g color="#ff8fb0"><use xlink:href="#flower" x="148" y="176"/><use xlink:href="#flower" x="472" y="236"/></g>')
add('<g color="#fff"><use xlink:href="#flower" x="272" y="296"/><use xlink:href="#flower" x="388" y="102"/><use xlink:href="#flower" x="76" y="236"/></g>')
add('<g color="#ffd84a"><use xlink:href="#flower" x="560" y="150"/><use xlink:href="#flower" x="170" y="120"/><use xlink:href="#flower" x="410" y="296"/></g>')
add('<use xlink:href="#mush" x="290" y="168"/><use xlink:href="#mush" x="372" y="232"/>')
add("</g>")

# --------------------------------------------------------------------------
# 6. tower-piece pickup areas (blue)
# --------------------------------------------------------------------------
# pieces are scattered around each pickup area (x, y, rotation) - no piles
SCATTER = {
    "T": [(313, 84, -6), (356, 68, 14), (284, 98, -22)],
    "B": [(327, 322, 8), (240, 318, 16), (360, 298, -18)],
    "L": [(84, 202, -8), (60, 230, 24), (128, 170, -14)],
    "R": [(557, 202, 6), (522, 168, 14), (582, 232, -22)],
}
add('<g id="piece-pickups">')
for key, (x, y) in PADS.items():
    add(f'<circle cx="{x}" cy="{y}" r="29" fill="url(#gPadB)"/>')
    add(f'<circle cx="{x}" cy="{y+1.5}" r="19" fill="#0a2a44" opacity=".25"/>')
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="#dcc08a" stroke="#6e5230" stroke-width="1.6"/>')
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="url(#pSand)"/>')
    add(f'<circle cx="{x}" cy="{y}" r="16" fill="#bfe0ff" opacity=".35"/>')
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="none" stroke="#3b7de0" stroke-width="2.4" stroke-dasharray="5 3"/>')
    for px, py, rot in SCATTER[key]:
        if math.hypot(px - x, py - y) > 20:   # outside the pad disc: mark its own pickup spot
            add(f'<circle cx="{px}" cy="{py-3}" r="13" fill="url(#gPadB)"/><circle cx="{px}" cy="{py-3}" r="11" fill="none" stroke="#3b7de0" stroke-width="1.4" stroke-dasharray="3 2.5"/>')
        add(f'<g transform="translate({px},{py}) rotate({rot})"><use xlink:href="#blk" transform="scale(.92)"/></g>')
# labels
add("</g>")

# --------------------------------------------------------------------------
# 7. stone stations (red)
# --------------------------------------------------------------------------
add('<g id="stone-stations">')
for key, (x, y) in STNS.items():
    add(f'<circle cx="{x}" cy="{y}" r="22" fill="url(#gPadR)"/>')
    add(f'<circle cx="{x}" cy="{y+1.5}" r="16" fill="#3a1408" opacity=".25"/>')
    add(f'<circle cx="{x}" cy="{y}" r="16" fill="#c9a66e" stroke="#6e5230" stroke-width="1.5"/>')
    add(f'<circle cx="{x}" cy="{y}" r="16" fill="url(#pSand)"/>')
    add(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#e0483b" stroke-width="2.2" stroke-dasharray="5 3"/>')
    add(f'<use xlink:href="#crate" x="{x}" y="{y+8}"/>')
add("</g>")

# --------------------------------------------------------------------------
# 8. central construction circle + tower (top-down stepped tower)
# --------------------------------------------------------------------------
add('<g id="construction-zone">')
add(f'<circle cx="{CX}" cy="{CY}" r="82" fill="#fff" fill-opacity=".07"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="82" fill="none" stroke="#0e0c09" stroke-width="4.6" opacity=".28"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="82" fill="none" stroke="#fff" stroke-width="2.6" stroke-dasharray="7 5"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="54" fill="#e0483b" fill-opacity=".08"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="54" fill="none" stroke="#fff" stroke-width="4.4" opacity=".6"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="54" fill="none" stroke="#e0483b" stroke-width="2.6" stroke-dasharray="7 5"/>')
add(f'<circle cx="{CX}" cy="{CY+2}" r="41" fill="#0a2a44" opacity=".3"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="40" fill="#e4cc94" stroke="#6e5230" stroke-width="2"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="40" fill="url(#pSand)"/>')
add(f'<circle cx="{CX}" cy="{CY}" r="36.5" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="2 3" opacity=".8"/>')
# progress ring: 6 segments, 4 built
R = 45
for k in range(6):
    a0 = math.radians(-90 + k * 60 + 5)
    a1 = math.radians(-90 + (k + 1) * 60 - 5)
    x0, y0 = CX + R * math.cos(a0), CY + R * math.sin(a0)
    x1, y1 = CX + R * math.cos(a1), CY + R * math.sin(a1)
    d = f"M{f(x0)},{f(y0)} A{R},{R} 0 0 1 {f(x1)},{f(y1)}"
    add(f'<path d="{d}" fill="none" stroke="#0e0c09" stroke-width="6.5" opacity=".7" stroke-linecap="round"/>')
    if k < 4:
        add(f'<path d="{d}" fill="none" stroke="url(#gBlue)" stroke-width="4.2" stroke-linecap="round"/>')
        add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width=".9" opacity=".5" stroke-linecap="round"/>')
    else:
        add(f'<path d="{d}" fill="none" stroke="#5a9bff" stroke-width="1.2" stroke-dasharray="2 3" opacity=".8"/>')
# stepped tower layers, biggest first
sizes = [50, 43, 36, 29, 22, 15]
for i, s in enumerate(sizes):
    built = i < 4
    lift = i * 2.6
    cy = CY + 2 - lift
    x0, y0 = CX - s / 2, cy - s / 2
    if built:
        stone = i < 2
        top = "url(#gRock)" if stone else "url(#gWood)"
        edge = "#5a5a54" if stone else "#6a4018"
        side = "#7d7d76" if stone else "#8a5a2a"
        add(f'<rect x="{f(x0+2)}" y="{f(y0+3)}" width="{s}" height="{s}" rx="5" fill="#000" opacity=".25"/>')
        add(f'<rect x="{f(x0)}" y="{f(y0+3)}" width="{s}" height="{s}" rx="5" fill="{side}" stroke="{edge}" stroke-width="1.1"/>')
        add(f'<rect x="{f(x0)}" y="{f(y0)}" width="{s}" height="{s}" rx="5" fill="{top}" stroke="{edge}" stroke-width="1.1"/>')
        # mortar / plank lines
        if stone:
            add(f'<path d="M{f(x0+4)},{f(CY+2-lift-s/6)} h{s-8} M{f(x0+4)},{f(CY+2-lift+s/6)} h{s-8} M{f(CX-s/6)},{f(y0+3)} v{f(s/3-1)}" stroke="{edge}" stroke-width=".8" opacity=".55" fill="none"/>')
        else:
            add(f'<path d="M{f(x0+4)},{f(CY+2-lift-s/5)} h{s-8} M{f(x0+4)},{f(CY+2-lift+s/5)} h{s-8}" stroke="{edge}" stroke-width=".8" opacity=".55" fill="none"/>')
        add(f'<rect x="{f(x0+2)}" y="{f(y0+1.5)}" width="{s-4}" height="2.4" rx="1" fill="#fff" opacity=".3"/>')
    else:
        add(f'<rect x="{f(x0)}" y="{f(y0)}" width="{s}" height="{s}" rx="5" fill="#3b7de0" fill-opacity=".14" stroke="#5a9bff" stroke-width="1.4" stroke-dasharray="3 2.5"/>')
        add(f'<text x="{CX}" y="{f(cy+2.6)}" font-size="{7 if s>18 else 6}" fill="#3b7de0" fill-opacity=".9" text-anchor="middle" font-family="{FONT}" font-weight="700">{i+1}</text>')
# exposed (top built) piece marker: red target ticks on layer 4
t4 = CY + 2 - 3 * 2.6
add(f'<rect x="{f(CX-17.5)}" y="{f(t4-17.5)}" width="35" height="35" rx="7" fill="none" stroke="#e0483b" stroke-width="1.3" stroke-dasharray="3 3"/>')
# protected base pieces: padlocks
add(f'<use xlink:href="#lock" transform="translate({CX+22},{CY+17}) scale(.9)"/>')
add(f'<use xlink:href="#lock" transform="translate({CX-22},{CY+17}) scale(.9)"/>')
# progress label straddling ring bottom
# no-throw badge
for bx, by in [(CX + 58, CY - 58), (CX - 58, CY + 58)]:
    add(f'<g><circle cx="{f(bx)}" cy="{f(by)}" r="8.2" fill="#33302a" stroke="#e0483b" stroke-width="1.8"/><use xlink:href="#stn" transform="translate({f(bx)},{f(by)}) scale(.9)"/>'
        f'<path d="M{f(bx-5.4)},{f(by+5.4)} L{f(bx+5.4)},{f(by-5.4)}" stroke="#e0483b" stroke-width="2" stroke-linecap="round"/></g>')
add("</g>")

# --------------------------------------------------------------------------
# 9. gameplay events on the field (drawn before characters)
# --------------------------------------------------------------------------
add('<g id="field-effects">')
# --- Kiran (red) aims at Ravi (blue): range ring, cone, dashed aim line, reticle
kx, ky = 456, 164          # Kiran body centre
rx_, ry_ = 514, 228        # Ravi body centre (target)
dx, dy = rx_ - kx, ry_ - ky
dist = math.hypot(dx, dy)
ux, uy = dx / dist, dy / dist
RANGE = 100
ang = math.degrees(math.atan2(dy, dx))
a1, a2 = math.radians(ang - 9), math.radians(ang + 9)
add(f'<path d="M{kx},{ky+4} L{f(kx+RANGE*math.cos(a1))},{f(ky+4+RANGE*math.sin(a1))} A{RANGE},{RANGE} 0 0 1 {f(kx+RANGE*math.cos(a2))},{f(ky+4+RANGE*math.sin(a2))}Z" fill="#ffe45c" fill-opacity=".22"/>')
ex, ey = kx + ux * (dist - 7), ky + 4 + uy * (dist - 7)
add(f'<path d="M{kx},{ky+4} L{f(ex)},{f(ey)}" stroke="#fff" stroke-width="2" stroke-dasharray="5 4" stroke-linecap="round"/>')
add(f'<path d="M{f(ex)},{f(ey)} l{f(-ux*8 - uy*5)},{f(-uy*8 + ux*5)} M{f(ex)},{f(ey)} l{f(-ux*8 + uy*5)},{f(-uy*8 - ux*5)}" stroke="#fff" stroke-width="2" stroke-linecap="round"/>')
add(f'<circle cx="{rx_}" cy="{ry_}" r="9.5" fill="none" stroke="#ff5a4a" stroke-width="1.8"/><path d="M{rx_-13},{ry_} h7 M{rx_+6},{ry_} h7 M{rx_},{ry_-13} v7 M{rx_},{ry_+6} v7" stroke="#ff5a4a" stroke-width="1.8" stroke-linecap="round"/>')
# --- Zoya (red) just threw at Meera (blue): stone in flight + cooldown ring
add('<g><circle cx="190" cy="246" r="1.6" fill="#fff" opacity=".35"/><circle cx="195" cy="244" r="2" fill="#fff" opacity=".55"/>'
    '<path d="M201,243 L181,249" stroke="#fff" stroke-width="1.4" stroke-dasharray="2 3" opacity=".8"/>'
    '<use xlink:href="#stn" transform="translate(175,251) scale(1.1)"/></g>')
add('<g transform="translate(204,251)"><ellipse rx="13" ry="5" fill="none" stroke="#000" stroke-width="2.2" opacity=".35"/>'
    '<path d="M-13,0 A13,5 0 0 1 13,0" fill="none" stroke="#ffe45c" stroke-width="2.2" stroke-linecap="round"/></g>')
# --- Meera hit: dropped piece beside her
add('<g><circle cx="160" cy="270" r="14" fill="#3b7de0" fill-opacity=".18" stroke="#5a9bff" stroke-width="1.6" stroke-dasharray="3 2.5"/>'
    '<g transform="translate(160,274) rotate(-14)"><use xlink:href="#blk" transform="scale(.95)"/></g></g>')

# --- tower hit: topmost unprotected piece knocked off
add('<path d="M333,176 Q392,200 392,246" fill="none" stroke="#fff" stroke-width="1.8" stroke-dasharray="4 3" opacity=".95" stroke-linecap="round"/>'
    '<path d="M392,254 l-4,-8 l8,0Z" fill="#fff"/>')
add('<g><circle cx="392" cy="276" r="14" fill="#3b7de0" fill-opacity=".18" stroke="#5a9bff" stroke-width="1.6" stroke-dasharray="3 2.5"/>'
    '<g transform="translate(392,280) rotate(18)"><use xlink:href="#blk" transform="scale(.95)"/></g></g>')
add('<g transform="translate(336,176)"><path d="M0,-9 L2.4,-3 L9,-3.6 L4,1 L6.4,7.4 L0,3.6 L-6.4,7.4 L-4,1 L-9,-3.6 L-2.4,-3Z" fill="#ffe45c" stroke="#e08a10" stroke-width="1.1" stroke-linejoin="round"/></g>')

# --- powers placed on the field (both teams can use all three)
# blue WEB on the red players' approach (NE of the tower)
add('<g id="power-web"><ellipse cx="402" cy="164" rx="22" ry="13" fill="#3b7de0" fill-opacity=".18" stroke="#3b7de0" stroke-width="1.6" stroke-dasharray="4 3"/>'
    '<ellipse cx="402" cy="164" rx="18" ry="10.5" fill="#fff" opacity=".22"/>'
    '<g transform="translate(402,164) scale(1.9,1.1)"><use xlink:href="#iWeb" stroke="#fff" stroke-width=".9"/></g></g>')
# red STICKY TRAP on the builders' west path
add('<g id="power-trap"><ellipse cx="152" cy="199" rx="20" ry="11" fill="#e0483b" fill-opacity=".16" stroke="#e0483b" stroke-width="1.6" stroke-dasharray="4 3"/>'
    '<g transform="translate(152,199) scale(1.15)"><use xlink:href="#iJelly"/></g>'
    '<circle cx="134" cy="203" r="2" fill="#7fe05a" stroke="#2a7a1c" stroke-width=".7"/><circle cx="171" cy="196" r="1.7" fill="#7fe05a" stroke="#2a7a1c" stroke-width=".7"/></g>')

# --- Asha's delivery route (dashed arrow toward the circle)
add('<path d="M256,152 Q276,152 292,164" fill="none" stroke="#fff" stroke-width="1.8" stroke-dasharray="4 3" stroke-linecap="round"/>'
    '<path d="M296,170 l-8,-2.5 l5,-6Z" fill="#fff"/>')
add("</g>")

# --------------------------------------------------------------------------
# 10. characters (sorted by y for correct overlap)
# --------------------------------------------------------------------------
chars = [
    (122, "R", 404, 122, "Dev", None, False),
    (150, "B", 240, 152, "Asha", 3, True),
    (176, "R", 456, 176, "Kiran", None, False),
    (250, "R", 204, 250, "Zoya", None, False),
    (240, "B", 514, 240, "Ravi", 3, False),
    (242, "B", 146, 242, "Meera", 2, False),
]
add('<g id="players">')
for _, kind, x, y, name, hp, carry in sorted(chars):
    add(player(kind, x, y, name, None, carry))
# SHIELD around Ravi (blocks the incoming stone)
add('<g id="power-shield"><ellipse cx="514" cy="219" rx="20" ry="34" fill="#8fc4ff" opacity=".24"/><ellipse cx="514" cy="219" rx="20" ry="34" fill="none" stroke="#fff" stroke-width="1.6" opacity=".95"/>'
    '<path d="M499,200 Q494,215 497,230" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".9"/></g>')
# stones carried (floating pips by the shoulder)
add('<use xlink:href="#stn" transform="translate(470,152) scale(.9)"/><use xlink:href="#stn" transform="translate(470,162) scale(.9)"/>')   # Kiran 2/2
add('<use xlink:href="#stn" transform="translate(194,236) scale(.9)"/>')                                                                        # Zoya 1/2
add('<use xlink:href="#stn" transform="translate(419,109) scale(.9)"/>')                                                                        # Dev 1/2
# Meera hit burst
add('<g transform="translate(160,222) scale(.8)"><path d="M0,-10 L3,-4 L10,-5 L5,0 L8,7 L0,3.5 L-8,7 L-5,0 L-10,-5 L-3,-4Z" fill="#ffe45c" stroke="#e08a10" stroke-width="1.1" stroke-linejoin="round"/></g>')
# ACT hints
b, _w = act_bubble(514, 242, "PICK UP")
add(b)
b, _w = act_bubble(414, 112, "GRAB STONES", "right")
add(b)
add("</g>")

# --------------------------------------------------------------------------
# 11. HUD
# --------------------------------------------------------------------------
add('<rect width="640" height="360" fill="url(#gVig)"/>')
add('<rect x="0" y="0" width="640" height="34" fill="url(#gHud)" opacity=".94"/><rect x="0" y="34" width="640" height="2" fill="#000" opacity=".25"/>')
# left: tower icon + segmented progress
add('<circle cx="30" cy="22" r="21" fill="#1e1a15" stroke="#000" stroke-opacity=".4"/><circle cx="30" cy="22" r="19" fill="none" stroke="#3b7de0" stroke-width="4"/>')
add('<g transform="translate(30,29)"><rect x="-10" y="-6" width="20" height="7" rx="1.5" fill="#9d9d94" stroke="#3a3a36" stroke-width=".9"/><rect x="-8" y="-12" width="16" height="6.5" rx="1.5" fill="#d9a05a" stroke="#6a4018" stroke-width=".9"/><rect x="-6" y="-17.5" width="12" height="6" rx="1.5" fill="#d9a05a" stroke="#6a4018" stroke-width=".9"/><rect x="-4" y="-22" width="8" height="5" rx="1.2" fill="none" stroke="#8fc4ff" stroke-width=".9" stroke-dasharray="1.6 1.2"/></g>')
add(f'<text x="64" y="12" font-size="8" fill="#8fc4ff" font-family="{FONT}" font-weight="700">BLUE TOWER</text>')
add('<rect x="62" y="15" width="172" height="13" rx="6.5" fill="#0e0c09" stroke="#000"/>')
for k in range(6):
    sx = 66 + k * 27.6
    if k < 4:
        add(f'<rect x="{f(sx)}" y="17.5" width="24.6" height="8" rx="3" fill="url(#gBlue)" stroke="#fff" stroke-width=".6" stroke-opacity=".6"/>')
    else:
        add(f'<rect x="{f(sx)}" y="17.5" width="24.6" height="8" rx="3" fill="none" stroke="#5a9bff" stroke-width="1" stroke-dasharray="2.5 2"/>')
add(f'<text x="242" y="25.5" font-size="9.5" fill="#fff" font-family="{FONT}" font-weight="700">4/6</text>')
# centre: timer
add('<rect x="266" y="3" width="112" height="28" rx="14" fill="#0e0c09" stroke="url(#gTimer2)" stroke-width="2.6"/>')
add('<g transform="translate(282,17)" fill="none" stroke="#ffe45c" stroke-width="1.7" stroke-linecap="round"><circle r="6.2"/><path d="M0,-3.4 V0 L2.6,1.8"/><path d="M-2,-8.2 h4" stroke-width="1.6"/></g>')
add(f'<text x="326" y="23.5" font-size="16" fill="#fff" text-anchor="middle" font-family="{FONT}" font-weight="700">1:48</text>')
add('<rect x="296" y="26" width="68" height="2.4" rx="1.2" fill="#000" opacity=".6"/><rect x="296" y="26" width="40.8" height="2.4" rx="1.2" fill="url(#gTimer2)"/>')
# right: red defense status
add('<circle cx="404" cy="17" r="0" fill="none"/>')
add(f'<text x="396" y="12" font-size="8" fill="#ff9a8c" font-family="{FONT}" font-weight="700">RED DEFENSE</text>')
add('<rect x="394" y="15" width="124" height="13" rx="6.5" fill="#0e0c09" stroke="#000"/>')
add('<use xlink:href="#stn" transform="translate(405,21.6) scale(1.05)"/>')
add(f'<text x="413" y="24.6" font-size="7.6" fill="#fff" font-family="{FONT}" font-weight="700">4</text>')
add('<path d="M459,17.5 v8" stroke="#fff" stroke-opacity=".3"/>')
add('<g transform="translate(468,21.6)" fill="none" stroke="#ff7a68" stroke-width="1.3"><circle r="3.6"/><circle r="1" fill="#ff7a68"/><path d="M-5.4,0 h2.6 M2.8,0 h2.6 M0,-5.4 v2.6 M0,2.8 v2.6"/></g>')
add(f'<text x="475" y="24.6" font-size="7.6" fill="#fff" font-family="{FONT}" font-weight="700">7</text>')
add(f'<text x="632" y="25" font-size="10.5" fill="#fff" text-anchor="end" font-family="{FONT}" font-weight="700">STAGE 3/7</text>')

# top-left / top-right chips under the bar
add(chip(41, 52, "COLLECT PIECES", "gBlue", fs=6.6, h=12))
add(f'<g><rect x="80" y="46" width="12" height="12" rx="3" fill="url(#gGold2)" stroke="#8a5a10" stroke-width=".8"/><use xlink:href="#blk" transform="translate(86,56) scale(.5)"/></g>')
rw = 10
add(chip(578, 51, "DEFEND THE TOWER", "gRed", fs=6.6, h=12))
add(f'<g><rect x="620" y="45" width="12" height="12" rx="3" fill="url(#gGold2)" stroke="#8a5a10" stroke-width=".8"/><use xlink:href="#stn" transform="translate(626,51.5) scale(.9)"/></g>')

# bottom panels: what you hold + the three powers (both teams get the same set)
def power_slot(x, y, icon):
    g = (f'<rect x="{x}" y="{y}" width="21" height="21" rx="5" fill="#40382c" stroke="#ffd84a" stroke-width="1.4"/>')
    cx, cy = x + 10.5, y + 10.5
    if icon == "web":
        g += f'<g transform="translate({cx},{cy}) scale(.85)"><use xlink:href="#iWeb" stroke="#fff" stroke-width="1.2"/></g>'
    elif icon == "shield":
        g += f'<g transform="translate({cx},{cy}) scale(.85)"><use xlink:href="#iShield"/></g>'
    else:
        g += f'<g transform="translate({cx},{cy}) scale(.8)"><use xlink:href="#iJelly"/></g>'
    return g

def panel(x, stroke, hold):
    out = [f'<rect x="{x}" y="321" width="104" height="36" rx="6" fill="#1e1a15" fill-opacity=".92" stroke="{stroke}" stroke-width="1.4"/>']
    if hold == "piece":
        out.append(f'<rect x="{x+5}" y="328" width="21" height="21" rx="5" fill="#3b7de0" fill-opacity=".18" stroke="#5a9bff" stroke-width="1.2" stroke-dasharray="3 2"/>'
                   f'<use xlink:href="#blk" transform="translate({x+15.5},{349-5}) scale(.85)"/>')
    else:
        out.append(f'<rect x="{x+5}" y="328" width="21" height="21" rx="5" fill="#e0483b" fill-opacity=".15" stroke="#ff7a68" stroke-width="1.2" stroke-dasharray="3 2"/>'
                   f'<use xlink:href="#stn" transform="translate({x+11.5},{338.5}) scale(.95)"/><use xlink:href="#stn" transform="translate({x+20},{338.5}) scale(.95)"/>')
    out.append(f'<path d="M{x+29.5},330 v17" stroke="#fff" stroke-opacity=".25"/>')
    return out

def build_panel(x, stroke, hold):
    out = panel(x, stroke, hold)
    for k, ic in enumerate(["web", "shield", "trap"]):
        out.append(power_slot(x + 33 + k * 23, 328, ic))
    return "".join(out)

add(build_panel(4, "#3b7de0", "piece"))
add(build_panel(532, "#e0483b", "stones"))

# --------------------------------------------------------------------------
# 12. assemble
# --------------------------------------------------------------------------
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="640" height="360" viewBox="0 0 640 360">\n'
    '<title>Stage 3 - Tower Build vs Defend (blue builders vs red defenders)</title>\n'
    '<desc>Top-down oval arena. Blue team carries tower pieces from four pickup pads (top, bottom, left, right) to the central '
    'construction circle; red team grabs up to two stones from four stations (N, S, E, W) and throws them to knock pieces off. '
    'Defenders cannot throw from inside the construction circle. 3:00 match; tower complete = Blue wins.</desc>\n\n'
    '<defs>\n' + "\n".join(shared) + "\n" + new_defs + '\n</defs>\n' + "\n".join(parts) + "\n</svg>\n"
)
OUT.write_text(svg, encoding="utf-8")
print("wrote", OUT, len(svg), "bytes")
