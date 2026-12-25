#!/usr/bin/env python3
"""Generate the drawing of the USP band on the homepage (/ and /en).

Writes the Nunjucks partial src/_includes/partials/usp-scene.njk:

    python3 scripts/usp-scene.py

One scene in isometry, night on ink, drawn the way the office plan of the
ABS hero is drawn (scripts/abs-plan.py). It carries the five USPs of the
band (partials/usp.njk); the band sets data-active on the figure (1..5)
and the styles (partials/usp-styles.njk) light the part that belongs to it:

  1  own model      the platform stands on the first step of a podium
  2  audit-ready    a report runs from the platform to the frameworks
  3  cloud or on-premises  the same platform a second time, in a building
  4  what is tested eight targets in two wings, the lines reach them in turn
  5  sovereignty    the border around the plate the platform stands on

The geometry lives here, the labels in the header of the partial (de | en,
see HEADER below). Run again after changing the geometry; never edit the SVG
in the partial by hand. No dependencies beyond the Python standard library.

Coordinates: floor units, x to the right and down, y to the left and down
on screen, z up. The platform stands at the origin.
"""
import math
import sys

C = math.cos(math.radians(30))
S = 30.0          # px per floor unit
ZS = 0.95         # vertical scale

OUT = sys.argv[1] if len(sys.argv) > 1 else str(
    __import__("pathlib").Path(__file__).resolve().parent.parent / "src" / "_includes" / "partials" / "usp-scene.njk")


def proj(x, y, z=0.0):
    return ((x - y) * C * S, (x + y) * 0.5 * S - z * S * ZS)


def pt(p):
    return "%.1f,%.1f" % p


# ------------------------------------------------------------ the V mark
# The V of the logo with its cut (logo-vornac-white.svg, logo-vornac-black.svg),
# drawn on the hardware of VORNAC: the platform, its second instance and the
# Field Device. Every V has a gradient of its own under its own id.
V_PATH = "M0 0h50.1l67 126L187.09 0h49L114.06 207.74z"
V_CUT = ('x1="339.35" x2="339.35" y1="894.62" y2="1102.62" '
         'gradientTransform="matrix(.48429 -.87489 1.06616 .90262 -1217.88 -510.577)" gradientUnits="userSpaceOnUse"')
V_PTS = [(0, 0), (50.1, 0), (117.1, 126), (187.09, 0), (236.09, 0), (114.06, 207.74)]
KV = 0.5 / C      # a mark lying on a top face along its diagonals: squashed by 0.5 / cos 30
# The letters ORNAC of the wordmark (logo-vornac-white.svg), for the name of the model.
ORNAC = ("M297.22 43.48h125l-.11 121.34H297.22zm-1-43.45-44.99 43.45.17 121.34 44.82 42.92h125l44.69-42.92.18-121.34L421.22.03z"
         "m212.99 0L670.06 0l41 42v58l-29 27-9 7h-8l55.87 73.74H669.2l-95-115.71h90v-48l-109.99-1v164.71h-45z"
         "M754.05 0l149.99 122.03L904 0h41.1l-.06 208.03-147.99-122v121.71h-43z"
         "m340.8 0 127.34 207.74h-166.16l23-42.74h69l-52-89-77.26 131.74h-50.73z"
         "m178.17 0H1448l-40.99 43-135.99.48V162l4 2.82h130.99l41.99 42.92h-175.98l-44.53-42.92-.6-121.34z")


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


