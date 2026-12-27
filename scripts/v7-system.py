#!/usr/bin/env python3
"""Generate the drawing of the section "how VORNAC v7 works" on /vornac-v7
and /en/vornac-v7.

Writes the Nunjucks partial src/_includes/partials/v7-system.njk:

    python3 scripts/v7-system.py

The drawing shows the way VORNAC v7 works, as Arthur described it on
2026-12-27: a multi-model system; depending on the task at hand in an
attack, the work goes to the agent built for it. It shows the principle and
nothing more (version B of the concept, Arthur 2026-12-27: "B bitte"): the
agents carry no names, and neither their number nor which agent takes which
step is a statement about the system. Do not name the agents and do not tie
a step of the list to one agent without a list from VORNAC.

One scene in isometry, night on ink, drawn the way the range of the hero
(scripts/v7-range.py), the office plan of the ABS hero (scripts/abs-plan.py)
and the scene of the USP band (scripts/usp-scene.py) are drawn:

  the device   VORNAC hardware in front: light metal, our V on the lid. The
               tasks leave it as a fan of lines.
  the agents   six dark units in a row, each with a lamp on top
  the target   a group of blocks on a plate of its own, behind the agents
  the rail     the guardrails: a frame around the whole field, a curtain of
               light standing on it. No line crosses it.

The page sets data-active on the stage around the drawing to the key of the
open step (partials/v7-system-script.njk) and vornac-v7.css lights the
parts that belong to it. Every element carries the keys of the steps it is
lit in as classes on-<key>:

  1  capture the target   the target is outlined, a ring runs around it
  2  derive the plan      the fan from the device to the agents, the lamps
  3  attack               the lines from the agents to the target
  4  prove the finding    three marks on the blocks of the target
  5  chain the findings   the marks joined to one path
  6  adapt the plan       a line back from the target to the device, then
                          the fan again
  7  guardrails           the rail and its curtain

The device is hardware of VORNAC, so it carries the V of the logo with its
cut on the lid, in the perspective of the lid (CLAUDE.md, "Marke im
Markup"). The agents are not hardware and carry no V. Labels in both
languages are in the header of the partial (see HEADER below). Run again
after changing the geometry; never edit the SVG in the partial by hand. No
dependencies beyond the Python standard library.

Coordinates as in v7-range.py: a runs away from the device (up and to the
right on screen), b runs across (down and to the right), z up.
"""
import math
import pathlib
import sys

C = math.cos(math.radians(30))
S = 24.0          # px per unit
ZS = 0.95         # vertical scale

OUT = sys.argv[1] if len(sys.argv) > 1 else str(
    pathlib.Path(__file__).resolve().parent.parent / "src" / "_includes" / "partials" / "v7-system.njk")


def proj(x, y, z=0.0):
    return ((x - y) * C * S, (x + y) * 0.5 * S - z * S * ZS)


def fp(a, b, z=0.0):
    """A point of the field: a away from the device, b across."""
    return proj(b, -a, z)


def pt(p):
    return "%.1f,%.1f" % p


def poly(pts, cls, extra=""):
    return '<polygon class="%s"%s points="%s"/>' % (cls, extra, " ".join(pt(p) for p in pts))


def line(pts, cls, style=""):
    return '<path class="%s"%s pathLength="1" d="M%s"/>' % (
        cls, ' style="%s"' % style if style else "", " L".join(pt(p) for p in pts))


def rest(pts):
    """The same line at rest: dashed, so without pathLength (the dashes are px)."""
    return '<path class="v7w-rest" d="M%s"/>' % " L".join(pt(p) for p in pts)


def on(*keys):
    return " ".join("on-%s" % k for k in keys)


ext = []          # points that have to be inside the viewBox

# ------------------------------------------------------------ the V mark
# The V of the logo with its cut (logo-vornac-white.svg, logo-vornac-black.svg),
# as in scripts/v7-range.py. Every V has a gradient of its own under its own id.
V_PATH = "M0 0h50.1l67 126L187.09 0h49L114.06 207.74z"
V_CUT = ('x1="339.35" x2="339.35" y1="894.62" y2="1102.62" '
         'gradientTransform="matrix(.48429 -.87489 1.06616 .90262 -1217.88 -510.577)" gradientUnits="userSpaceOnUse"')
