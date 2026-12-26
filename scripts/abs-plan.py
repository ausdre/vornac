#!/usr/bin/env python3
"""Generate the isometric office plan for the ABS page (/abs, /en/abs).

Writes the Nunjucks partial src/_includes/partials/abs-plan.njk:

    python3 scripts/abs-plan.py

The geometry lives here, the labels live in the header of the partial
(de | en, see HEADER below), the styles in /abs.css. Run again after
changing the geometry; never edit the SVG in the partial by hand. No
dependencies beyond the Python standard library.

Coordinates: floor units, x to the right and down, y to the left and down
on screen, z up. One building of 14 x 9 units with six rooms.
"""
import math
import sys

C = math.cos(math.radians(30))
S = 30.0          # px per floor unit
ZS = 0.95         # vertical scale
PZ = 1.55         # height of the attack route above the floor
DRAW = 2.4        # seconds the route needs to draw (keep in step with abs.css)

OUT = sys.argv[1] if len(sys.argv) > 1 else str(
    __import__("pathlib").Path(__file__).resolve().parent.parent / "src" / "_includes" / "partials" / "abs-plan.njk")


def proj(x, y, z=0.0):
    return ((x - y) * C * S, (x + y) * 0.5 * S - z * S * ZS)


# ------------------------------------------------------------ the V mark
# The V of the logo with its cut (logo-vornac-white.svg, logo-vornac-black.svg),
# drawn on the hardware of VORNAC: the On-Premises Device and the platform.
V_PATH = "M0 0h50.1l67 126L187.09 0h49L114.06 207.74z"
V_CUT = ('x1="339.35" x2="339.35" y1="894.62" y2="1102.62" '
         'gradientTransform="matrix(.48429 -.87489 1.06616 .90262 -1217.88 -510.577)" gradientUnits="userSpaceOnUse"')
V_PTS = [(0, 0), (50.1, 0), (117.1, 126), (187.09, 0), (236.09, 0), (114.06, 207.74)]
KV = 0.5 / C      # a mark lying on the top face along its diagonals: squashed by 0.5 / cos 30


