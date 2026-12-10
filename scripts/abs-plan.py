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

# inner walls
corridor_walls = {}
for a, b in [(0, 3.0), (3.8, 4.6), (5.4, 12.4), (13.2, 14)]:          # y = 3.5
    corridor_walls[a] = box(a, b, 3.5 - TI / 2, 3.5 + TI / 2, 0, H, "wall")
corridor_walls[0].extra = face_sign(1.5, 3.5 + TI / 2, "server")
corridor_walls[5.4].extra = face_sign(6.95, 3.5 + TI / 2, "meeting") + face_sign(10.5, 3.5 + TI / 2, "accounting")
for a, b in [(0, 1.0), (2.9, 6.3), (7.3, 10.6), (11.6, 14)]:          # y = 5
    box(a, b, 5 - TI / 2, 5 + TI / 2, 0, H, "wall")
box(4 - TI / 2, 4 + TI / 2, 0, 3.5 - TI / 2, 0, H, "wall")            # x = 4, server | meeting
box(8.5 - TI / 2, 8.5 + TI / 2, 0, 3.5 - TI / 2, 0, H, "wall")        # x = 8.5, meeting | accounting
box(4 - TI / 2, 4 + TI / 2, 5 + TI / 2, 9, 0, H, "wall")              # x = 4, reception | office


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


# server room: six racks, two rows
RACK = 0.62
racks = {}
for key, x0, y0 in [("dc", 0.55, 0.45), ("ca", 1.55, 0.45), ("backup", 2.55, 0.45),
                    ("file", 0.55, 2.05), ("app", 1.55, 2.05), ("jump", 2.55, 2.05)]:
    b = box(x0, x0 + RACK, y0, y0 + RACK, 0, 1.1, "rack")
    b.extra = dots_on_front(b, [0.92, 0.78, 0.64])
    racks[key] = b
# VPN gateway on the left wall of the server room
gw = box(0.0, 0.32, 1.45, 1.95, 0.28, 0.6, "gate")

# meeting room: table, chairs, the Field Device and its cable
box(5.0, 7.8, 1.0, 2.5, 0, 0.4, "table")
for x0, y0 in [(5.35, 0.45), (6.35, 0.45), (5.35, 2.68), (6.35, 2.68), (7.25, 2.68)]:
    box(x0, x0 + 0.42, y0, y0 + 0.42, 0, 0.26, "chair")
dev = box(7.0, 7.5, 1.15, 1.65, 0.4, 0.74, "device")
lx, ly = proj(7.38, 1.65, 0.58)
dev.extra = (f'<ellipse class="abs-led-halo" cx="{lx:.1f}" cy="{ly:.1f}" rx="9" ry="9" filter="url(#absSoft)"/>'
             f'<ellipse class="abs-led" cx="{lx:.1f}" cy="{ly:.1f}" rx="2.2" ry="2.6"/>')

# accounting: four desks
DESKS_ACC = [(9.1, 0.6), (11.3, 0.6), (9.1, 2.0), (11.3, 2.0)]
# open office: two rows of five desks
DESKS_OFF = [(x, y) for y in (5.6, 7.4) for x in (4.8, 6.8, 8.8, 10.8, 12.5)]
monitors = {}
for (x0, y0) in DESKS_ACC + DESKS_OFF:
    box(x0, x0 + 1.3, y0, y0 + 0.7, 0, 0.38, "desk")
    m = box(x0 + 0.4, x0 + 0.9, y0 + 0.08, y0 + 0.15, 0.38, 0.7, "screen")
    monitors[(x0, y0)] = m
    box(x0 + 0.45, x0 + 0.85, y0 + 0.85, y0 + 1.25, 0, 0.24, "chair")

# reception counter (L) and a printer in the corridor
box(0.9, 3.0, 6.2, 6.7, 0, 0.6, "counter")
box(2.5, 3.0, 6.7, 7.6, 0, 0.6, "counter")
box(13.3, 13.85, 3.8, 4.3, 0, 0.5, "printer")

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
    "server":     (0, 4 - TI / 2, 0, 3.5 - TI / 2),
    "meeting":    (4 + TI / 2, 8.5 - TI / 2, 0, 3.5 - TI / 2),
    "accounting": (8.5 + TI / 2, 14, 0, 3.5 - TI / 2),
    "corridor":   (0, 14, 3.5 + TI / 2, 5 - TI / 2),
    "reception":  (0, 4 - TI / 2, 5 + TI / 2, 9),
    "office":     (4 + TI / 2, 14, 5 + TI / 2, 9),
}
ROOM_LABEL_AT = {"reception": (2.0, 8.2)}

