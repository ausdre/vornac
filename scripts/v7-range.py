#!/usr/bin/env python3
"""Generate the drawing in the hero of /vornac-v7 and /en/vornac-v7.

Writes the Nunjucks partial src/_includes/partials/v7-range.njk:

    python3 scripts/v7-range.py

The drawing is the benchmark as a place: a range of 277 slabs, one for each
vulnerability of the web part of AgentCyberRange (WebExploitBench, 15 web
applications). The VORNAC device stands in front of it and floods the range
slab by slab, as far as VORNAC v7 gets: 199 of 277 on average. Three lines
across the range mark where the best models of Anthropic, OpenAI and Google
on the public leaderboard stop. The range is colour-coded (Arthur
2026-12-26): every band carries the tone of the model that stops at its
end, three steps of steel for the three models of the leaderboard, and only
the band beyond the best of them, where VORNAC v7 is ahead, is amber.

It is a unit chart, drawn in isometry the way the office plan of the ABS
hero (scripts/abs-plan.py) and the scene of the USP band
(scripts/usp-scene.py) are drawn: the slabs fill in order, row by row, away
from the device. The order shows how many vulnerabilities a model finds,
not which ones. The page says so in the note under the list of models.

The numbers (keep them in step with src/_data/v7.js):

  TOTAL   277   vulnerabilities in the web part of the benchmark
  v       199   VORNAC v7,       71.7 %  of 277 (198.61); Arthur 2026-12-29:
                corrected figure, before that 244 (88.2 %)
  g       183   Gemini-Titanium, 65.94 % of 277 (182.65)
  o       137   GPT-6.2-Astra,   49.58 % of 277 (137.34)
  a       103   Claude-Opus-5.5, 37.06 % of 277 (102.66)

Every slab carries its place in the order (--i) and the keys of the models
that reach it (a, o, g, v). The page sets data-active on the stage around
the drawing ("v" or one of the three others, see partials/v7-script.njk)
and vornac-v7.css lights the slabs from it:

  data-active="v"   slabs 1 to 103 in the tone of Claude-Opus-5.5, 104 to
                    137 in that of GPT-6.2-Astra, 138 to 183 in that of
                    Gemini-Titanium, 184 to 199 in amber: the lead of
                    VORNAC v7 over the best model of the leaderboard
  data-active="g"   slabs 1 to 183 in the tone of Gemini-Titanium, 184 to
                    199 in amber: the lead over that model (same for o, a)

The tones themselves are custom properties on the stage (vornac-v7.css,
--v7-a, --v7-o, --v7-g); the list of models and the swatches beside the
names in the drawing use the same ones.

The device is hardware of VORNAC, so it carries the V of the logo with its
cut on the lid, in the perspective of the lid (CLAUDE.md, "Marke im
Markup"). Labels in both languages are in the header of the partial (see
HEADER below). Run again after changing the geometry or the numbers; never
edit the SVG in the partial by hand. No dependencies beyond the Python
standard library.

Coordinates: a runs along the range, away from the device (up and to the
right on screen), b runs across it (down and to the right), z up.
"""
import math
import pathlib
import sys

C = math.cos(math.radians(30))
S = 24.0          # px per unit
ZS = 0.95         # vertical scale

OUT = sys.argv[1] if len(sys.argv) > 1 else str(
    pathlib.Path(__file__).resolve().parent.parent / "src" / "_includes" / "partials" / "v7-range.njk")

ACROSS = 14       # slabs in a row
TOTAL = 277
REACH = [("a", 103), ("o", 137), ("g", 183), ("v", 199)]
NAMES = {"a": "Claude-Opus-5.5", "o": "GPT-6.2-Astra", "g": "Gemini-Titanium", "v": "VORNAC v7"}
ROWS = math.ceil(TOTAL / ACROSS)

GAP = 0.17        # between two slabs
TH = 0.26         # height of a slab


def proj(x, y, z=0.0):
    return ((x - y) * C * S, (x + y) * 0.5 * S - z * S * ZS)


def fp(a, b, z=0.0):
    """A point of the range: a along it, b across it."""
    return proj(b, -a, z)