V_PTS = [(0, 0), (50.1, 0), (117.1, 126), (187.09, 0), (236.09, 0), (114.06, 207.74)]
KV = 0.5 / C      # a mark lying on a top face along its diagonals: squashed by 0.5 / cos 30


def v_stops(colour, mid):
    return "".join('<stop offset="%s" stop-color="%s"%s/>' % (o, colour, a) for o, a in
                   (("0", ""), (".26", ""), (".52", ""), (".7", ' stop-opacity="%s"' % mid), (".88", ' stop-opacity="0"'), (".88", ""), ("1", "")))


def v_fit(hw, hh, margin=0.8):
    """Largest V on a top face (half width hw, half height hh of the rhombus)."""
    best = (0.0, 0.0)
    for i in range(-40, 41):
        d = hh * i / 100.0
        lo, hi = 0.0, 4 * hw
        for _ in range(40):
            w = (lo + hi) / 2
            s = w / 236.09
            ok = all(abs((u - 118.05) * s) / hw + abs((v - 103.87) * s * KV + d) / hh <= margin for u, v in V_PTS)
            lo, hi = (w, hi) if ok else (lo, w)
        if lo > best[0] + 1e-6:
            best = (lo, d)
    return best


# ------------------------------------------------------------ solids
def solid(a0, a1, b0, b1, z0, z1, cls, style=""):
    """A box: the face towards the device (l), the face to the right (r),
    the top (p) and the lit edge along the two front edges of the top (e)."""
    top = [fp(a0, b0, z1), fp(a1, b0, z1), fp(a1, b1, z1), fp(a0, b1, z1)]
    left = [fp(a0, b0, z0), fp(a0, b1, z0), fp(a0, b1, z1), fp(a0, b0, z1)]
    right = [fp(a0, b1, z0), fp(a1, b1, z0), fp(a1, b1, z1), fp(a0, b1, z1)]
    edge = [fp(a0, b0, z1), fp(a0, b1, z1), fp(a1, b1, z1)]
    ext.extend(top + left + right)
    return ('<g class="%s"%s>' % (cls, ' style="%s"' % style if style else "")
            + poly(left, "l") + poly(right, "r") + poly(top, "p")
            + '<polyline class="e" points="%s"/>' % " ".join(pt(p) for p in edge) + "</g>")


def tile(a0, a1, b0, b1, z, cls, style=""):
    """A flat piece lying on a face."""
    return poly([fp(a0, b0, z), fp(a1, b0, z), fp(a1, b1, z), fp(a0, b1, z)], cls,
                ' style="%s"' % style if style else "")


# ------------------------------------------------------------ the layout
MID = 7.0                                   # the axis of the field, across

# the device, as in the hero
DB0, DB1 = MID - 1.8, MID + 1.8
DA0, DA1 = -5.3, -1.7
DZ = 0.8

# six agents in a shallow arc: the outer ones a little nearer to the device
N = 6
AG = 1.5                                    # footprint of an agent
AGZ = 2.0                                   # its height
AGENTS = []
for i in range(N):
    b = MID + (i - (N - 1) / 2) * 2.3
    a = 2.9 + 0.9 * (1 - ((i - (N - 1) / 2) / ((N - 1) / 2)) ** 2)
    AGENTS.append((a, b))

# the target: a plate of its own with five blocks, the tall ones behind
TA0, TA1, TB0, TB1 = 8.6, 14.6, 2.6, 11.4
TZ = 0.18
BLOCKS = {                                  # a0, a1, b0, b1, height
    "b1": (12.0, 13.9, 3.9, 6.3, 2.9),
    "b2": (12.0, 13.9, 7.1, 10.0, 3.8),
    "f1": (9.3, 11.0, 3.3, 5.3, 1.5),
    "f2": (9.3, 11.0, 5.9, 7.9, 2.3),
    "f3": (9.3, 11.0, 8.5, 10.6, 1.1),
}
ENTRY = [TB0 + 0.6 + i * (TB1 - TB0 - 1.2) / (N - 1) for i in range(N)]   # where the attacks arrive

