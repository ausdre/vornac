#!/usr/bin/env python3
"""Draw the two small figures of the ABS page (/abs, /en/abs).

    python3 scripts/abs-figures.py

writes src/_includes/partials/abs-link-figure.njk (the On-Premises Device and its
connection to VORNAC, next to the switch) and abs-vpn-figure.njk (the way in
over VPN). Both are drawn in the isometric language of the hero plan
(scripts/abs-plan.py): 30 to the side and 17 down per unit, light from the
upper left, the amber LED as the only light of its own.

The On-Premises Device is a rounded appliance of brushed metal with the V of the
VORNAC logo on its lid. The platform of VORNAC (two server slabs) carries
the same V on its top. The V is the mark of the logo with its cut, taken
from logo-vornac-white.svg and logo-vornac-black.svg, laid onto the top
face in the perspective of the drawing (André 2026-12-11: a drawing of the
On-Premises Device with our V on it, never a plain V, never the word mark stuck
on top).
"""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTIALS = ROOT / "src" / "_includes" / "partials"

K = 17 / 30          # vertical share of one unit along u or v
SQ2 = math.sqrt(2)

# The V of the logo: outline, bounding box and the gradient that cuts the
# left stroke, all in the logo's own units.
V_PATH = "M0 0h50.1l67 126L187.09 0h49L114.06 207.74z"
V_W, V_H = 236.09, 207.74
V_CUT = ('x1="339.35" x2="339.35" y1="894.62" y2="1102.62" '
         'gradientTransform="matrix(.48429 -.87489 1.06616 .90262 -1217.88 -510.577)" '
         'gradientUnits="userSpaceOnUse"')