def v_fit(hw, hh, margin=0.8):
    """Largest V on a top face (half width hw, half height hh of the
    rhombus), with every corner of the V inside `margin` of the face. The
    V may sit a little low: its arms are widest at the top, and the face
    is widest across the middle. Returns (width, vertical offset)."""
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
    """The V lying on the top face of box b, as large as the face allows.
    White on the dark platform, ink on the light On-Premises Device; `mid` is
    the opacity in the middle of the cut (.04 for white, .2 for ink, as in
    the two logo files)."""
    cx, cy = proj((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2, b.z1)
    w, d = v_fit((b.x1 - b.x0) * C * S, (b.y1 - b.y0) * 0.5 * S)
    s = w / 236.09
    stops = "".join('<stop offset="%s" stop-color="%s"%s/>' % (o, colour, a) for o, a in
                    (("0", ""), (".26", ""), (".52", ""), (".7", ' stop-opacity="%s"' % mid), (".88", ' stop-opacity="0"'), (".88", ""), ("1", "")))
    return ('<g class="abs-v" transform="translate(%.1f,%.1f) scale(%.5f,%.5f) translate(-118.05,-103.87)">'
            '<linearGradient id="%s" %s>%s</linearGradient><path fill="url(#%s)" d="%s"/></g>'
            % (cx, cy + d, s, s * KV, gid, V_CUT, stops, gid, V_PATH))


# ---------------------------------------------------------------- boxes
class Box:
    def __init__(self, x0, x1, y0, y1, z0, z1, mat, extra=""):
        self.x0, self.x1, self.y0, self.y1, self.z0, self.z1 = x0, x1, y0, y1, z0, z1
        self.mat = mat
        self.extra = extra       # svg markup drawn right after the box (details on its faces)

    def corners(self):
        return [proj(x, y, z) for x in (self.x0, self.x1) for y in (self.y0, self.y1) for z in (self.z0, self.z1)]


boxes = []


def box(*a, **k):
    b = Box(*a, **k)
    boxes.append(b)
    return b


H = 0.42      # wall height (all walls are cut at one height, like a sectional model)
TO = 0.16     # outer wall
TI = 0.12     # inner wall

def face_sign(xc, yface, key, z=0.11):
    px, py = proj(xc, yface, z)
    return ('<text class="abs-sign" text-anchor="middle" transform="matrix(%.4f,0.5,0,1,%.1f,%.1f)">{{ P.%s }}</text>'
            % (C, px, py, key))


# outer walls
box(-TO, 14 + TO, -TO, 0, 0, H, "wall")                  # back (y = 0)
box(-TO, 0, 0, 9 + TO, 0, H, "wall")                     # left (x = 0)
box(14, 14 + TO, 0, 9 + TO, 0, H, "wall")                # front right (x = 14)
front = {}
for a, b in [(0, 1.3), (2.7, 14)]:                       # front left (y = 9), entrance 1.3..2.7
    front[a] = box(a, b, 9, 9 + TO, 0, H, "wall")
front[2.7].extra = face_sign(9.0, 9 + TO, "office")

# inner walls. The server room takes the left half of the back; meeting
# room and accounting follow. In the reception's back left corner a small
# room holds the backups, apart from the server room.
XS, XM = 7.85, 10.8                                                    # server | meeting | accounting
XB, YB = 1.5, 6.6                                                      # backup room: x < XB, 5 < y < YB
corridor_walls = {}
for a, b in [(0, 3.0), (3.8, 7.95), (8.4, 11.05), (11.5, 14)]:        # y = 3.5, doors between
    corridor_walls[a] = box(a, b, 3.5 - TI / 2, 3.5 + TI / 2, 0, H, "wall")
corridor_walls[0].extra = face_sign(1.5, 3.5 + TI / 2, "server")
corridor_walls[8.4].extra = face_sign(9.72, 3.5 + TI / 2, "meeting")
corridor_walls[11.5].extra = face_sign(12.75, 3.5 + TI / 2, "accounting")
for a, b in [(0, XB + TI / 2), (2.9, 6.3), (7.3, 10.6), (11.6, 14)]:  # y = 5
    box(a, b, 5 - TI / 2, 5 + TI / 2, 0, H, "wall")
box(XS - TI / 2, XS + TI / 2, 0, 3.5 - TI / 2, 0, H, "wall")          # server | meeting
box(XM - TI / 2, XM + TI / 2, 0, 3.5 - TI / 2, 0, H, "wall")          # meeting | accounting
box(4 - TI / 2, 4 + TI / 2, 5 + TI / 2, 9, 0, H, "wall")              # x = 4, reception | office
box(XB - TI / 2, XB + TI / 2, 5 + TI / 2, 5.95, 0, H, "wall")         # backup room, door 5.95..6.4
box(XB - TI / 2, XB + TI / 2, 6.4, YB + TI / 2, 0, H, "wall")
box(0, XB - TI / 2, YB - TI / 2, YB + TI / 2, 0, H, "wall")


BLINK = [0, 4, 7, 11, 16, 20, 23, 29, 34, 38, 45, 49]
_led_count = [0]


def dots_on_front(b, zs, n=3):
    """Small status lights on the +y face of a rack; some of them blink."""
    out = []
    for i in range(n):
        x = b.x0 + 0.14 + i * 0.12
        for z in zs:
            px, py = proj(x, b.y1, z)
            k = _led_count[0]
            _led_count[0] += 1
            if k in BLINK:
                out.append(f'<circle class="abs-rack-led is-blink" style="animation-delay:-{(k * 0.73) % 4:.2f}s" cx="{px:.1f}" cy="{py:.1f}" r="1.1"/>')
            else:
                out.append(f'<circle class="abs-rack-led" cx="{px:.1f}" cy="{py:.1f}" r="1.1"/>')
    return "".join(out)


# server room: the VPN access of the customer in the back left corner, then
# two rows of racks spread over the room: row A along the back wall on the
# left, row B in front along the corridor wall on the right, with open floor
# behind B and in front of A. Every name stands up and to the right of its
# rack: A's above the back wall, B's on the open floor behind B, clear of A
# (B starts far enough to the right of A) and of the back wall (no long name
# in B: "Verwaltungsserver"; the last rack of B, next to the meeting room
# wall, has a short one). The order is chosen so that
#   - every route keeps one direction in each row and never runs back over
#     itself: the routes over VPN (b, d) run from the VPN access along A to
#     the right, step down to B and on to the right, and leave B down to the
#     backup room; the routes from the office (a) and the accounting (c) come
#     into B from the front or from the right and run to the left, up to A
#     and on to the left;
#   - no route stops at two neighbours in a row: on a phone, where only the
#     systems of the open start point keep their names, two names never stack;
#   - no route crosses a wall sign (a route along y crosses a sign 1.37 units
#     to its left) or the name of the VPN access;
#   - each of the ten servers lies on at least one route.
RACK = 0.56
ROW_A = ["dc01", "share", "jump", "dc02", "app"]                       # y 0.3, from x 0.6
ROW_B = ["ca", "file", "backup", "sap"]                                # y 2.75, from x 4.95
racks = {}
for i, key in enumerate(ROW_A):
    x0 = 0.6 + 0.7 * i
    racks[key] = box(x0, x0 + RACK, 0.3, 0.3 + RACK, 0, 1.1, "rack")
for i, key in enumerate(ROW_B):
    x0 = 4.95 + 0.7 * i
    racks[key] = box(x0, x0 + RACK, 2.75, 2.75 + RACK, 0, 1.1, "rack")
# the backups, in their own room
racks["backups"] = box(0.25, 0.25 + RACK, 5.35, 5.35 + RACK, 0, 1.1, "rack")
for b in racks.values():
    b.extra = dots_on_front(b, [0.92, 0.78, 0.64])

# the VPN access: a gateway in the corner, against the left wall and in
# line with row A, where the connection from the VORNAC platform outside
# comes in; lower and lighter than a rack, its lights in front
gate = box(0.06, 0.5, 0.3, 0.86, 0, 0.78, "gate")
gate.extra = "".join(
    '<circle class="abs-rack-led%s" cx="%.1f" cy="%.1f" r="1.1"/>' % ((" is-blink" if i == 1 else "",) + proj(0.15 + i * 0.12, 0.86, 0.62))
    for i in range(3))

# meeting room: the table stands against the back wall, chairs in front, so
# route c passes well in front of the On-Premises Device on it: flat, of light
# metal, with our V on the lid and its amber light in front, as in the
# figure of the ways section (scripts/abs-figures.py). The On-Premises Device
# stands above the workstation of route a, so the route runs straight down.
box(8.2, 10.4, 0.25, 1.55, 0, 0.4, "table")
for x0, y0 in [(8.5, 1.7), (9.5, 1.7)]:
    box(x0, x0 + 0.42, y0, y0 + 0.42, 0, 0.26, "chair")
dev = box(9.35, 9.99, 0.4, 1.04, 0.4, 0.6, "device")
lx, ly = proj(9.81, 1.04, 0.5)
dev.extra = (v_on_lid(dev, "absPlanFdV", "#0e1116", ".2")
             + f'<ellipse class="abs-led-halo" cx="{lx:.1f}" cy="{ly:.1f}" rx="9" ry="9" filter="url(#absSoft)"/>'
             + f'<ellipse class="abs-led" cx="{lx:.1f}" cy="{ly:.1f}" rx="2.2" ry="2.2"/>')

# accounting: two desks at the back, one in front. The front one is the
# workstation of c: far enough right that its route rises clear of the
# On-Premises Device, far enough left that its name fits beside it on a phone.
DESKS_ACC = [(11.0, 0.6), (12.55, 0.6), (11.65, 2.0)]
# open office: two rows of five desks
DESKS_OFF = [(x, y) for y in (5.6, 7.4) for x in (4.8, 6.8, 8.8, 10.8, 12.5)]
monitors = {}
for (x0, y0) in DESKS_ACC + DESKS_OFF:
    box(x0, x0 + 1.3, y0, y0 + 0.7, 0, 0.38, "desk")
    m = box(x0 + 0.4, x0 + 0.9, y0 + 0.08, y0 + 0.15, 0.38, 0.7, "screen")
    monitors[(x0, y0)] = m
    box(x0 + 0.45, x0 + 0.85, y0 + 0.85, y0 + 1.25, 0, 0.24, "chair")

# reception counter (L), right of the backup room, and a printer in the
# corridor, clear of the signs and of the routes
box(1.85, 3.55, 6.5, 7.0, 0, 0.6, "counter")
box(3.05, 3.55, 7.0, 7.9, 0, 0.6, "counter")
box(3.85, 4.4, 3.8, 4.3, 0, 0.5, "printer")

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
    """Separating axis test for two convex polygons; True when they overlap."""
    for poly in (pa, pb):
        n = len(poly)
        for i in range(n):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % n]
            ax, ay = -(y2 - y1), x2 - x1
            pa_p = [ax * x + ay * y for x, y in pa]
            pb_p = [ax * x + ay * y for x, y in pb]
            if max(pa_p) <= min(pb_p) + 0.01 or max(pb_p) <= min(pa_p) + 0.01:
                return False
    return True