# the rail around the field and the plate everything stands on
RA0, RA1, RB0, RB1 = -7.2, 16.0, -0.7, 15.3
PM = 0.55                                   # the plate reaches beyond the rail
PA0, PA1, PB0, PB1 = RA0 - PM, RA1 + PM, RB0 - PM, RB1 + PM
PZ = 0.26
RAIL_H = 1.45

parts = []
grads = []

# ------------------------------------------------------------ the ground
grid = []
for a in range(-14, 26, 2):
    grid.append("M%s L%s" % (pt(fp(a, -8)), pt(fp(a, 22))))
for b in range(-8, 23, 2):
    grid.append("M%s L%s" % (pt(fp(-14, b)), pt(fp(24, b))))
parts.append('<path class="v7w-grid" mask="url(#v7wFade)" d="%s"/>' % " ".join(grid))

plate_t = [fp(PA0, PB0), fp(PA1, PB0), fp(PA1, PB1), fp(PA0, PB1)]
plate_l = [fp(PA0, PB0, -PZ), fp(PA0, PB1, -PZ), fp(PA0, PB1), fp(PA0, PB0)]
plate_r = [fp(PA0, PB1, -PZ), fp(PA1, PB1, -PZ), fp(PA1, PB1), fp(PA0, PB1)]
sh = [(x + 10, y + 22) for x, y in [fp(PA0, PB0, -PZ), fp(PA1, PB0, -PZ), fp(PA1, PB1, -PZ), fp(PA0, PB1, -PZ)]]
parts.append('<g filter="url(#v7wBlur)">%s</g>' % poly(sh, "v7w-shadow"))
parts.append('<g class="v7w-plate">%s%s%s<polyline class="e" points="%s"/></g>' % (
    poly(plate_l, "l"), poly(plate_r, "r"), poly(plate_t, "p"),
    " ".join(pt(p) for p in (plate_t[0], plate_t[3], plate_t[2]))))
ext.extend(plate_t + plate_l + plate_r)


# ------------------------------------------------------------ the rail
def pane(p, q, gid):
    """A curtain of light standing on the edge from p to q (field points)."""
    p0, p1 = fp(*p), fp(*q)
    t0, t1 = fp(p[0], p[1], RAIL_H), fp(q[0], q[1], RAIL_H)
    ux, uy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(ux, uy)
    nx, ny = uy / ln, -ux / ln
    if ny > 0:
        nx, ny = -nx, -ny
    d = RAIL_H * S * ZS * abs(ny)
    grads.append('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f">'
                 '<stop offset="0" stop-color="#ffa317" stop-opacity=".5"/><stop offset="1" stop-color="#ffa317" stop-opacity="0"/></linearGradient>'
                 % (gid, p0[0], p0[1], p0[0] + nx * d, p0[1] + ny * d))
    ext.extend([t0, t1])
    return '<polygon fill="url(#%s)" points="%s"/>' % (gid, " ".join(pt(x) for x in (p0, p1, t1, t0)))


corner = {"left": (RA0, RB0), "top": (RA1, RB0), "right": (RA1, RB1), "bottom": (RA0, RB1)}
# the two sides behind the field stand before everything else is drawn
parts.append('<g class="v7w-curtain %s">%s%s</g>' % (
    on(7), pane(corner["left"], corner["top"], "v7wR0"), pane(corner["top"], corner["right"], "v7wR1")))
ring = [fp(*corner[k]) for k in ("left", "top", "right", "bottom")]
parts.append('<polygon class="v7w-rail-rest" points="%s"/>' % " ".join(pt(p) for p in ring))
parts.append('<path class="v7w-rail %s" pathLength="1" d="M%s Z"/>' % (on(7), " L".join(pt(p) for p in ring)))