def f(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def P(o, u, v, z):
    """Screen point of plan point (u, v) at height z; o is the screen point of
    plan (0, 0) at height 0 (the back corner on the ground)."""
    return (o[0] + u - v, o[1] + K * (u + v) - z)


def pts(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def path(points, close=True):
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in points)
    return d + (" Z" if close else "")


def v_mark(id_, colour, mid, cx, cy, width, cls="", flat=False):
    """The V of the logo, centred on (cx, cy), width in screen units. Lying
    on a top face it keeps its width and is foreshortened by K in height."""
    s = width / V_W
    sy = s if flat else s * K
    stops = (f'<stop offset="0" stop-color="{colour}"/><stop offset=".26" stop-color="{colour}"/>'
             f'<stop offset=".52" stop-color="{colour}"/><stop offset=".7" stop-color="{colour}" stop-opacity="{mid}"/>'
             f'<stop offset=".88" stop-color="{colour}" stop-opacity="0"/><stop offset=".88" stop-color="{colour}"/>'
             f'<stop offset="1" stop-color="{colour}"/>')
    c = f' class="{cls}"' if cls else ""
    return (f'<g{c} transform="translate({f(cx)},{f(cy)}) scale({s:.5f},{sy:.5f}) translate({f(-V_W / 2)},{f(-V_H / 2)})">'
            f'<linearGradient id="{id_}" {V_CUT}>{stops}</linearGradient>'
            f'<path fill="url(#{id_})" d="{V_PATH}"/></g>')


# ---------------------------------------------------------------------------
# Rounded box (the On-Premises Device)
# ---------------------------------------------------------------------------

def outline(W, r, a0, a1, step=6):
    """Points of a square of side W with corner radius r, walking the outward
    normal from angle a0 to a1 (degrees; 0 points along +u, 90 along +v).
    Corners: -90..0 at (W-r, r), 0..90 at (W-r, W-r), 90..180 at (r, W-r),
    180..270 at (r, r). A straight side lies between two corners."""
    centres = {0: (W - r, r), 1: (W - r, W - r), 2: (r, W - r), 3: (r, r)}
    out = []
    q0 = math.floor((a0 + 90) / 90)
    q1 = math.ceil((a1 + 90) / 90)
    for q in range(q0, q1):
        lo = max(a0, q * 90 - 90)
        hi = min(a1, q * 90)
        if hi < lo:
            continue
        cu, cv = centres[q % 4]
        n = max(1, round((hi - lo) / step))
        for i in range(n + 1):
            a = math.radians(lo + (hi - lo) * i / n)
            out.append((cu + r * math.cos(a), cv + r * math.sin(a)))
    return out


def device(o, W, r, h):
    """Return the SVG of the On-Premises Device and the anchor points the figure
    needs (LED, LAN port, USB slot, start of the connection)."""
    top_all = [P(o, u, v, h) for u, v in outline(W, r, -90, 270)]
    front = outline(W, r, -45, 135)                      # right silhouette .. front .. left silhouette
    rim = [P(o, u, v, h) for u, v in front]
    base = [P(o, u, v, 0) for u, v in front]
    side = list(reversed(rim)) + base                    # left top .. right top, right bottom .. left bottom
    side = [P(o, u, v, h) for u, v in reversed(front)] + [P(o, u, v, 0) for u, v in front]

    xl = min(p[0] for p in top_all)
    xr = max(p[0] for p in top_all)
    yt = min(p[1] for p in top_all)
    yb = max(p[1] for p in base)
    span = xr - xl

    def at(x):
        return f"{(x - xl) / span:.3f}"

    # Where the flat faces and the rounded corners sit on screen.
    x_left_face = P(o, r, W, 0)[0]
    x_front_l = P(o, W - r, W, 0)[0]
    x_front_r = P(o, W, W - r, 0)[0]
    x_right_face = P(o, W, r, 0)[0]

    cx, cy = P(o, W / 2, W / 2, h)

    svg = []
    svg.append(
        f'<linearGradient id="absFdSide" gradientUnits="userSpaceOnUse" x1="{f(xl)}" y1="0" x2="{f(xr)}" y2="0">'
        f'<stop offset="0" stop-color="#a7adb7"/>'
        f'<stop offset="{at(x_left_face)}" stop-color="#cfd3da"/>'
        f'<stop offset="{at(x_front_l)}" stop-color="#c3c8d0"/>'
        f'<stop offset="{at((x_front_l + x_front_r) / 2)}" stop-color="#aab0ba"/>'
        f'<stop offset="{at(x_front_r)}" stop-color="#8e95a0"/>'
        f'<stop offset="{at(x_right_face)}" stop-color="#848b96"/>'
        f'<stop offset="1" stop-color="#6c737e"/></linearGradient>')
    svg.append(
        f'<linearGradient id="absFdDepth" gradientUnits="userSpaceOnUse" x1="0" y1="{f(rim[0][1] - 4)}" x2="0" y2="{f(yb)}">'
        f'<stop offset="0" stop-color="#0e1116" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="#0e1116" stop-opacity=".28"/></linearGradient>')
    svg.append(
        f'<linearGradient id="absFdTop" gradientUnits="userSpaceOnUse" x1="{f(xl)}" y1="{f(yt)}" x2="{f(xr)}" y2="{f(max(p[1] for p in rim))}">'
        f'<stop offset="0" stop-color="#fafbfc"/><stop offset=".55" stop-color="#eceef2"/>'
        f'<stop offset="1" stop-color="#dadee4"/></linearGradient>')

    shapes = []
    shapes.append(f'<path class="abs-fd-side" d="{path(side)}"/>')
    shapes.append(f'<path class="abs-fd-depth" d="{path(side)}"/>')
    shapes.append(f'<path class="abs-fd-top" d="{path(top_all)}"/>')
    shapes.append(f'<path class="abs-fd-rim" d="{path(rim, close=False)}"/>')
    shapes.append(f'<path class="abs-fd-base" d="{path(base, close=False)}"/>')
    seam = [P(o, u, v, h - 3.2) for u, v in front]
    shapes.append(f'<path class="abs-fd-seam" d="{path(seam, close=False)}"/>')

    # The V on the lid, set like a print on the metal.
    shapes.append(v_mark("absFdV", "#0e1116", ".2", cx, cy + 2.5, W * 0.84, cls="abs-fd-v"))

    # LAN port on the left face, near the back.
    pu, pz = r + 5, h * 0.42
    port = [P(o, pu, W, pz + 3.2), P(o, pu + 5.5, W, pz + 3.2), P(o, pu + 5.5, W, pz), P(o, pu, W, pz)]
    shapes.append(f'<polygon class="abs-fd-port" points="{pts(port)}"/>')

    # USB slot on the right face.
    sv0, sv1, sz = W * 0.38, W * 0.54, h * 0.52
    slot = [P(o, W, sv0, sz + 1.6), P(o, W, sv1, sz + 1.6), P(o, W, sv1, sz), P(o, W, sv0, sz)]
    shapes.append(f'<polygon class="abs-fd-slot" points="{pts(slot)}"/>')

    # RJ45 plug in the port, sticking out of the left face along +v.
    a0, a1, z0, z1, out_ = pu + 0.6, pu + 4.9, pz + 0.5, pz + 2.9, 4.5
    plug_top = [P(o, a0, W, z1), P(o, a1, W, z1), P(o, a1, W + out_, z1), P(o, a0, W + out_, z1)]
    plug_side = [P(o, a1, W, z1), P(o, a1, W + out_, z1), P(o, a1, W + out_, z0), P(o, a1, W, z0)]
    plug_end = [P(o, a0, W + out_, z1), P(o, a1, W + out_, z1), P(o, a1, W + out_, z0), P(o, a0, W + out_, z0)]
    plug = (f'<g class="abs-fd-plug"><polygon class="abs-fd-plug-s" points="{pts(plug_side)}"/>'
            f'<polygon class="abs-fd-plug-e" points="{pts(plug_end)}"/>'
            f'<polygon class="abs-fd-plug-t" points="{pts(plug_top)}"/></g>')

    anchors = {
        "plug": plug,
        "cable": P(o, (a0 + a1) / 2, W + out_, (z0 + z1) / 2),
        "led": P(o, W - r - 5, W, h * 0.3),
        "port": P(o, pu + 2.75, W, pz + 1.6),
        "usb": (sv0, sv1, sz),
        "start": P(o, W - 18, 20, h),
        "shadow": (cx, yb + 1),
        "span": span,
    }
    return svg, shapes, anchors


def usb_stick(o, W, sv0, sv1, sz):
    """A stick in the USB slot, sticking out of the right face along +u."""
    a, b = sv0 + 0.9, sv1 - 0.9
    z0, z1 = sz - 0.9, sz + 2.5
    u0, u1 = W, W + 15
    top = [P(o, u0, a, z1), P(o, u1, a, z1), P(o, u1, b, z1), P(o, u0, b, z1)]
    side = [P(o, u0, b, z1), P(o, u1, b, z1), P(o, u1, b, z0), P(o, u0, b, z0)]
    end = [P(o, u1, a, z1), P(o, u1, b, z1), P(o, u1, b, z0), P(o, u1, a, z0)]
    return (f'<g class="abs-lf-usb">'
            f'<polygon class="abs-usb-side" points="{pts(side)}"/>'
            f'<polygon class="abs-usb-end" points="{pts(end)}"/>'
            f'<polygon class="abs-usb-top" points="{pts(top)}"/>'
            f'</g>')


# ---------------------------------------------------------------------------
# Server slabs (the VORNAC platform)
# ---------------------------------------------------------------------------

def rack(top, W, slab, gap, v_id, cls):
    """Two slabs; top is the screen point of the back corner of the top face."""
    zt = 2 * slab + gap
    o = (top[0], top[1] + zt)
    out = [f'<g class="{cls}">']
    for z0, z1 in ((0, slab), (slab + gap, zt)):
        left = [P(o, 0, W, z1), P(o, W, W, z1), P(o, W, W, z0), P(o, 0, W, z0)]
        right = [P(o, W, W, z1), P(o, W, 0, z1), P(o, W, 0, z0), P(o, W, W, z0)]
        out.append(f'<polygon class="abs-rk-l" points="{pts(left)}"/>')
        out.append(f'<polygon class="abs-rk-r" points="{pts(right)}"/>')
        for u in (W * 0.22, W * 0.38):
            x, y = P(o, u, W, (z0 + z1) / 2)
            out.append(f'<circle class="abs-rk-led" cx="{f(x)}" cy="{f(y)}" r="1.3"/>')
    face = [P(o, 0, 0, zt), P(o, W, 0, zt), P(o, W, W, zt), P(o, 0, W, zt)]
    out.append(f'<polygon class="abs-rk-t" points="{pts(face)}"/>')
    out.append(f'<polyline class="abs-rk-e" points="{pts([P(o, 0, W, zt), P(o, W, W, zt), P(o, W, 0, zt)])}"/>')
    cx, cy = P(o, W / 2, W / 2, zt)
    out.append(v_mark(v_id, "#fff", ".04", cx, cy + 1.5, W * 0.98, cls="abs-rk-v"))
    out.append("</g>")
    return "\n    ".join(out)


LOCK = ('<g class="abs-lf-lock" transform="translate({x},{y})">\n'
        '    <path d="M-5,0 V-4 A5,5 0 0 1 5,-4 V0"/>\n'
        '    <rect x="-7.5" y="0" width="15" height="11" rx="2"/>\n'
        '  </g>')


def bezier_mid(p0, p1, p2, p3):
    return tuple(0.125 * a + 0.375 * b + 0.375 * c + 0.125 * d for a, b, c, d in zip(p0, p1, p2, p3))


def link_figure():
    W, r, h = 62, 13, 26
    o = (112, 52)
    defs, shapes, an = device(o, W, r, h)

    # The VORNAC platform on the right, further back than the device.
    rk_top = (308, 30)
    rk_w = 24
    rk = rack(rk_top, rk_w, 10, 3, "absLfRackV", "abs-lf-remote")

    # Connection: from the lid to the upper slab of the platform.
    p0 = an["start"]
    p3 = (rk_top[0] - rk_w - 2, rk_top[1] + rk_w * K + 5)
    p1 = (p0[0] + 40, 6)
    p2 = (p3[0] - 34, 6)
    mid = bezier_mid(p0, p1, p2, p3)
    conn = f"M{f(p0[0])},{f(p0[1])} C{f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])} {f(p3[0])},{f(p3[1])}"

    led = an["led"]
    port = an["port"]
    sx, sy = an["shadow"]
    c0 = an["cable"]
    lan = (f"M{f(c0[0])},{f(c0[1])} C{f(c0[0] - 9)},{f(c0[1] + 5)} "
           f"{f(c0[0] - 15)},112 {f(c0[0] - 31)},112 H10")

    lines = [
        '<svg class="abs-link-figure" viewBox="0 0 360 132" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">',
        '  <defs>',
        '    <filter id="absLfSoft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.8"/></filter>',
        '    <filter id="absLfShadow" x="-30%" y="-150%" width="160%" height="400%"><feGaussianBlur stdDeviation="3.2"/></filter>',
        *("    " + d for d in defs),
        '  </defs>',
        f'  <ellipse class="abs-lf-shadow" cx="{f(sx)}" cy="{f(sy)}" rx="{f(an["span"] * 0.5)}" ry="7.5" filter="url(#absLfShadow)"/>',
        f'  <ellipse class="abs-lf-shadow" cx="{f(rk_top[0])}" cy="{f(rk_top[1] + 2 * rk_w * K + 23 + 3)}" rx="{f(rk_w * 1.1)}" ry="4.5" filter="url(#absLfShadow)"/>',
        f'  <path class="abs-lf-tunnel-glow" d="{conn}" filter="url(#absLfSoft)"/>',
        f'  <path class="abs-lf-tunnel" d="{conn}"/>',
        '  <rect class="abs-lf-port" x="2" y="106" width="8" height="12" rx="1.5"/>',
        '  <g class="abs-lf-device">',
        *("    " + s for s in shapes),
        f'    <ellipse class="abs-led-halo" cx="{f(led[0])}" cy="{f(led[1])}" rx="5" ry="5" filter="url(#absLfSoft)"/>',
        f'    <ellipse class="abs-led" cx="{f(led[0])}" cy="{f(led[1])}" rx="1.9" ry="2.3"/>',
        "    " + an["plug"],
        '  </g>',
        f'  <path class="abs-lf-lan" d="{lan}"/>',
        "  " + usb_stick(o, W, *an["usb"]),
        "  " + LOCK.format(x=f(mid[0]), y=f(mid[1] - 5.5)),
        "  " + rk,
        '</svg>',
    ]
    head = """{# GENERATED by scripts/abs-figures.py. Do not edit by hand.

   ABS page: the On-Premises Device and its connection to VORNAC, next to the
   switch "Verbindung zu VORNAC" / "Connection to VORNAC". The device is a
   rounded appliance of brushed metal with the V of the VORNAC logo on its
   lid and its amber LED on the front; the cable on the left goes into the
   customer's network. The connection runs as an amber dashed line with a
   lock to the VORNAC platform on the right (two server slabs, the same V
   on top). The switch is a checkbox placed before this figure; /abs.css
   reads its state with sibling selectors:
     on   the connection flows, the lock shows, the platform is lit
     off  the connection fades, the platform dims, a USB stick slides out
          of the device (the secure export of the report)
   No script. aria-hidden: the two state texts after the figure say it. #}
"""
    return head + "\n".join(lines) + "\n"


def vpn_figure():
    rk = rack((70, 38), 30, 14, 4, "absVfRackV", "abs-vf-rack")
    p0, p1, p2, p3 = (102, 60), (150, 18), (214, 26), (258, 90)
    conn = "M102,60 C150,18 214,26 258,90"
    lines = [
        '<svg class="abs-vpn-figure" viewBox="0 0 360 132" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">',
        '  <defs><filter id="absVfSoft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.8"/></filter></defs>',
        '  <ellipse class="abs-vf-shadow" cx="72" cy="112" rx="40" ry="7"/>',
        '  <ellipse class="abs-vf-shadow" cx="284" cy="124" rx="52" ry="7"/>',
        "  " + rk,
        '  <g class="abs-vf-house">',
        '    <polygon class="abs-vf-hl" points="238,69 282,94 282,120 238,95"/>',
        '    <polygon class="abs-vf-hr" points="282,94 326,69 326,95 282,120"/>',
        '    <polygon class="abs-vf-ht" points="282,44 326,69 282,94 238,69"/>',
        '    <polyline class="abs-vf-he" points="238,69 282,94 326,69"/>',
        '    <polygon class="abs-vf-door" points="255.6,89 264.4,94 264.4,110 255.6,105"/>',
        '  </g>',
        f'  <path class="abs-lf-tunnel-glow" d="{conn}" filter="url(#absVfSoft)"/>',
        f'  <path class="abs-lf-tunnel" d="{conn}"/>',
        "  " + LOCK.format(x="178", y="26"),
        '</svg>',
    ]
    head = """{# GENERATED by scripts/abs-figures.py. Do not edit by hand.

   ABS page: the way in over VPN, in the drawing language of the plan and of
   abs-link-figure.njk. Left the VORNAC platform as two server slabs with
   the V of the VORNAC logo on top, right the customer's building with its
   door, between them the VPN connection as an amber dashed line with a
   lock. Light ground (the VPN half of the split). aria-hidden: the text of
   the half says it. #}
"""
    return head + "\n".join(lines) + "\n"


if __name__ == "__main__":
    (PARTIALS / "abs-link-figure.njk").write_text(link_figure(), encoding="utf-8")
    (PARTIALS / "abs-vpn-figure.njk").write_text(vpn_figure(), encoding="utf-8")
    print("wrote abs-link-figure.njk and abs-vpn-figure.njk")