def behind(a, b):
    """True when box a has to be drawn before box b."""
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
    ready = sorted([i for i in range(n) if indeg[i] == 0],
                   key=lambda i: (items[i].x0 + items[i].y0, items[i].z0))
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


# ----------------------------------------------------------------- svg
def poly(pts, cls):
    return '<polygon class="%s" points="%s"/>' % (cls, " ".join("%.1f,%.1f" % p for p in pts))


def box_svg(b):
    x0, x1, y0, y1, z0, z1 = b.x0, b.x1, b.y0, b.y1, b.z0, b.z1
    top = [proj(x0, y0, z1), proj(x1, y0, z1), proj(x1, y1, z1), proj(x0, y1, z1)]
    right = [proj(x1, y0, z0), proj(x1, y1, z0), proj(x1, y1, z1), proj(x1, y0, z1)]
    left = [proj(x0, y1, z0), proj(x1, y1, z0), proj(x1, y1, z1), proj(x0, y1, z1)]
    edge = [proj(x0, y1, z1), proj(x1, y1, z1), proj(x1, y0, z1)]
    return ('<g class="m-%s">' % b.mat + poly(left, "f-l") + poly(right, "f-r") + poly(top, "f-t")
            + '<polyline class="f-e" points="%s"/>' % " ".join("%.1f,%.1f" % p for p in edge)
            + b.extra + "</g>")