def v_on_lid(b, gid, colour, mid):
    cx, cy = proj((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2, b.z1)
    w, d = v_fit((b.x1 - b.x0) * C * S, (b.y1 - b.y0) * 0.5 * S)
    s = w / 236.09
    return ('<g class="usp-v" transform="translate(%.1f,%.1f) scale(%.5f,%.5f) translate(-118.05,-103.87)">'
            '<linearGradient id="%s" %s>%s</linearGradient><path fill="url(#%s)" d="%s"/></g>'
            % (cx, cy + d, s, s * KV, gid, V_CUT, v_stops(colour, mid), gid, V_PATH))


# ---------------------------------------------------------------- boxes
class Box:
    def __init__(self, x0, x1, y0, y1, z0, z1, mat, cls="", style=""):
        self.x0, self.x1, self.y0, self.y1, self.z0, self.z1 = x0, x1, y0, y1, z0, z1
        self.mat, self.cls, self.style = mat, cls, style
        self.extra = ""       # drawn inside the group, after the faces
        self.after = ""       # drawn after the group

    def corners(self):
        return [proj(x, y, z) for x in (self.x0, self.x1) for y in (self.y0, self.y1) for z in (self.z0, self.z1)]

    # points on the three visible faces, u and v from 0 to 1
    def fl(self, u, v):       # face at y1, u from screen left (x0) to right (x1)
        return proj(self.x0 + u * (self.x1 - self.x0), self.y1, self.z0 + v * (self.z1 - self.z0))

    def fr(self, u, v):       # face at x1, u from screen left (y1) to right (y0)
        return proj(self.x1, self.y1 - u * (self.y1 - self.y0), self.z0 + v * (self.z1 - self.z0))

    def ft(self, u, v):       # top face
        return proj(self.x0 + u * (self.x1 - self.x0), self.y0 + v * (self.y1 - self.y0), self.z1)


boxes = []


def box(*a, **k):
    b = Box(*a, **k)
    boxes.append(b)
    return b


def poly(pts, cls):
    return '<polygon class="%s" points="%s"/>' % (cls, " ".join(pt(p) for p in pts))


def seg(p, q, cls):
    return '<path class="%s" d="M%s L%s"/>' % (cls, pt(p), pt(q))


def dot(p, r, cls):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cls, p[0], p[1], r)


def box_svg(b):
    x0, x1, y0, y1, z0, z1 = b.x0, b.x1, b.y0, b.y1, b.z0, b.z1
    top = [proj(x0, y0, z1), proj(x1, y0, z1), proj(x1, y1, z1), proj(x0, y1, z1)]
    right = [proj(x1, y0, z0), proj(x1, y1, z0), proj(x1, y1, z1), proj(x1, y0, z1)]
    left = [proj(x0, y1, z0), proj(x1, y1, z0), proj(x1, y1, z1), proj(x0, y1, z1)]
    edge = [proj(x0, y1, z1), proj(x1, y1, z1), proj(x1, y0, z1)]
    cls = ("um-%s %s" % (b.mat, b.cls)).strip()
    style = ' style="%s"' % b.style if b.style else ""
    return ('<g class="%s"%s>' % (cls, style) + poly(left, "f-l") + poly(right, "f-r") + poly(top, "f-t")
            + '<polyline class="f-e" points="%s"/>' % " ".join(pt(p) for p in edge)
            + b.extra + "</g>" + b.after)


# ------------------------------------------------------------- sorting
def hull(points):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def overlap(pa, pb):
    for pol in (pa, pb):
        n = len(pol)
        for i in range(n):
            x1, y1 = pol[i]
            x2, y2 = pol[(i + 1) % n]
            ax, ay = -(y2 - y1), x2 - x1
            pa_p = [ax * x + ay * y for x, y in pa]
            pb_p = [ax * x + ay * y for x, y in pb]
            if max(pa_p) <= min(pb_p) + 0.01 or max(pb_p) <= min(pa_p) + 0.01:
                return False
    return True


def behind(a, b):
    e = 1e-6
    if a.x1 <= b.x0 + e:
        return True
    if b.x1 <= a.x0 + e:
        return False
    if a.y1 <= b.y0 + e:
        return True
    if b.y1 <= a.y0 + e:
        return False
    if a.z1 <= b.z0 + e:
        return True
    return False