# ------------------------------------------------------------ the lines on the floor
hub = (DA1, MID)                             # where the tasks leave the device
floor = []
for i, (a, b) in enumerate(AGENTS):
    d = 0.09 * i
    front, back = (a - AG / 2, b), (a + AG / 2, b)
    entry = (TA0, ENTRY[i])
    floor.append(rest([fp(*hub), fp(*front)]))
    floor.append(rest([fp(*back), fp(*entry)]))
    # 2, 3, 4, 6, 7: the task goes to the agent
    floor.append(line([fp(*hub), fp(*front)], "v7w-fan " + on(2, 3, 4, 6, 7), "--d:%.2fs" % d))
    # 3, 4, 7: the agent works on the target
    floor.append(line([fp(*back), fp(*entry)], "v7w-hit " + on(3, 4, 7), "--d:%.2fs" % (0.1 + d)))
# 6: what was found comes back to the device, around the row of agents
LOOP_B = 14.2
loop = [(11.6, TB1), (11.6, LOOP_B), ((DA0 + DA1) / 2, LOOP_B), ((DA0 + DA1) / 2, DB1)]
floor.append(rest([fp(*p) for p in loop]))
floor.append(line([fp(*p) for p in loop], "v7w-loop " + on(6)))
parts.append('<g class="v7w-floor">%s</g>' % "".join(floor))

# ------------------------------------------------------------ the target
target = []
# 1: a ring runs around the target, it is being captured
tc = fp((TA0 + TA1) / 2, (TB0 + TB1) / 2)
target.append('<ellipse class="v7w-scan %s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (
    on(1), tc[0], tc[1], 5.9 * 1.2247 * S, 5.9 * 0.7071 * S))
target.append(solid(TA0, TA1, TB0, TB1, 0, TZ, "v7w-tplate"))
# where the attacks arrive: a notch on the edge of the plate for every line
for i, b in enumerate(ENTRY):
    target.append(tile(TA0 + 0.08, TA0 + 0.36, b - 0.24, b + 0.24, TZ + 0.01, "v7w-entry " + on(3, 4, 7), "--d:%.2fs" % (0.75 + 0.09 * i)))
MARK = {"f1": 0, "f2": 1, "b2": 2}           # the blocks a finding is proven on, in the order of the path
tops = {}
for key in ("b1", "b2", "f1", "f2", "f3"):
    a0, a1, b0, b1, h = BLOCKS[key]
    target.append(solid(a0, a1, b0, b1, TZ, TZ + h, "v7w-block " + on(1)))
    tops[key] = ((a0 + a1) / 2, (b0 + b1) / 2, TZ + h)
    if key in MARK:
        ca, cb, z = tops[key]
        target.append(tile(ca - 0.5, ca + 0.5, cb - 0.5, cb + 0.5, z + 0.01, "v7w-mark " + on(4, 5, 6), "--d:%.2fs" % (0.25 + 0.3 * MARK[key])))
parts.append('<g class="v7w-target">%s</g>' % "".join(target))
# 5: the findings joined to one path, drawn over the blocks
chain = [fp(*tops[k]) for k in sorted(MARK, key=MARK.get)]
parts.append(line(chain, "v7w-chain-glow " + on(5, 6)))
parts.append(line(chain, "v7w-chain " + on(5, 6)))
for k in MARK:
    p = fp(*tops[k])
    parts.append('<circle class="v7w-node %s" style="--d:%.2fs" cx="%.1f" cy="%.1f" r="4.2"/>' % (on(5, 6), 0.3 * MARK[k], p[0], p[1]))

# ------------------------------------------------------------ the agents
for i, (a, b) in enumerate(AGENTS):
    d = 0.55 + 0.09 * i                      # the lamp comes on when the line arrives
    a0, a1, b0, b1 = a - AG / 2, a + AG / 2, b - AG / 2, b + AG / 2
    base = fp(a, b)
    parts.append('<ellipse class="v7w-aglow %s" style="--d:%.2fs" filter="url(#v7wSoft)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (
        on(2, 3, 4, 6, 7), d, base[0], base[1], 1.3 * 1.2247 * S, 1.3 * 0.7071 * S))
    parts.append(solid(a0, a1, b0, b1, 0, AGZ, "v7w-agent " + on(2, 3, 4, 6, 7), "--d:%.2fs" % d))
    parts.append(tile(a - 0.36, a + 0.36, b - 0.36, b + 0.36, AGZ + 0.01, "v7w-lamp " + on(2, 3, 4, 6, 7), "--d:%.2fs" % d))