def rect_floor(x0, x1, y0, y1, z=0.0):
    return [proj(x0, y0, z), proj(x1, y0, z), proj(x1, y1, z), proj(x0, y1, z)]


ROOMS = {
    # key: (x0, x1, y0, y1)
    "server":     (0, XS - TI / 2, 0, 3.5 - TI / 2),
    "meeting":    (XS + TI / 2, XM - TI / 2, 0, 3.5 - TI / 2),
    "accounting": (XM + TI / 2, 14, 0, 3.5 - TI / 2),
    "corridor":   (0, 14, 3.5 + TI / 2, 5 - TI / 2),
    "reception":  (0, 4 - TI / 2, 5 + TI / 2, 9),
    "office":     (4 + TI / 2, 14, 5 + TI / 2, 9),
    "backup":     (0, XB - TI / 2, 5 + TI / 2, YB - TI / 2),      # drawn over the reception
}
ROOM_LABEL_AT = {"reception": (2.0, 8.28)}

# ------------------------------------------------------------- route nodes
def top_of(b):
    return ((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2, b.z1)


ws = monitors[(8.8, 5.6)]           # workstation in the open office (a)
acc = monitors[(11.65, 2.0)]        # workstation in accounting, taken over (c)
NODES = {
    "dev": (dev.x0 + 0.1, dev.y0 + 0.1, dev.z1),       # back of the lid, clear of the V
    "vpn": top_of(gate),
    "ws": top_of(ws),
    "acc": top_of(acc),
}
for k, b in racks.items():
    NODES[k] = top_of(b)

# Routes over VPN (b, d) run from the VPN access along row A, step down to
# row B, run on to the right and leave B down to the backups. a comes up
# from the open office into B, c from accounting along the front of the
# meeting room into B; both run to the left and up to A (see ROW_A, ROW_B).
SCENARIOS = {
    # key: (nodes in order, routing between consecutive nodes, step nodes)
    "a": (["dev", "ws", "file", "jump", "dc01"], ["yx", "xy", "xy", "xy"], ["ws", "file", "jump", "dc01"]),
    "b": (["vpn", "app", "backup", "backups"], ["xy", "yx", "yx"], ["app", "backup", "backups"]),
    "c": (["acc", "ca", "dc02", "share"], ["yx", "xy", "xy"], ["ca", "dc02", "share"]),
    "d": (["vpn", "jump", "file", "sap", "backups"], ["xy", "yx", "xy", "yx"], ["jump", "file", "sap", "backups"]),
}
ROOM_OF = {"dev": "meeting", "vpn": "server", "ws": "office", "acc": "accounting", "backups": "backup"}
ROOM_OF.update({k: "server" for k in ROW_A + ROW_B})


def route_points(seq, how):
    pts = []
    marks = {}                        # node -> index of the point where the route touches it
    for i, key in enumerate(seq):
        x, y, z = NODES[key]
        if i == 0:
            pts.append((x, y, z))
            marks[key] = 0
            if z < PZ:
                pts.append((x, y, PZ))
            continue
        px, py, _ = pts[-1]
        if how[i - 1] == "xy":
            if abs(x - px) > 1e-6 and abs(y - py) > 1e-6:
                pts.append((x, py, PZ))
        else:
            if abs(y - py) > 1e-6 and abs(x - px) > 1e-6:
                pts.append((px, y, PZ))
        pts.append((x, y, PZ))
        if z < PZ:
            pts.append((x, y, z))
            marks[key] = len(pts) - 1
            if i < len(seq) - 1:
                pts.append((x, y, PZ))
        else:
            marks[key] = len(pts) - 1
    return pts, marks


def screen_len(pts):
    out = [0.0]
    for (a, b) in zip(pts, pts[1:]):
        ax, ay = proj(*a)
        bx, by = proj(*b)
        out.append(out[-1] + math.hypot(bx - ax, by - ay))
    return out


routes = {}
for s, (seq, how, steps) in SCENARIOS.items():
    pts, marks = route_points(seq, how)
    cum = screen_len(pts)
    total = cum[-1]
    times = {k: round(0.25 + DRAW * cum[i] / total, 2) for k, i in marks.items()}
    d = "M" + " L".join("%.1f,%.1f" % proj(*p) for p in pts)
    routes[s] = {"d": d, "times": times, "seq": seq, "steps": steps}

# per element: which scenarios light it, and when
def on_attrs(key, kind="node"):
    classes, style = [], []
    for s, r in routes.items():
        if key in r["times"]:
            classes.append("on-" + s)
            style.append("--t%s:%.2fs" % (s, r["times"][key]))
    return classes, style


def room_attrs(room):
    classes, style = [], []
    for s, r in routes.items():
        hits = [r["times"][k] for k in r["seq"] if ROOM_OF.get(k) == room]
        if hits:
            classes.append("on-" + s)
            style.append("--t%s:%.2fs" % (s, min(hits)))
    return classes, style


# ------------------------------------------------------- VORNAC platform
# Outside the building, to the left of the server room and in line with
# its row: two server slabs with the V of the logo on top, as in the
# figures of the ways section (scripts/abs-figures.py). The connection runs
# from it over the left wall to the VPN access, so the routes over VPN come
# in from the left.
CL = 1.2                              # side of the platform; slabs as in the figures
CLX, CLY = -3.3, (gate.y0 + gate.y1) / 2
CLOUD = (CLX - CL / 2, CLX + CL / 2, CLY - CL / 2, CLY + CL / 2)          # x0, x1, y0, y1
CZ = [(0.0, 0.5), (0.62, 1.12)]
cloud_slabs = [Box(CLOUD[0], CLOUD[1], CLOUD[2], CLOUD[3], z0, z1, "cloud") for z0, z1 in CZ]
for sl in cloud_slabs:
    sl.extra = "".join('<circle class="abs-rack-led" cx="%.1f" cy="%.1f" r="1.2"/>' % proj(CLOUD[0] + 0.19 + i * 0.15, CLOUD[3], (sl.z0 + sl.z1) / 2)
                       for i in range(2))

cloud_svg = ('<g class="abs-cloud">'
             + "".join(box_svg(sl) for sl in cloud_slabs)
             + v_on_lid(cloud_slabs[-1], "absPlanV", "#fff", ".04")
             + "</g>")
gx, gy = proj((CLOUD[0] + CLOUD[1]) / 2, (CLOUD[2] + CLOUD[3]) / 2, 0)
cloud_shadow = '<ellipse class="abs-cloud-shadow" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" filter="url(#absSoft)"/>' % (
    gx, gy + 4, (CLOUD[1] - CLOUD[0]) * C * S * 1.1, (CLOUD[1] - CLOUD[0]) * 0.5 * S * 0.9)

# the connection: it starts behind the platform (drawn over it), arcs over
# the left wall along the line of the row and ends behind the VPN access
# (drawn under it); the routes that start there carry on along the row
LZ = 1.45                             # height of the arc's control points
l0 = proj(CLX, CLY, 0.6)
l3 = proj(gate.x0, CLY, 0.6)
l1 = proj(CLX + (gate.x0 - CLX) / 3, CLY, LZ)
l2 = proj(CLX + 2 * (gate.x0 - CLX) / 3, CLY, LZ)
link_d = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (l0 + l1 + l2 + l3)
# the lock sits halfway along the part of the connection that shows, from
# the right edge of the platform to the VPN access
def bez(t):
    return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                 for a, b, c, d in zip(l0, l1, l2, l3))