def depth_sort(items):
    hulls = [hull(b.corners()) for b in items]
    n = len(items)
    succ = [[] for _ in range(n)]
    indeg = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if not overlap(hulls[i], hulls[j]):
                continue
            if behind(items[i], items[j]):
                succ[i].append(j)
                indeg[j] += 1
            elif behind(items[j], items[i]):
                succ[j].append(i)
                indeg[i] += 1
    order = []
    ready = sorted([i for i in range(n) if indeg[i] == 0], key=lambda i: (items[i].x0 + items[i].y0, items[i].z0))
    while ready:
        i = ready.pop(0)
        order.append(items[i])
        for j in succ[i]:
            indeg[j] -= 1
            if indeg[j] == 0:
                ready.append(j)
        ready.sort(key=lambda k: (items[k].x0 + items[k].y0, items[k].z0))
    if len(order) != n:
        raise SystemExit("depth sort found a cycle")
    return order


# ------------------------------------------------------------ the scene
floor = []        # lines on the ground, under every solid
top = []          # tags, checks and arcs, over every solid
ext = []          # points that have to be inside the viewBox

PL = 2.9          # half side of the plate
PZ = 0.12         # its height

# ---- 5: the plate the platform stands on, with its border ----
plate = box(-PL, PL, -PL, PL, 0, PZ, "plate")
IN = PL - 0.22
border = [proj(-IN, -IN, PZ), proj(IN, -IN, PZ), proj(IN, IN, PZ), proj(-IN, IN, PZ)]
# the name of the country lies on the plate along its front left edge, right
# of the line the report takes, and ends at the lock in the front corner
tx, ty = proj(0.9, 2.3, PZ)
lx, ly = proj(IN, IN, PZ)
plate.extra = (
    '<polygon class="usp-plate-glow on-5" points="%s" fill="url(#uspPlate)"/>' % " ".join(pt(p) for p in border)
    + '<path class="usp-border-rest" d="M%s Z"/>' % " L".join(pt(p) for p in border)
    + '<path class="usp-border on-5" pathLength="1" d="M%s L%s L%s L%s Z"/>' % (pt(border[2]), pt(border[3]), pt(border[0]), pt(border[1]))
    + '<text class="usp-land on-5" text-anchor="middle" transform="matrix(%.4f,0.5,%.4f,0.5,%.1f,%.1f)">{{ P.land }}</text>' % (C, -C, tx, ty)
)
lock = ('<g class="usp-lock on-5" transform="translate(%.1f,%.1f)">'
        '<path class="usp-lock-bow" d="M-3.6,-9 v-3.4 a3.6,3.6 0 0 1 7.2,0 v3.4"/>'
        '<rect class="usp-lock-body" x="-5.6" y="-9" width="11.2" height="9" rx="1.4"/></g>' % (lx, ly - 2))

# ---- 1: the podium, the platform on its first step ----
STEP = 0.8
s2 = box(-3 * STEP, -STEP, -STEP, STEP, PZ, PZ + 0.65, "step")
s1 = box(-STEP, STEP, -STEP, STEP, PZ, PZ + 1.0, "step1", cls="on-1")
s3 = box(STEP, 3 * STEP, -STEP, STEP, PZ, PZ + 0.42, "step")
for b, n, size, cls in ((s2, "2", 13, ""), (s1, "1", 20, " on-1"), (s3, "3", 9, "")):
    cx, cy = b.fl(0.5, 0.5)
    b.extra = '<text class="usp-rank%s" font-size="%d" text-anchor="middle" transform="matrix(%.4f,0.5,0,1,%.1f,%.1f)">%s</text>' % (cls, size, C, cx, cy, n)

PS = 0.65         # half side of the platform
Z1 = s1.z1
slabs = [box(-PS, PS, -PS, PS, Z1 + a, Z1 + b, "cloud") for a, b in ((0.0, 0.48), (0.6, 1.08))]
for sl in slabs:
    sl.extra = "".join(dot(sl.fl(0.14 + i * 0.12, 0.5), 1.3, "usp-led") for i in range(2))
slabs[-1].extra += v_on_lid(slabs[-1], "uspV1", "#fff", ".04")
TOPZ = slabs[-1].z1
ext.append(proj(0, 0, TOPZ + 1.4))