# ------------------------------------------------------------ the device
x0, x1, y0, y1 = DB0, DB1, -DA1, -DA0
d_top = [proj(x0, y0, DZ), proj(x1, y0, DZ), proj(x1, y1, DZ), proj(x0, y1, DZ)]
d_left = [proj(x0, y1, 0), proj(x1, y1, 0), proj(x1, y1, DZ), proj(x0, y1, DZ)]
d_right = [proj(x1, y0, 0), proj(x1, y1, 0), proj(x1, y1, DZ), proj(x1, y0, DZ)]
d_edge = [proj(x0, y1, DZ), proj(x1, y1, DZ), proj(x1, y0, DZ)]
d_base = [proj(x0, y0, 0), proj(x1, y0, 0), proj(x1, y1, 0), proj(x0, y1, 0)]
cx, cy = proj((x0 + x1) / 2, (y0 + y1) / 2, DZ)
vw, vd = v_fit((x1 - x0) * C * S, (y1 - y0) * 0.5 * S)
vs = vw / 236.09
mark = ('<g class="v7w-v" transform="translate(%.1f,%.1f) scale(%.5f,%.5f) translate(-118.05,-103.87)">'
        '<linearGradient id="v7wV" %s>%s</linearGradient><path fill="url(#v7wV)" d="%s"/></g>'
        % (cx, cy + vd, vs, vs * KV, V_CUT, v_stops("#0E1116", ".2"), V_PATH))
led = proj(x0 + 0.5 * (x1 - x0), y1, 0.5 * DZ)
hx, hy = proj((x0 + x1) / 2, (y0 + y1) / 2, 0)
parts.append('<ellipse class="v7w-halo" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#v7wHalo)"/>' % (hx, hy, 150, 86))
parts.append('<g filter="url(#v7wSoft)">%s</g>' % poly([(x + 5, y + 10) for x, y in d_base], "v7w-shade"))
parts.append(
    '<g class="v7w-device">' + poly(d_left, "l") + poly(d_right, "r") + poly(d_top, "p")
    + '<polyline class="e" points="%s"/>' % " ".join(pt(p) for p in d_edge)
    + '<circle class="v7w-led-glow" cx="%.1f" cy="%.1f" r="9" filter="url(#v7wSoft)"/>' % led
    + '<circle class="v7w-led" cx="%.1f" cy="%.1f" r="2.9"/>' % led
    + mark + "</g>")
ext.extend(d_top + d_left + d_right)

# the two sides of the rail in front of the field stand before everything
parts.append('<g class="v7w-curtain %s">%s%s</g>' % (
    on(7), pane(corner["left"], corner["bottom"], "v7wR2"), pane(corner["bottom"], corner["right"], "v7wR3")))

# ------------------------------------------------------------ the labels
tags = []
a_at = fp(AGENTS[0][0], AGENTS[0][1] - AG / 2 - 0.9, AGZ * 0.55)
tags.append('<text class="v7w-tag v7w-tag--agents" text-anchor="end" x="%.1f" y="%.1f">{{ W.agents }}</text>' % a_at)
# The name of the target stands outside the field like the other two names,
# beside the top of the tallest block and above the curtain of the rail.
# Inside the field there is no free place for it: behind the plate the
# longer English word ran into the line of the rail, and to the right of
# the plate the ring of step 1, the loop of step 6 and the rail leave less
# room than the word needs at the size it has on a phone.
_a0, _a1, _b0, _b1, _h = BLOCKS["b2"]
t_at = fp(_a1, _b1, TZ + _h)
t_at = (t_at[0] + 12, t_at[1] - 2)
tags.append('<text class="v7w-tag v7w-tag--target" text-anchor="start" x="%.1f" y="%.1f">{{ W.target }}</text>' % t_at)
r_at = fp(7.4, RB1 + 1.0)
tags.append('<text class="v7w-tag v7w-tag--rail %s" text-anchor="start" x="%.1f" y="%.1f">{{ W.rail }}</text>' % (on(7), r_at[0], r_at[1] + 8))
ext.append((r_at[0] + 150, r_at[1] + 14))
ext.append((a_at[0] - 96, a_at[1]))
parts.append('<g class="v7w-tags">%s</g>' % "".join(tags))