edge_x = proj(CLOUD[1], CLOUD[2], 0)[0]
want = (edge_x + l3[0]) / 2
lo, hi = 0.0, 1.0
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if bez(mid)[0] < want else (lo, mid)
lm = bez(lo)
link_svg = ('<g class="abs-link-plan">'
            '<path class="abs-link-glow" d="%s" filter="url(#absSoft)"/>'
            '<path class="abs-link-line" d="%s"/>'
            '<g class="abs-link-lock" transform="translate(%.1f,%.1f)"><path d="M-5,0 V-4 A5,5 0 0 1 5,-4 V0"/>'
            '<rect x="-7.5" y="0" width="15" height="11" rx="2"/></g></g>') % (link_d, link_d, lm[0], lm[1] - 5.5)

# ------------------------------------------------------------- assemble
parts = []
corner_pts = [p for b in boxes for p in b.corners()]
corner_pts += [p for sl in cloud_slabs for p in sl.corners()] + [(lm[0], lm[1] - 16)]
for r in routes.values():
    for seg in r["d"][1:].split(" L"):
        x, y = seg.split(",")
        corner_pts.append((float(x), float(y)))
minx = min(p[0] for p in corner_pts) - 24
maxx = max(p[0] for p in corner_pts) + 14
miny = min(p[1] for p in corner_pts) - 18
maxy = max(p[1] for p in corner_pts) + 30
W, Hh = maxx - minx, maxy - miny