# the name of the model above the platform: the wordmark, then "v7"
LOGO_H = 9.0
ls = LOGO_H / 208.0
mx, my = proj(0, 0, TOPZ)
tag_w = 1448 * ls + 5 + 17
gx0, gy0 = mx - tag_w / 2, my - PS * S - 22
top.append('<g class="usp-model on-1 on-2 on-4 on-5">'
           '<rect class="usp-model-bg" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>' % (gx0 - 7, gy0 - 6, tag_w + 14, LOGO_H + 12)
           + '<g transform="translate(%.1f,%.1f) scale(%.5f)"><linearGradient id="uspV0" %s>%s</linearGradient>'
           '<path fill="url(#uspV0)" d="%s"/><path fill="#fff" d="%s"/></g>'
           '<text class="usp-model-v" x="%.1f" y="%.1f">v7</text></g>'
           % (gx0, gy0, ls, V_CUT, v_stops("#fff", ".04"), V_PATH, ORNAC, gx0 + 1448 * ls + 5, gy0 + LOGO_H))

# ---- 4: eight targets in two wings, open towards the viewer ----
R = 5.4
LABEL_UP = 58.0   # the names of the targets above the ground, in screen units
SLOTS = [-3.6, -1.3, 1.0, 3.3]
# left wing from the outside in, right wing from the inside out: the order
# the names are read in on screen
TARGETS = [("web", "L", 3), ("api", "L", 2), ("fw", "L", 1), ("sap", "L", 0),
           ("net", "R", 0), ("abs", "R", 1), ("mob", "R", 2), ("fwr", "R", 3)]


def builder(wing, ca, cb, cls, style):
    """Boxes in a frame of their own: a runs towards the platform (the large
    face is the one at a1), b along the wing."""
    def B(a0, a1, b0, b1, z0, z1, mat):
        if wing == "L":
            return box(ca + a0, ca + a1, cb + b0, cb + b1, z0, z1, mat, cls=cls, style=style)
        return box(cb + b0, cb + b1, ca + a0, ca + a1, z0, z1, mat, cls=cls, style=style)

    def big(b, u, v):          # the large face, u from screen left to right
        return b.fr(u, v) if wing == "L" else b.fl(u, v)

    def small(b, u, v):        # the narrow visible face
        return b.fl(u, v) if wing == "L" else b.fr(u, v)
    return B, big, small