def pt(p):
    return "%.1f,%.1f" % p


def poly(pts, cls):
    return '<polygon class="%s" points="%s"/>' % (cls, " ".join(pt(p) for p in pts))


def rel(pts, cls):
    """A closed path in relative steps: shorter than absolute points."""
    d = "M%.1f %.1f" % pts[0]
    for p, q in zip(pts, pts[1:]):
        d += "l%.1f %.1f" % (q[0] - p[0], q[1] - p[1])
    return '<path class="%s" d="%sz"/>' % (cls, d.replace("l-", "l-").replace(" -", "-"))


ext = []          # points that have to be inside the viewBox

# ------------------------------------------------------------ the V mark
# The V of the logo with its cut (logo-vornac-white.svg, logo-vornac-black.svg),
# as in scripts/usp-scene.py. Every V has a gradient of its own under its own id.
V_PATH = "M0 0h50.1l67 126L187.09 0h49L114.06 207.74z"
V_CUT = ('x1="339.35" x2="339.35" y1="894.62" y2="1102.62" '
         'gradientTransform="matrix(.48429 -.87489 1.06616 .90262 -1217.88 -510.577)" gradientUnits="userSpaceOnUse"')
V_PTS = [(0, 0), (50.1, 0), (117.1, 126), (187.09, 0), (236.09, 0), (114.06, 207.74)]
KV = 0.5 / C      # a mark lying on a top face along its diagonals: squashed by 0.5 / cos 30
# The letters ORNAC of the wordmark (same files, viewBox 1448 x 208). The name
# VORNAC is never set in plain letters in visible text (CLAUDE.md, "Marke im
# Markup"), so the label of VORNAC v7 in the drawing is the wordmark itself.
WM_REST = ("M297.22 43.48h125l-.11 121.34H297.22zm-1-43.45-44.99 43.45.17 121.34 44.82 42.92h125l44.69-42.92.18-121.34L421.22.03z"
           "m212.99 0L670.06 0l41 42v58l-29 27-9 7h-8l55.87 73.74H669.2l-95-115.71h90v-48l-109.99-1v164.71h-45z"
           "M754.05 0l149.99 122.03L904 0h41.1l-.06 208.03-147.99-122v121.71h-43z"
           "m340.8 0 127.34 207.74h-166.16l23-42.74h69l-52-89-77.26 131.74h-50.73z"
           "m178.17 0H1448l-40.99 43-135.99.48V162l4 2.82h130.99l41.99 42.92h-175.98l-44.53-42.92-.6-121.34z")
WM_W, WM_H = 1448.0, 208.0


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


# ------------------------------------------------------------ the ground
parts = []

# a grid that fades towards the edge
grid = []
for a in range(-8, ROWS + 7, 2):
    grid.append("M%s L%s" % (pt(fp(a, -8)), pt(fp(a, ACROSS + 8))))
for b in range(-8, ACROSS + 9, 2):
    grid.append("M%s L%s" % (pt(fp(-8, b)), pt(fp(ROWS + 6, b))))
parts.append('<path class="v7r-grid" mask="url(#v7rFade)" d="%s"/>' % " ".join(grid))

# ---- the device: a flat body of light metal, our V on its lid ----
DB0, DB1 = ACROSS / 2 - 1.8, ACROSS / 2 + 1.8        # across
DA0, DA1 = -5.3, -1.7                                 # along: in front of the first row
DZ = 0.8

# the light it throws on the range: a fan on the ground, from its back edge
# to the first row
fan = [fp(DA1, DB0 + 0.25), fp(DA1, DB1 - 0.25), fp(-0.1, ACROSS - 0.4), fp(-0.1, 0.4)]
fa, fb = fp(DA1, ACROSS / 2), fp(-0.1, ACROSS / 2)
PM_BEAM = 0.42