# shadow and base
base = Box(-TO, 14 + TO, -TO, 9 + TO, -0.2, 0, "base")
shadow = [proj(-TO, -TO, -0.2), proj(14 + TO, -TO, -0.2), proj(14 + TO, 9 + TO, -0.2), proj(-TO, 9 + TO, -0.2)]
parts.append('<g class="abs-shadow" filter="url(#absBlur)">%s</g>' % poly([(x + 6, y + 16) for x, y in shadow], "abs-shadow-shape"))
parts.append(box_svg(base))

# floors, tiles in the server room, the door mat
for room, (x0, x1, y0, y1) in ROOMS.items():
    parts.append(poly(rect_floor(x0, x1, y0, y1), "abs-floor abs-floor--%s" % room))
tiles = []
x0, x1, y0, y1 = ROOMS["server"]
v = 0.5
while v < x1:
    a, b = proj(v, y0), proj(v, y1)
    tiles.append("M%.1f,%.1f L%.1f,%.1f" % (a[0], a[1], b[0], b[1]))
    v += 0.5
v = 0.5
while v < y1:
    a, b = proj(x0, v), proj(x1, v)
    tiles.append("M%.1f,%.1f L%.1f,%.1f" % (a[0], a[1], b[0], b[1]))
    v += 0.5
parts.append('<path class="abs-tiles" d="%s"/>' % " ".join(tiles))
parts.append(poly(rect_floor(1.45, 2.55, 8.35, 8.92), "abs-mat"))
for room, (x, y) in ROOM_LABEL_AT.items():
    tx, ty = proj(x, y, 0)
    parts.append('<text class="abs-room" text-anchor="middle" transform="matrix(%.4f,0.5,%.4f,0.5,%.1f,%.1f)">{{ P.%s }}</text>' % (C, -C, tx, ty, room))

# warm glow per room, lit when the route reaches it
parts.append('<g class="abs-glows">')
for room, (x0, x1, y0, y1) in ROOMS.items():
    cls, st = room_attrs(room)
    if not cls:
        continue
    parts.append('<polygon class="abs-glow %s" style="%s" points="%s" fill="url(#absGlow)"/>' % (
        " ".join(cls), ";".join(st), " ".join("%.1f,%.1f" % p for p in rect_floor(x0, x1, y0, y1))))
parts.append("</g>")