def make_target(kind, wing, ca, cb, cls, style):
    B, big, small = builder(wing, ca, cb, cls, style)
    tallest = None
    if kind == "web":
        B(-0.36, 0.36, -0.58, 0.58, 0, 0.08, "pad")
        p = B(-0.06, 0.06, -0.55, 0.55, 0.08, 1.0, "screen")
        p.extra = (seg(big(p, 0.0, 0.8), big(p, 1.0, 0.8), "usp-ink-line")
                   + "".join(dot(big(p, 0.09 + i * 0.09, 0.9), 1.1, "usp-ink-dot") for i in range(3))
                   + seg(big(p, 0.12, 0.58), big(p, 0.7, 0.58), "usp-ink-bar")
                   + seg(big(p, 0.12, 0.42), big(p, 0.88, 0.42), "usp-ink-line")
                   + seg(big(p, 0.12, 0.28), big(p, 0.6, 0.28), "usp-ink-line"))
        tallest = p
    elif kind == "api":
        base = B(-0.42, 0.42, -0.58, 0.58, 0, 0.2, "rack")
        base.extra = "".join(dot(big(base, 0.14 + i * 0.12, 0.5), 1.2, "usp-led") for i in range(3))
        for i in range(3):
            n = B(-0.16, 0.16, -0.5 + i * 0.36, -0.22 + i * 0.36, 0.2, 0.52 + (0.14 if i == 1 else 0), "node")
            if i == 1:
                tallest = n
    elif kind == "fw":
        w = B(-0.13, 0.13, -0.6, 0.6, 0, 0.98, "wall")
        rows = [0.25, 0.5, 0.75]
        ex = "".join(seg(big(w, 0, v), big(w, 1, v), "usp-ink-line") for v in rows)
        for r, (v0, v1) in enumerate(zip([0] + rows, rows + [1])):
            for u in ([0.25, 0.5, 0.75] if r % 2 == 0 else [0.125, 0.375, 0.625, 0.875]):
                ex += seg(big(w, u, v0), big(w, u, v1), "usp-ink-line")
        w.extra = ex
        tallest = w
    elif kind == "sap":
        for k, (b0, b1, h) in enumerate(((-0.56, -0.02, 1.3), (0.06, 0.56, 0.98))):
            t = B(-0.3, 0.3, b0, b1, 0, h, "rack")
            t.extra = "".join(dot(big(t, 0.25 + c * 0.25, 0.86 - r * 0.13), 1.1, "usp-led")
                              for r in range(4 if k == 0 else 3) for c in range(3))
            if k == 0:
                tallest = t
    elif kind == "net":
        sw = B(0.0, 0.44, -0.55, 0.55, 0, 0.18, "rack")
        sw.extra = "".join(dot(big(sw, 0.1 + i * 0.115, 0.5), 1.0, "usp-led") for i in range(8))
        for b0 in (-0.55, -0.15, 0.25):
            h = B(-0.6, -0.3, b0, b0 + 0.3, 0, 0.34, "node")
            tallest = tallest or h
    elif kind == "abs":
        d = B(-0.42, 0.42, -0.42, 0.42, 0, 0.22, "device")
        d.extra = dot(big(d, 0.5, 0.5), 1.6, "usp-led usp-led--on") + v_on_lid(d, "uspVfd", "#0E1116", ".2")
        tallest = d
    elif kind == "mob":
        B(-0.24, 0.24, -0.4, 0.4, 0, 0.06, "pad")
        p = B(-0.05, 0.05, -0.3, 0.3, 0.06, 1.12, "phone")
        p.extra = (poly([big(p, 0.1, 0.07), big(p, 0.9, 0.07), big(p, 0.9, 0.93), big(p, 0.1, 0.93)], "usp-glass")
                   + seg(big(p, 0.4, 0.88), big(p, 0.6, 0.88), "usp-ink-bar")
                   + "".join(poly([big(p, 0.2 + c * 0.22, 0.5 - r * 0.13), big(p, 0.36 + c * 0.22, 0.5 - r * 0.13),
                                   big(p, 0.36 + c * 0.22, 0.59 - r * 0.13), big(p, 0.2 + c * 0.22, 0.59 - r * 0.13)], "usp-app")
                             for r in range(3) for c in range(3)))
        tallest = p
    elif kind == "fwr":
        pcb = B(-0.6, 0.6, -0.6, 0.6, 0, 0.06, "pcb")
        pins = ""
        for i in range(5):
            t = 0.33 + i * 0.085
            pins += seg(pcb.ft(t, 0.16), pcb.ft(t, 0.84), "usp-pin") + seg(pcb.ft(0.16, t), pcb.ft(0.84, t), "usp-pin")
        pcb.extra = pins
        chip = B(-0.3, 0.3, -0.3, 0.3, 0.06, 0.26, "chip")
        chip.extra = dot(chip.ft(0.22, 0.22), 1.3, "usp-led")
        tallest = chip
    return tallest