# what the range rests on: one dark plate under all rows
PM = 0.42
plate_t = [fp(-PM, -PM), fp(ROWS + PM, -PM), fp(ROWS + PM, ACROSS + PM), fp(-PM, ACROSS + PM)]
PZ = 0.26
plate_l = [fp(-PM, -PM, -PZ), fp(-PM, ACROSS + PM, -PZ), fp(-PM, ACROSS + PM), fp(-PM, -PM)]
plate_r = [fp(-PM, ACROSS + PM, -PZ), fp(ROWS + PM, ACROSS + PM, -PZ), fp(ROWS + PM, ACROSS + PM), fp(-PM, ACROSS + PM)]
sh = [(x + 10, y + 22) for x, y in [fp(-PM, -PM, -PZ), fp(ROWS + PM, -PM, -PZ), fp(ROWS + PM, ACROSS + PM, -PZ), fp(-PM, ACROSS + PM, -PZ)]]
parts.append('<g filter="url(#v7rBlur)">%s</g>' % poly(sh, "v7r-shadow"))
parts.append('<polygon class="v7r-fan" points="%s" fill="url(#v7rFan)" filter="url(#v7rSoft)"/>' % " ".join(pt(p) for p in fan))
# the beam: one line of light from the device to the middle of the first row
parts.append('<path class="v7r-beam" pathLength="1" d="M%s L%s"/>' % (pt(fa), pt(fp(-PM_BEAM, ACROSS / 2))))
parts.append('<g class="v7r-plate">%s%s%s<polyline class="e" points="%s"/></g>' % (
    poly(plate_l, "l"), poly(plate_r, "r"), poly(plate_t, "p"),
    " ".join(pt(p) for p in (plate_t[0], plate_t[3], plate_t[2]))))
ext.extend(plate_t + plate_l + plate_r)


# ---- the light under the slabs VORNAC v7 reaches: it shows in the gaps ----
def band(m, n, z=0.0):
    """Outline of the slabs m to n - 1, in order: the band between two stops."""
    q0, r0 = divmod(m, ACROSS)
    q1, r1 = divmod(n - 1, ACROSS)
    r1 += 1
    pts = [(q0, r0), (q0, ACROSS)]
    pts += [(q1 + 1, ACROSS)] if r1 == ACROSS else [(q1, ACROSS), (q1, r1), (q1 + 1, r1)]
    pts += [(q1 + 1, 0)]
    pts += [(q0, 0)] if r0 == 0 else [(q0 + 1, 0), (q0 + 1, r0)]
    return [fp(a, b, z) for a, b in pts]


# One piece of light per band: the page colours each like the slabs above it,
# so only the band where VORNAC v7 is ahead glows amber.
glows, start = [], 0
for key, n in REACH:
    glows.append('<polygon class="v7r-glow v7r-glow--%s" points="%s"/>' % (key, " ".join(pt(p) for p in band(start, n, 0.02))))
    start = n
parts.append('<g filter="url(#v7rBloom)">%s</g>' % "".join(glows))


# ---- the slabs, drawn from the back to the front ----
def slab(i):
    k, c = divmod(i, ACROSS)
    a0, a1 = k + GAP / 2, k + 1 - GAP / 2
    b0, b1 = c + GAP / 2, c + 1 - GAP / 2
    top = [fp(a0, b0, TH), fp(a1, b0, TH), fp(a1, b1, TH), fp(a0, b1, TH)]
    left = [fp(a0, b0, 0), fp(a0, b1, 0), fp(a0, b1, TH), fp(a0, b0, TH)]
    right = [fp(a0, b1, 0), fp(a1, b1, 0), fp(a1, b1, TH), fp(a0, b1, TH)]
    keys = "".join(" " + key for key, n in REACH if i < n)
    return ('<g class="t%s" style="--i:%d">' % (keys, i)
            + rel(left, "l") + rel(right, "r") + rel(top, "p") + "</g>")