# start rings on the surface the start device stands on
def start_ring(key, b, r=0.62):
    x, y = (b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2
    cx, cy = proj(x, y, b.z0)
    starts = [s for s, rr in routes.items() if rr["seq"][0] == key] + ["e"]
    return ('<ellipse class="abs-startring" data-s="%s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>'
            % (" ".join(starts), cx, cy, r * C * S * 1.15, r * 0.5 * S * 1.15))

# cable from the wall socket to the On-Premises Device; the socket sits in the
# back wall left of the device, so its name covers neither socket nor cable
def socket_cable(xs, xd, y_dev, z_dev):
    """Socket at xs in the back wall, cable to the back of a device at xd."""
    sx0, sy0 = proj(xs, 0.0, 0.18)
    sx1, sy1 = proj(xd, y_dev, z_dev)
    cx_, cy_ = proj((xs + xd) / 2, y_dev / 2, 0.02)
    return (poly([proj(xs - 0.13, 0.0, 0.1), proj(xs + 0.13, 0.0, 0.1), proj(xs + 0.13, 0.0, 0.26), proj(xs - 0.13, 0.0, 0.26)], "abs-socket")
            + '<path class="abs-cable" d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f"/>' % (sx0, sy0, cx_, cy_, sx1, sy1))

# boxes in depth order; the cable goes in right before the device. The
# platform outside and its connection go in right before the VPN access,
# so the access covers the end of the connection. The VPN access has no
# start ring: in its corner walls and racks would hide it, and the lit
# connection marks the start of b and d.
for b in depth_sort(boxes):
    if b is dev:
        parts.append(socket_cable(9.0, 9.47, 0.4, 0.5) + start_ring("dev", dev, 0.5))
    if b is gate:
        parts.append(cloud_shadow + link_svg + cloud_svg)
    if b is acc:
        parts.append(start_ring("acc", acc, 0.46))
    parts.append(box_svg(b))

# routes: glow, line, travelling pulse
parts.append('<g class="abs-routes">')
for s, r in routes.items():
    parts.append('<path class="abs-route-glow" data-s="%s" pathLength="1000" d="%s" filter="url(#absSoft)"/>' % (s, r["d"]))
    parts.append('<path class="abs-route" data-s="%s" pathLength="1000" d="%s"/>' % (s, r["d"]))
    parts.append('<path class="abs-route-pulse" data-s="%s" pathLength="1000" d="%s"/>' % (s, r["d"]))
parts.append("</g>")

# node marks where the route touches a device (lit in order)
parts.append('<g class="abs-hits">')
for key in NODES:
    cls, st = on_attrs(key)
    if not cls:
        continue
    x, y, z = NODES[key]
    cx, cy = proj(x, y, z)
    parts.append('<circle class="abs-hit %s" style="%s" cx="%.1f" cy="%.1f" r="4.2"/>' % (" ".join(cls), ";".join(st), cx, cy))
parts.append("</g>")

# labels with their step numbers: one group per node, one number per scenario
TAG_AT = {
    # node: (dx, dy from the node, side of the text). Start points (dev,
    # vpn, acc) carry no number: their name starts at (dx, dy). Steps carry
    # their number at (dx, dy), the name follows it. The VPN access has its
    # name to the left, outside the wall and below the connection; the
    # workstation of a has its name to the left, below the route that
    # leaves it, so the name stays clear of the sign of the meeting room
    # also at the size of a phone.
    "dev": (20, 2, "r"), "vpn": (-22, 12, "l"), "ws": (-12, 0, "l"), "acc": (12, 0, "r"),
}
PLAIN = ("dev", "vpn", "acc")
# The row: up and to the right, above the top of the next rack and clear
# of the routes that run along the tops.
TAG_AT.update({k: (10, -11.5, "r") for k in ROW_A + ROW_B})
# The backups: to the left, outside the wall of their room.
TAG_AT["backups"] = (-14, -11.5, "l")
parts.append('<g class="abs-tags">')
for key, (dx, dy, side) in TAG_AT.items():
    cls, st = on_attrs(key)
    if key in PLAIN:
        cls.append("is-start-e")
    if key in ("dev", "vpn"):
        cls.append("is-way")
    if key == "vpn":
        cls.append("is-gate")
    if key in racks:
        cls.append("is-sys")
    x, y, z = NODES[key]
    nx, ny = proj(x, y, z)
    bx, by = nx + dx, ny + dy
    inner = []
    # the number sits one unit below the middle of its name, so it clears
    # the name of the rack behind (racks are 10.5 units apart on screen)
    for s, r in routes.items():
        if key in r["steps"]:
            n = r["steps"].index(key) + 1
            inner.append('<g class="abs-num" data-s="%s"><circle cx="%.1f" cy="%.1f" r="7"/><text x="%.1f" y="%.1f" text-anchor="middle">%d</text></g>' % (s, bx, by + 1, bx, by + 1.5, n))
    if key in PLAIN:
        tx = bx
    else:
        cls.append("has-num")
        tx = bx + 10.5 if side == "r" else bx - 10.5
    anchor = "start" if side == "r" else "end"
    if key == "dev":
        # "On-Premises Device" is too long for one line beside the device
        # on a phone, where names are set larger: there it takes two lines.
        inner.append('<text class="abs-tag-text is-%s is-line" x="%.1f" y="%.1f" text-anchor="%s">{{ P.n_dev }}</text>' % (side, tx, by + 0.6, anchor))
        inner.append('<text class="abs-tag-text is-%s is-stack" x="%.1f" y="%.1f" text-anchor="%s"><tspan x="%.1f">{{ P.n_dev_1 }}</tspan><tspan x="%.1f" dy="1.1em">{{ P.n_dev_2 }}</tspan></text>' % (side, tx, by - 9.0, anchor, tx, tx))
    else:
        inner.append('<text class="abs-tag-text is-%s" x="%.1f" y="%.1f" text-anchor="%s">{{ P.n_%s }}</text>' % (side, tx, by + 0.6, anchor, key))
    parts.append('<g class="abs-tag %s" style="%s">%s</g>' % (" ".join(cls), ";".join(st), "".join(inner)))
parts.append("</g>")

defs = """<defs>
      <filter id="absBlur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>
      <filter id="absSoft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.2"/></filter>
      <radialGradient id="absGlow" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#ffa317" stop-opacity=".34"/><stop offset=".55" stop-color="#ffa317" stop-opacity=".12"/><stop offset="1" stop-color="#ffa317" stop-opacity="0"/></radialGradient>
    </defs>"""

svg = ('<svg class="abs-plan-svg" viewBox="%.0f %.0f %.0f %.0f" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n    %s\n    %s\n  </svg>'
       % (minx, miny, W, Hh, defs, "\n    ".join(parts)))

HEADER = r"""{# ABS plan: an office drawn as a sectional model, seen from above at an
   isometric angle, with the example routes of the start points.

   GENERATED FILE: python3 scripts/abs-plan.py writes it. Change the drawing
   or the labels in that script, not here. Labels in both languages are in
   the PLAN dictionary below (and in the script's HEADER).

   Used by the hero of /abs and /en/abs. The page sets data-active on the
   figure (a, b, c, d or e, the start point that is open); /abs.css draws
   the route of that start point, lights the devices it reaches in order
   (--ta .. --td carry the times) and shows their step numbers. Every
   system keeps its name in view, dimmed; the route lights its own. The
   VPN access stands in the corner of the server room, and the VORNAC
   platform reaches it from outside on the left over a connection, as in
   the figures of the ways section. The racks stand in two rows spread over
   the server room, the backups in a room of their own, and the routes also
   reach workstations in the open office and in accounting (André
   2026-12-11). On-Premises Device and platform carry the V of the logo on their
   lids.
   e (own scenario) has no route: the start points glow instead.
   The start point c (a workstation in accounting, taken over) is open when
   the page loads (André 2026-12-11); without JavaScript the figure keeps
   data-active="c".

   The SVG is aria-hidden; the figure carries the accessible description,
   and the steps themselves are text in the start points next to it. #}
{% set PLAN = {
  de: {
    figure: "Angriffspfade in einem gezeichneten Büro: vom Startpunkt über die erreichten Systeme bis zum Ziel.",
    server: "Serverraum", meeting: "Besprechung", accounting: "Buchhaltung",
    corridor: "Flur", reception: "Empfang", office: "Großraumbüro",
    n_dev: "On-Premises Device", n_dev_1: "On-Premises", n_dev_2: "Device", n_ws: "Arbeitsplatz", n_acc: "Arbeitsplatz",
    n_dc01: "DC01", n_dc02: "DC02", n_ca: "Zertifikatsdienst", n_sap: "SAP", n_app: "App-Server",
    n_backup: "Backup-Server", n_backups: "Backups", n_file: "Dateiserver", n_share: "Filesharing",
    n_jump: "Verwaltungsserver", n_vpn: "VPN-Zugang"
  },
  en: {
    figure: "Attack routes through a drawn office: from the start point across the systems reached to the target.",
    server: "Server room", meeting: "Meeting room", accounting: "Accounting",
    corridor: "Corridor", reception: "Reception", office: "Open office",
    n_dev: "On-Premises Device", n_dev_1: "On-Premises", n_dev_2: "Device", n_ws: "Workstation", n_acc: "Workstation",
    n_dc01: "DC01", n_dc02: "DC02", n_ca: "CA server", n_sap: "SAP", n_app: "App server",
    n_backup: "Backup server", n_backups: "Backups", n_file: "File server", n_share: "File sharing",
    n_jump: "Management server", n_vpn: "VPN access"
  }
} %}
{% set P = PLAN[locale] or PLAN.en %}
<figure class="abs-plan" data-abs-plan data-active="c" role="img" aria-label="{{ P.figure }}" data-no-crosslink>
  """

FOOTER = """
</figure>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HEADER + svg + FOOTER)

print("viewBox", round(minx), round(miny), round(W), round(Hh))
for s, r in routes.items():
    print(s, r["times"])
print("bytes", len(HEADER + svg + FOOTER))