# ------------------------------------------------------------- route nodes
def top_of(b):
    return ((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2, b.z1)


ws = monitors[(6.8, 5.6)]
wsc = monitors[(10.8, 7.4)]
NODES = {
    "dev": top_of(dev),
    "ws": top_of(ws),
    "wsc": top_of(wsc),
    "gw": top_of(gw),
    "vpn": (-2.7, (gw.y0 + gw.y1) / 2, PZ),
}
for k, b in racks.items():
    NODES[k] = top_of(b)

# label placement per node: (dx, dy, anchor)
LABEL_AT = {
    "dev": (16, 4, "start"), "ws": (14, 2, "start"), "wsc": (14, 2, "start"),
    "dc": (-14, 2, "end"), "ca": (-4, -50, "middle"), "backup": (14, 2, "start"),
    "file": (-14, 2, "end"), "app": (-10, 26, "end"), "jump": (14, 6, "start"),
    "gw": (0, 0, "middle"), "vpn": (0, 26, "middle"),
}

SCENARIOS = {
    # key: (nodes in order, routing between consecutive nodes, step nodes)
    "a": (["dev", "ws", "file", "dc"], ["yx", "xy", "yx"], ["ws", "file", "dc"]),
    "b": (["vpn", "gw", "app", "backup", "dc"], ["xy", "xy", "xy", "xy"], ["app", "backup", "dc"]),
    "c": (["wsc", "ca", "dc", "file"], ["xy", "xy", "yx"], ["ca", "dc", "file"]),
    "d": (["vpn", "gw", "jump", "backup"], ["xy", "xy", "yx"], ["jump", "backup"]),
}
ROOM_OF = {"dev": "meeting", "ws": "office", "wsc": "office", "gw": "server", "dc": "server",
           "ca": "server", "backup": "server", "file": "server", "app": "server", "jump": "server"}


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
            if abs(x - px) > 1e-6:
                pts.append((x, py, PZ))
        else:
            if abs(y - py) > 1e-6:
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


# ------------------------------------------------------------- assemble
parts = []
corner_pts = [p for b in boxes for p in b.corners()] + [proj(*NODES["vpn"])]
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

# cable from the socket to the Field Device
sx0, sy0 = proj(7.25, 0.0, 0.18)
sx1, sy1 = proj(7.25, 1.15, 0.5)
cx_, cy_ = proj(7.25, 0.6, 0.02)
cable = '<path class="abs-cable" d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f"/>' % (sx0, sy0, cx_, cy_, sx1, sy1)
socket = poly([proj(7.12, 0.0, 0.1), proj(7.38, 0.0, 0.1), proj(7.38, 0.0, 0.26), proj(7.12, 0.0, 0.26)], "abs-socket")

# boxes in depth order; the cable goes in right before the device
for b in depth_sort(boxes):
    if b is dev:
        parts.append(socket + cable + start_ring("dev", dev))
    if b is wsc:
        parts.append(start_ring("wsc", wsc, 0.46))
    parts.append(box_svg(b))


# the VPN access outside the building
vx, vy = proj(*NODES["vpn"])
cls, st = on_attrs("vpn")
parts.append('<g class="abs-vpn %s is-start-e" style="%s"><circle class="abs-vpn-ring" cx="%.1f" cy="%.1f" r="13"/><circle class="abs-vpn-core" cx="%.1f" cy="%.1f" r="5"/></g>' % (
    " ".join(cls), ";".join(st), vx, vy, vx, vy))

# routes: glow, line, travelling pulse
parts.append('<g class="abs-routes">')
for s, r in routes.items():
    parts.append('<path class="abs-route-glow" data-s="%s" pathLength="1000" d="%s" filter="url(#absSoft)"/>' % (s, r["d"]))
    parts.append('<path class="abs-route" data-s="%s" pathLength="1000" d="%s"/>' % (s, r["d"]))
    parts.append('<path class="abs-route-pulse" data-s="%s" pathLength="1000" d="%s"/>' % (s, r["d"]))
parts.append("</g>")

# node marks where the route touches a device (lit in order)
parts.append('<g class="abs-hits">')
for key in ("dev", "ws", "wsc", "gw", "dc", "ca", "backup", "file", "app", "jump"):
    cls, st = on_attrs(key)
    if not cls:
        continue
    x, y, z = NODES[key]
    cx, cy = proj(x, y, z)
    parts.append('<circle class="abs-hit %s" style="%s" cx="%.1f" cy="%.1f" r="4.2"/>' % (" ".join(cls), ";".join(st), cx, cy))
parts.append("</g>")

# labels with their step numbers: one group per node, one number per scenario
TAG_AT = {
    # node: (dx, dy of the number from the node top, side of the text)
    "dev": (15, 0, "r"), "ws": (13, 0, "r"), "wsc": (13, 0, "r"),
    "dc": (-13, 0, "l"), "file": (-13, 0, "l"), "ca": (0, -34, "r"),
    "backup": (13, 0, "r"), "app": (9, 25, "r"), "jump": (13, 4, "r"),
    "vpn": (-8, 0, "l"),
}
parts.append('<g class="abs-tags">')
for key, (dx, dy, side) in TAG_AT.items():
    cls, st = on_attrs(key)
    starts = [s for s, r in routes.items() if r["seq"][0] == key]
    if key in ("dev", "wsc", "vpn"):
        starts.append("e")
        cls.append("is-start-e")
    if key in ("dev", "vpn"):
        cls.append("is-way")
    x, y, z = NODES[key]
    nx, ny = proj(x, y, z)
    bx, by = nx + dx, ny + dy
    inner = []
    for s, r in routes.items():
        if key in r["steps"]:
            n = r["steps"].index(key) + 1
            inner.append('<g class="abs-num" data-s="%s"><circle cx="%.1f" cy="%.1f" r="8.5"/><text x="%.1f" y="%.1f" text-anchor="middle">%d</text></g>' % (s, bx, by, bx, by + 0.6, n))
    if starts and key != "vpn":
        inner.append('<circle class="abs-num-start" data-s="%s" cx="%.1f" cy="%.1f" r="5.5"/>' % (" ".join(starts), bx, by))
    tx = bx + 13 if side == "r" else bx - 13
    anchor = "start" if side == "r" else "end"
    inner.append('<text class="abs-tag-text" x="%.1f" y="%.1f" text-anchor="%s">{{ P.n_%s }}</text>' % (tx, by + 0.6, anchor, key))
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
   (--ta .. --td carry the times) and shows their labels and step numbers.
   e (own scenario) has no route: the start points glow instead.
   Without JavaScript the figure keeps data-active="a".

   The SVG is aria-hidden; the figure carries the accessible description,
   and the steps themselves are text in the start points next to it. #}
{% set PLAN = {
  de: {
    figure: "Beispielpfade in einem gezeichneten Büro: vom Startpunkt über die erreichten Systeme bis zum Ziel. Die Zeichnung zeigt Techniken, keine Befunde eines Kunden.",
    server: "Serverraum", meeting: "Besprechung", accounting: "Buchhaltung",
    corridor: "Flur", reception: "Empfang", office: "Großraumbüro",
    n_dev: "Field Device", n_ws: "Arbeitsplatz", n_wsc: "Arbeitsplatz",
    n_dc: "Domain Controller", n_ca: "Zertifikatsdienst", n_backup: "Backup-Server",
    n_file: "Dateiserver", n_app: "App-Server", n_jump: "Verwaltungsserver", n_vpn: "VPN-Zugang",
    caption: "Beispielpfade. Die Zeichnung zeigt Techniken, keine Befunde eines Kunden."
  },
  en: {
    figure: "Example routes through a drawn office: from the start point across the systems reached to the target. The drawing shows techniques, not findings from a customer.",
    server: "Server room", meeting: "Meeting room", accounting: "Accounting",
    corridor: "Corridor", reception: "Reception", office: "Open office",
    n_dev: "Field Device", n_ws: "Workstation", n_wsc: "Workstation",
    n_dc: "Domain controller", n_ca: "Certificate services", n_backup: "Backup server",
    n_file: "File server", n_app: "App server", n_jump: "Management server", n_vpn: "VPN access",
    caption: "Example routes. The drawing shows techniques, not findings from a customer."
  }
} %}
{% set P = PLAN[locale] or PLAN.en %}
<figure class="abs-plan" data-abs-plan data-active="a" role="img" aria-label="{{ P.figure }}" data-no-crosslink>
  """

FOOTER = """
  <figcaption class="abs-plan-cap" aria-hidden="true">{{ P.caption }}</figcaption>
</figure>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HEADER + svg + FOOTER)

print("viewBox", round(minx), round(miny), round(W), round(Hh))
for s, r in routes.items():
    print(s, r["times"])
print("bytes", len(HEADER + svg + FOOTER))