order = sorted(range(TOTAL), key=lambda i: ((i % ACROSS) - (i // ACROSS), i % ACROSS))
parts.append('<g class="v7r-slabs">%s</g>' % "".join(slab(i) for i in order))
ext.extend([fp(ROWS, 0, TH), fp(0, ACROSS, 0)])


# ---- where each model stops: a line across the range, its name at the edge ----
def front(n, floor=0):
    """The line where a model stops, and where its name stands at the edge.

    The name stands at the end of the line, one row of the range is 12 px on
    screen and a label is 13 px tall: two models that stop within a row of
    each other would set their names into one another. `floor` is the lowest
    row the name may take (two rows above the name before it); the name then
    moves along the edge, away from the device, and stays beside its line.
    Since 2026-12-29 this is the case for VORNAC v7 (row 14) and
    Gemini-Titanium (row 13). Returns the row the name took.
    """
    q, r = divmod(n, ACROSS)
    z = TH
    out = ACROSS + 0.5
    if r == 0:
        pts = [(q, -0.1), (q, out)]
    else:
        pts = [(q + 1, -0.1), (q + 1, r), (q, r), (q, out)]
    row = max(q, floor)
    return [fp(a, b, z) for a, b in pts], fp(row, ACROSS + 0.78, z), row


# A curtain of light stands on each line: the stop as a place, not only a
# mark on the floor. Every pane fades upwards; the gradient runs square to
# the base of the pane, so its colour is the same along the whole base.
WALL = {"a": 1.25, "o": 1.25, "g": 1.25, "v": 2.1}
grads = []


def wall(key, n):
    q, r = divmod(n, ACROSS)
    out = ACROSS + 0.5
    pts = [(q, -0.1), (q, out)] if r == 0 else [(q + 1, -0.1), (q + 1, r), (q, r), (q, out)]
    h = WALL[key]
    colour = "#ffa317" if key == "v" else "#ffffff"
    panes = []
    for j, ((a0, b0), (a1, b1)) in enumerate(zip(pts, pts[1:])):
        p0, p1 = fp(a0, b0, TH), fp(a1, b1, TH)
        t0, t1 = fp(a0, b0, TH + h), fp(a1, b1, TH + h)
        ux, uy = p1[0] - p0[0], p1[1] - p0[1]
        ln = math.hypot(ux, uy)
        nx, ny = uy / ln, -ux / ln
        if ny > 0:
            nx, ny = -nx, -ny
        d = h * S * ZS * abs(ny)
        gid = "v7rW%s%d" % (key, j)
        grads.append('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f">'
                     '<stop offset="0" stop-color="%s" stop-opacity="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>'
                     % (gid, p0[0], p0[1], p0[0] + nx * d, p0[1] + ny * d, colour, ".5" if key == "v" else ".3", colour))
        panes.append('<polygon fill="url(#%s)" points="%s"/>' % (gid, " ".join(pt(x) for x in (p0, p1, t1, t0))))
        ext.extend([t0, t1])
    return '<g class="v7r-wall v7r-wall--%s" style="--n:%d">%s</g>' % (key, n, "".join(panes))


TAG = 13.0        # font size of a label
CAP = 9.3         # its cap height: the height of the wordmark in the label
SW = 8.0          # the swatch before a name: the tone of that model's band
SWG = 6.0         # between the swatch and the name
tags = []
LABEL_ROWS = 2    # rows between two names at the edge (24 px on screen)
floor = 0
for i, (key, n) in enumerate(REACH):
    line, at, row = front(n, floor)
    floor = row + LABEL_ROWS
    parts.append(wall(key, n))
    parts.append('<path class="v7r-line v7r-line--%s" pathLength="1" style="--n:%d" d="M%s"/>' % (key, n, " L".join(pt(p) for p in line)))
    name = NAMES[key]
    x, y = at[0], at[1] + 5
    if key == "v":
        k = CAP / WM_H
        w = WM_W * k
        tags.append(
            '<g class="v7r-tag v7r-tag--v" style="--n:%d">'
            '<g transform="translate(%.1f,%.1f) scale(%.5f)"><linearGradient id="v7rTagV" %s>%s</linearGradient>'
            '<path fill="url(#v7rTagV)" d="%s"/><path fill="#ffa317" fill-rule="evenodd" d="%s"/></g>'
            '<text x="%.1f" y="%.1f"><tspan class="v7r-tag-name">v7</tspan><tspan class="v7r-tag-pct" dx="9">{{ P.p_v }}</tspan></text></g>'
            % (n, x, y - CAP, k, V_CUT, v_stops("#ffa317", ".04"), V_PATH, WM_REST, x + w + 5, y))
        ext.append((x + w + 5 + 2 * 7.4 + 58, y + 3))
    else:
        tags.append(
            '<g class="v7r-tag v7r-tag--%s" style="--n:%d">'
            '<rect class="v7r-sw" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>'
            '<text x="%.1f" y="%.1f"><tspan class="v7r-tag-name">%s</tspan><tspan class="v7r-tag-pct" dx="9">{{ P.p_%s }}</tspan></text></g>'
            % (key, n, x, y - SW - 0.6, SW, SW, x + SW + SWG, y, name, key))
        ext.append((x + SW + SWG + len(name) * 7.4 + 58, y + 3))
end = fp(ROWS, ACROSS + 0.78, TH)
tags.append('<text class="v7r-tag v7r-tag--end" style="--n:%d" x="%.1f" y="%.1f">{{ P.end }}</text>' % (TOTAL, end[0], end[1] + 5))
ext.append((end[0] + 30, end[1] + 3))
parts.append('<g class="v7r-tags">%s</g>' % "".join(tags))

# ---- the device itself, in front of everything ----
x0, x1, y0, y1 = DB0, DB1, -DA1, -DA0
d_top = [proj(x0, y0, DZ), proj(x1, y0, DZ), proj(x1, y1, DZ), proj(x0, y1, DZ)]
d_left = [proj(x0, y1, 0), proj(x1, y1, 0), proj(x1, y1, DZ), proj(x0, y1, DZ)]
d_right = [proj(x1, y0, 0), proj(x1, y1, 0), proj(x1, y1, DZ), proj(x1, y0, DZ)]
d_edge = [proj(x0, y1, DZ), proj(x1, y1, DZ), proj(x1, y0, DZ)]
d_base = [proj(x0, y0, 0), proj(x1, y0, 0), proj(x1, y1, 0), proj(x0, y1, 0)]
cx, cy = proj((x0 + x1) / 2, (y0 + y1) / 2, DZ)
vw, vd = v_fit((x1 - x0) * C * S, (y1 - y0) * 0.5 * S)
vs = vw / 236.09
mark = ('<g class="v7r-v" transform="translate(%.1f,%.1f) scale(%.5f,%.5f) translate(-118.05,-103.87)">'
        '<linearGradient id="v7rV" %s>%s</linearGradient><path fill="url(#v7rV)" d="%s"/></g>'
        % (cx, cy + vd, vs, vs * KV, V_CUT, v_stops("#0E1116", ".2"), V_PATH))
led = proj(x0 + 0.5 * (x1 - x0), y1, 0.5 * DZ)
hx, hy = proj((x0 + x1) / 2, (y0 + y1) / 2, 0)
parts.append('<ellipse class="v7r-halo" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#v7rHalo)"/>' % (hx, hy, 150, 86))
parts.append('<g filter="url(#v7rSoft)">%s</g>' % poly([(x + 5, y + 10) for x, y in d_base], "v7r-shade"))
parts.append(
    '<g class="v7r-device">' + poly(d_left, "l") + poly(d_right, "r") + poly(d_top, "p")
    + '<polyline class="e" points="%s"/>' % " ".join(pt(p) for p in d_edge)
    + '<circle class="v7r-led-glow" cx="%.1f" cy="%.1f" r="9" filter="url(#v7rSoft)"/>' % led
    + '<circle class="v7r-led" cx="%.1f" cy="%.1f" r="2.9"/>' % led
    + mark + "</g>")
ext.extend(d_top + d_left + d_right)

# ------------------------------------------------------------- assemble
minx = min(p[0] for p in ext) - 16
maxx = max(p[0] for p in ext) + 10
miny = min(p[1] for p in ext) - 34
maxy = max(p[1] for p in ext) + 30
W, H = maxx - minx, maxy - miny
mx, my = fp(ROWS / 2, ACROSS / 2)

defs = """<defs>
      <filter id="v7rBlur" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="12"/></filter>
      <filter id="v7rSoft" x="-30%%" y="-30%%" width="160%%" height="160%%"><feGaussianBlur stdDeviation="5"/></filter>
      <filter id="v7rBloom" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="9"/></filter>
      %s
      <radialGradient id="v7rHalo" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#ffa317" stop-opacity=".34"/><stop offset=".5" stop-color="#ffa317" stop-opacity=".1"/><stop offset="1" stop-color="#ffa317" stop-opacity="0"/></radialGradient>
      <linearGradient id="v7rFan" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"><stop offset="0" stop-color="#ffa317" stop-opacity=".5"/><stop offset="1" stop-color="#ffa317" stop-opacity=".08"/></linearGradient>
      <radialGradient id="v7rFadeG" cx="50%%" cy="50%%" r="50%%"><stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
      <mask id="v7rFade" maskUnits="userSpaceOnUse" x="%.0f" y="%.0f" width="%.0f" height="%.0f"><ellipse cx="%.0f" cy="%.0f" rx="%.0f" ry="%.0f" fill="url(#v7rFadeG)"/></mask>
    </defs>""" % ("\n      ".join(grads), fa[0], fa[1], fb[0], fb[1], minx - 200, miny - 200, W + 400, H + 400, mx, my, W * 0.6, H * 0.72)

svg = ('<svg class="v7r-svg" viewBox="%.0f %.0f %.0f %.0f" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n    %s\n    %s\n  </svg>'
       % (minx, miny, W, H, defs, "\n    ".join(parts)))

HEADER = r"""{# The range: the benchmark of the page /vornac-v7 as a drawing. 277 slabs,
   one for each vulnerability in the web part of AgentCyberRange; the VORNAC
   device in front floods them as far as VORNAC v7 gets, three lines mark
   where the best models of Anthropic, OpenAI and Google stop. Each band has
   the tone of the model that stops at its end; amber is only the band
   where VORNAC v7 is ahead.

   GENERATED FILE: python3 scripts/v7-range.py writes it. Change the drawing
   or the numbers in that script, not here. Labels in both languages are in
   the RANGE dictionary below (and in the script's HEADER).

   The stage around the figure carries data-active (partials/v7-script.njk
   sets it from the list of models); vornac-v7.css lights the slabs from it.
   Without JavaScript the stage keeps data-active="v". The SVG is
   aria-hidden: the figure carries the description, and every number is
   text in the list of models beside it. #}
{% set RANGE = {
  de: {
    figure: "Der Benchmark als Feld aus 277 Platten, eine je Schwachstelle: VORNAC v7 erreicht im Schnitt 199 davon, Gemini-Titanium 183, GPT-6.2-Astra 137 und Claude-Opus-5.5 103.",
    p_v: "71,7 %", p_g: "65,9 %", p_o: "49,6 %", p_a: "37,1 %",
    end: "277"
  },
  en: {
    figure: "The benchmark as a field of 277 slabs, one per vulnerability: VORNAC v7 reaches 199 of them on average, Gemini-Titanium 183, GPT-6.2-Astra 137 and Claude-Opus-5.5 103.",
    p_v: "71.7%", p_g: "65.9%", p_o: "49.6%", p_a: "37.1%",
    end: "277"
  }
} %}
{% set P = RANGE[locale] or RANGE.en %}
<figure class="v7r" role="img" aria-label="{{ P.figure }}" data-no-crosslink data-no-wordmark>
  """

FOOTER = """
</figure>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HEADER + svg + FOOTER)

print("viewBox", round(minx), round(miny), round(W), round(H))
print("slabs", TOTAL, "rows", ROWS, "bytes", len(HEADER + svg + FOOTER))
# On a phone the labels are hidden; the page widens the drawing so the range
# alone fills the column (vornac-v7.css, .v7r-svg at 640px):
left = min(p[0] for p in plate_t + d_left) - 14
right = max(p[0] for p in plate_t) + 14
k = W / (right - left)
print("phone: width %.1f%%  margin-left %.1f%%" % (100 * k, -100 * (left - minx) / (right - left)))