# ------------------------------------------------------------- assemble
minx = min(p[0] for p in ext) - 14
maxx = max(p[0] for p in ext) + 14
miny = min(p[1] for p in ext) - 16
maxy = max(p[1] for p in ext) + 30
W, H = maxx - minx, maxy - miny
mx, my = fp((PA0 + PA1) / 2, (PB0 + PB1) / 2)

defs = """<defs>
      <filter id="v7wBlur" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="12"/></filter>
      <filter id="v7wSoft" x="-40%%" y="-40%%" width="180%%" height="180%%"><feGaussianBlur stdDeviation="5"/></filter>
      %s
      <radialGradient id="v7wHalo" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#ffa317" stop-opacity=".34"/><stop offset=".5" stop-color="#ffa317" stop-opacity=".1"/><stop offset="1" stop-color="#ffa317" stop-opacity="0"/></radialGradient>
      <radialGradient id="v7wFadeG" cx="50%%" cy="50%%" r="50%%"><stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
      <mask id="v7wFade" maskUnits="userSpaceOnUse" x="%.0f" y="%.0f" width="%.0f" height="%.0f"><ellipse cx="%.0f" cy="%.0f" rx="%.0f" ry="%.0f" fill="url(#v7wFadeG)"/></mask>
    </defs>""" % ("\n      ".join(grads), minx - 200, miny - 200, W + 400, H + 400, mx, my, W * 0.6, H * 0.72)

svg = ('<svg class="v7w-svg" viewBox="%.0f %.0f %.0f %.0f" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n    %s\n    %s\n  </svg>'
       % (minx, miny, W, H, defs, "\n    ".join(parts)))

HEADER = r"""{# How VORNAC v7 works, as a drawing: the device of VORNAC in front, a
   row of agents without names, the target behind them, and the guardrails
   as a frame of light around the whole field. The drawing shows the
   principle (a task goes to the agent built for it); the number of agents
   and which agent takes which step say nothing about the system.

   GENERATED FILE: python3 scripts/v7-system.py writes it. Change the
   drawing in that script, not here. Labels in both languages are in the
   SYSTEM dictionary below (and in the script's HEADER).

   The stage around the figure carries data-active, the key of the open
   step (partials/v7-system-script.njk sets it from the list); vornac-v7.css
   lights the parts from it. Without JavaScript the stage keeps
   data-active="1". The SVG is aria-hidden: the figure carries the
   description, and every step is text in the list beside it. #}
{% set SYSTEM = {
  de: {
    figure: "Schema der Arbeitsweise von VORNAC v7: Vom Gerät von VORNAC gehen die Aufgaben an eine Reihe von Agenten, die Agenten arbeiten am Zielsystem, und um das ganze Feld liegen die Leitplanken als Rahmen.",
    agents: "Agenten",
    target: "Ziel",
    rail: "Leitplanken"
  },
  en: {
    figure: "Diagram of how VORNAC v7 works: the tasks go from the VORNAC device to a row of agents, the agents work on the target system, and the guardrails form a frame around the whole field.",
    agents: "Agents",
    target: "Target",
    rail: "Guardrails"
  }
} %}
{% set W = SYSTEM[locale] or SYSTEM.en %}
<figure class="v7w" role="img" aria-label="{{ W.figure }}" data-no-crosslink data-no-wordmark>
  """

FOOTER = """
</figure>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HEADER + svg + FOOTER)

print("viewBox", round(minx), round(miny), round(W), round(H))
print("agents", N, "bytes", len(HEADER + svg + FOOTER))
# On a phone the page widens the drawing so the plate alone fills the column
# (vornac-v7.css, .v7w-svg at 768px):
left = min(p[0] for p in plate_t) - 6
right = max(p[0] for p in plate_t) + 6
k = W / (right - left)
print("phone: width %.1f%%  margin-left %.1f%%" % (100 * k, -100 * (left - minx) / (right - left)))