tags = []
for i, (key, wing, slot) in enumerate(TARGETS):
    ca, cb = -R, SLOTS[slot]
    x, y = (ca, cb) if wing == "L" else (cb, ca)
    d = 0.15 + i * 0.16
    style = "--d:%.2fs" % (d + 0.45)
    tallest = make_target(key, wing, ca, cb, "usp-t on-4", style)
    # the line from the edge of the plate to the target
    k = PL / max(abs(x), abs(y))
    n = math.hypot(x, y)
    a, b = proj(x * k, y * k, 0), proj(x - 0.75 * x / n, y - 0.75 * y / n, 0)
    floor.append(seg(a, b, "usp-line-rest"))
    floor.append('<path class="usp-line on-4" style="--d:%.2fs" pathLength="1" d="M%s L%s"/>' % (d, pt(a), pt(b)))
    cx, cy = proj(x, y, 0)
    floor.append('<ellipse class="usp-hit on-4" style="%s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (style, cx, cy, 0.82 * 1.2247 * S, 0.82 * 0.7071 * S))
    floor.append('<ellipse class="usp-shade" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" filter="url(#uspSoft)"/>' % (cx + 3, cy + 5, 0.7 * 1.2247 * S, 0.7 * 0.7071 * S))
    # every name stands at one height above the ground its target stands on:
    # neighbours in a wing are 36 units apart in height, so no name meets
    # the next one, however tall its target is
    lx_, ly_ = proj(x, y, 0)
    ty_ = ly_ - LABEL_UP
    tags.append('<text class="usp-tag usp-tag--%s on-4" style="%s" x="%.1f" y="%.1f">{{ P.t_%s }}</text>' % (wing.lower(), style, lx_, ty_, key))
    ext.append((lx_ - 52, ty_ - 10))
    ext.append((lx_ + 52, ty_ - 10))

# ---- 2: the report runs to the frameworks ----
RX = -0.4
FW_Y0, FW_Y1, FW_H, FW_W = 5.0, 5.14, 0.82, 1.5
FRAMEWORKS = ["nis2", "dora", "kritis", "tisax", "iso"]
FW_X0 = RX - (len(FRAMEWORKS) * 1.6 - 0.1) / 2
path = [proj(RX, STEP, PZ), proj(RX, PL, PZ), proj(RX, PL, 0), proj(RX, FW_Y0 - 0.35, 0)]
plate.after = ('<path class="usp-report-rest" d="M%s"/>' % " L".join(pt(p) for p in path)
               + '<path class="usp-report-glow on-2" pathLength="1" d="M%s"/>' % " L".join(pt(p) for p in path)
               + '<path class="usp-report on-2" pathLength="1" d="M%s"/>' % " L".join(pt(p) for p in path)
               + lock)
order = sorted(range(len(FRAMEWORKS)), key=lambda i: abs(i - 2))      # from the middle outwards
for i, key in enumerate(FRAMEWORKS):
    x0 = FW_X0 + i * 1.6
    d = 0.95 + order.index(i) * 0.14
    st = box(x0, x0 + FW_W, FW_Y0, FW_Y1, 0, FW_H, "stele", cls="usp-fw on-2", style="--d:%.2fs" % d)
    cx, cy = st.fl(0.5, 0.5)
    st.extra = '<text class="usp-fw-name" text-anchor="middle" transform="matrix(%.4f,0.5,0,1,%.1f,%.1f)">{{ P.f_%s }}</text>' % (C, cx, cy, key)
    kx, ky = proj(x0 + FW_W / 2, (FW_Y0 + FW_Y1) / 2, FW_H)
    top.append('<g class="usp-check on-2" style="--d:%.2fs" transform="translate(%.1f,%.1f)"><circle r="6.4"/><path d="M-2.9,0.2 L-0.8,2.4 L3.1,-2.2"/></g>' % (d + 0.12, kx, ky - 11))
    ext.append((kx, ky + 26))
    ext.append((kx - 30, ky))

# ---- 3: the same platform a second time, in a building of the customer ----
BX0, BX1, BY0, BY1 = 4.3, 6.1, 0.9, 2.7
box(BX0, BX1, BY0, BY1, 0, 0.1, "plate2", cls="usp-prem on-3")
box(BX0, BX0 + 0.12, BY0, BY1, 0.1, 0.78, "wall", cls="usp-prem on-3")
box(BX0 + 0.12, BX1, BY0, BY0 + 0.12, 0.1, 0.78, "wall", cls="usp-prem on-3")
MS = 0.42
MX, MY = (BX0 + BX1) / 2 + 0.08, (BY0 + BY1) / 2 + 0.08
mini = [box(MX - MS, MX + MS, MY - MS, MY + MS, 0.1 + a, 0.1 + b, "cloud2", cls="usp-mini on-3") for a, b in ((0.0, 0.3), (0.38, 0.68))]
for sl in mini:
    sl.extra = dot(sl.fl(0.2, 0.5), 1.1, "usp-led")
mini[-1].extra += v_on_lid(mini[-1], "uspV2", "#fff", ".04")
cx, cy = proj((BX0 + BX1) / 2, (BY0 + BY1) / 2, 0)
floor.append('<ellipse class="usp-shade" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" filter="url(#uspSoft)"/>' % (cx + 4, cy + 8, 1.15 * 1.2247 * S, 1.15 * 0.7071 * S))

# the arc from the platform to its second instance
P0, P2 = (PS, 0.2, TOPZ - 0.3), (MX, MY, mini[-1].z1 + 0.05)
P1 = ((P0[0] + P2[0]) / 2, (P0[1] + P2[1]) / 2, 3.6)
arc = []
for i in range(25):
    t = i / 24
    arc.append(proj(*[(1 - t) ** 2 * P0[k] + 2 * (1 - t) * t * P1[k] + t * t * P2[k] for k in range(3)]))
top.append('<path class="usp-arc on-3" pathLength="1" d="M%s"/>' % " L".join(pt(p) for p in arc))
ox, oy = proj(MX, MY, 0.78)
ox, oy = proj(BX1, BY0, 0.45)
top.append('<text class="usp-site on-3" style="--d:.55s" x="%.1f" y="%.1f" text-anchor="start">{{ P.onprem }}</text>' % (ox + 10, oy))
kx, ky = proj(PS, -PS, TOPZ - 0.3)
top.append('<text class="usp-site on-3" x="%.1f" y="%.1f" text-anchor="start">{{ P.cloud }}</text>' % (kx + 12, ky))
ext.append((ox + 84, oy))

# ------------------------------------------------------------- assemble
parts = []

# the ground: a grid that fades towards the edge
G = 8.4
grid = []
v = -G
while v <= G + 1e-6:
    grid.append("M%s L%s" % (pt(proj(v, -G)), pt(proj(v, G))))
    grid.append("M%s L%s" % (pt(proj(-G, v)), pt(proj(G, v))))
    v += 1.2
parts.append('<path class="usp-grid" mask="url(#uspFade)" d="%s"/>' % " ".join(grid))

# shadow of the plate and the light the platform throws on the ground
sh = [proj(-PL, -PL, 0), proj(PL, -PL, 0), proj(PL, PL, 0), proj(-PL, PL, 0)]
parts.append('<g filter="url(#uspBlur)">%s</g>' % poly([(x + 6, y + 14) for x, y in sh], "usp-shadow"))
parts.append('<ellipse class="usp-halo" cx="0" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#uspHalo)"/>' % (10, 7.6 * 1.2247 * S / 1.6, 7.6 * 0.7071 * S / 1.6))
parts.append('<ellipse class="usp-halo usp-halo--1 on-1" cx="0" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#uspHalo)"/>' % (0, 7.6 * 1.2247 * S / 1.25, 7.6 * 0.7071 * S / 1.25))
parts.extend(floor)

for b in depth_sort(boxes):
    parts.append(box_svg(b))
    ext.extend(b.corners())

parts.append('<g class="usp-tags">%s</g>' % "".join(tags))
parts.extend(top)

minx = min(p[0] for p in ext) - 14
maxx = max(p[0] for p in ext) + 14
miny = min(p[1] for p in ext) - 10
maxy = max(p[1] for p in ext) + 14
W, Hh = maxx - minx, maxy - miny

defs = """<defs>
      <filter id="uspBlur" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="10"/></filter>
      <filter id="uspSoft" x="-50%%" y="-50%%" width="200%%" height="200%%"><feGaussianBlur stdDeviation="3.4"/></filter>
      <radialGradient id="uspHalo" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="#ffa317" stop-opacity=".3"/><stop offset=".5" stop-color="#ffa317" stop-opacity=".1"/><stop offset="1" stop-color="#ffa317" stop-opacity="0"/></radialGradient>
      <radialGradient id="uspPlate" cx="50%%" cy="50%%" r="70%%"><stop offset="0" stop-color="#ffa317" stop-opacity=".02"/><stop offset=".7" stop-color="#ffa317" stop-opacity=".1"/><stop offset="1" stop-color="#ffa317" stop-opacity=".22"/></radialGradient>
      <radialGradient id="uspFadeG" cx="50%%" cy="50%%" r="50%%"><stop offset=".25" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
      <mask id="uspFade" maskUnits="userSpaceOnUse" x="%.0f" y="%.0f" width="%.0f" height="%.0f"><ellipse cx="0" cy="0" rx="%.0f" ry="%.0f" fill="url(#uspFadeG)"/></mask>
    </defs>""" % (minx, miny, W, Hh, W * 0.56, Hh * 0.62)

svg = ('<svg class="usp-scene-svg" viewBox="%.0f %.0f %.0f %.0f" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n    %s\n    %s\n  </svg>'
       % (minx, miny, W, Hh, defs, "\n    ".join(parts)))

HEADER = r"""{# USP scene: the five USPs of the band on the homepage in one drawing,
   seen from above at an isometric angle, night on ink.

   GENERATED FILE: python3 scripts/usp-scene.py writes it. Change the drawing
   or the labels in that script, not here. Labels in both languages are in
   the SCENE dictionary below (and in the script's HEADER).

   Used by partials/usp.njk. The band sets data-active on the figure (1..5,
   the USP that is open); partials/usp-styles.njk lights what belongs to it:
   the podium under the platform (1), the report on its way to the
   frameworks (2), the second instance of the platform in a building (3),
   the lines to the eight targets (4), the border around the plate (5).
   Without JavaScript the figure keeps data-active="1". The drawing itself
   is not pressed: the list beside it is the only control (Arthur,
   2026-12-25).

   The platform, its second instance and the Field Device carry the V of
   the logo with its cut; the name of the model is the wordmark, not text.
   The SVG is aria-hidden: the figure carries the accessible description,
   and every statement is text in the list next to it. #}
{% set SCENE = {
  de: {
    figure: "Die fünf Stärken von VORNAC in einer Zeichnung: die Plattform mit dem eigenen Modell in der Mitte, um sie herum die Ziele der Tests, die Regelwerke und der Betrieb in der Cloud oder im eigenen Netz.",
    land: "Deutschland", cloud: "Cloud", onprem: "On-Premises",
    t_web: "Web-Apps", t_api: "APIs", t_fw: "Firewalls", t_sap: "SAP-Systeme",
    t_net: "Interne Netze", t_abs: "Assumed Breach", t_mob: "Mobile Apps", t_fwr: "Firmware",
    f_nis2: "NIS2", f_dora: "DORA", f_kritis: "KRITIS", f_tisax: "TISAX", f_iso: "ISO 27001"
  },
  en: {
    figure: "The five strengths of VORNAC in one drawing: the platform with its own model in the middle, around it the targets of the tests, the frameworks and operation in the cloud or in the customer's own network.",
    land: "Germany", cloud: "Cloud", onprem: "On-premises",
    t_web: "Web apps", t_api: "APIs", t_fw: "Firewalls", t_sap: "SAP systems",
    t_net: "Internal networks", t_abs: "Assumed Breach", t_mob: "Mobile apps", t_fwr: "Firmware",
    f_nis2: "NIS2", f_dora: "DORA", f_kritis: "KRITIS", f_tisax: "TISAX", f_iso: "ISO 27001"
  }
} %}
{% set P = SCENE[locale] or SCENE.en %}
<figure class="usp-scene" data-usp-scene data-active="1" role="img" aria-label="{{ P.figure }}" data-no-crosslink data-no-wordmark>
  """

FOOTER = """
</figure>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HEADER + svg + FOOTER)

print("viewBox", round(minx), round(miny), round(W), round(Hh))
print("boxes", len(boxes), "bytes", len(HEADER + svg + FOOTER))
