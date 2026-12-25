#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""cage_v11.py -- 9 winding cages that hold the v11 ribs on a wooden board while a coil is wound,
plus the 1:1 placement template (4 x A4), face A up and turned over.

Pocket 0.10 mm clear per side, floor 2.5, walls 3.5, total height 6.0 mm.
Fixed with 2 wood screws per cage: 3.5 x 16, 90 degree countersunk.
The node number is engraved on the rim-end wall.

Run (from hardware/cages, needs cadquery):  python cage_v11.py
"""
import math, os, sys
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ribs"))
import rib_spacer_v11 as R

VER = "v11"
OUT = HERE
CLEAR = 0.10
WALL = 3.0
FLOOR = 2.5
WALL_H = 3.5
H_TOTAL = FLOOR + WALL_H
SCREW_D = 3.8
HEAD_D = 7.0
HEAD_H = (HEAD_D - 3.5) / 2          # 90 deg countersink, 1.75
RELIEF_D = 7.4
SCREW_X0 = 65.0                      # inner screw (along the rib); outer one = rib_xs(n)[1] - 8.0

def screw_xs(n):
    return (SCREW_X0, R.rib_xs(n)[1] - 8.0)

def outline(off, z0, h, xa0, xb0):
    """Rib outline offset by `off`, as a solid from z0 to z0+h (rib frame)."""
    xa, xb = xa0 - off, xb0 + off
    hw = lambda x: R.W(x) / 2 + off
    pts = [(xa - 3, -hw(xa - 3)), (xb + 3, -hw(xb + 3)), (xb + 3, hw(xb + 3)), (xa - 3, hw(xa - 3))]
    slab = cq.Workplane("XY").workplane(offset=z0).polyline(pts).close().extrude(h)
    ring = cq.Workplane("XY").workplane(offset=z0 - 1).circle(xb).circle(xa).extrude(h + 2)
    return slab.intersect(ring)

def build_cage(n):
    xa0, xb0 = R.rib_xs(n)
    body = outline(CLEAR + WALL, 0, H_TOTAL, xa0, xb0)
    body = body.cut(outline(CLEAR, FLOOR, H_TOTAL, xa0, xb0))
    for x in screw_xs(n):
        body = body.cut(cq.Workplane("XY").workplane(offset=FLOOR).center(x, 0)
                        .circle(RELIEF_D / 2).extrude(H_TOTAL))
        body = body.cut(cq.Workplane("XY").workplane(offset=-1).center(x, 0)
                        .circle(SCREW_D / 2).extrude(FLOOR + 2))
        cone = cq.Solid.makeCone(SCREW_D / 2, HEAD_D / 2 + 0.1, HEAD_H + 0.1,
                                 pnt=cq.Vector(x, 0, FLOOR - HEAD_H), dir=cq.Vector(0, 0, 1))
        body = body.cut(cq.Workplane().add(cone))
    # keep 1 mm between neighbouring cages: clip to the 40 deg sector of this rib,
    # 0.5 mm inside each bisector plane (only bites near the bore, where the cages of
    # a rib set that reaches far into the bore would otherwise touch)
    half = math.radians(20.0); d = 0.5 / math.cos(half); L = 250.0
    x0 = d / math.tan(half)
    sector = (cq.Workplane("XY").workplane(offset=-1)
              .polyline([(x0, 0), (L, L * math.tan(half) - d), (L, -(L * math.tan(half) - d))])
              .close().extrude(H_TOTAL + 2))
    body = body.intersect(sector)
    # node number engraved in the rim-end wall top (reads from outside the coil)
    xw = xb0 + CLEAR + WALL / 2
    txt = (cq.Workplane("XY").workplane(offset=H_TOTAL - 0.6).center(xw, 0)
           .text(str(n), 2.4, 1.0, kind="bold", halign="center", valign="center")
           .rotate((xw, 0, 0), (xw, 0, 1), 90))
    body = body.cut(txt)
    return body

def placed(body, n):
    return body.rotate((0, 0, 0), (0, 0, 1), math.degrees(R.node_az(n)))

def footprint(n, npts=40):
    """Outer outline polygon of the cage bottom in coil coordinates."""
    off = CLEAR + WALL
    xa0, xb0 = R.rib_xs(n)
    xa, xb = xa0 - off, xb0 + off
    hw = lambda x: R.W(x) / 2 + off
    def arc(rad, y0, y1):
        return [(math.sqrt(rad ** 2 - y ** 2), y) for y in
                [y0 + (y1 - y0) * i / npts for i in range(npts + 1)]]
    # corners: intersection of taper line with arc (iterate)
    def corner(rad, sgn):
        x = rad
        for _ in range(20):
            y = sgn * hw(x)
            x = math.sqrt(rad ** 2 - y ** 2)
        return x, y
    ca_l, ca_r = corner(xa, -1), corner(xa, +1)
    cb_l, cb_r = corner(xb, -1), corner(xb, +1)
    poly = arc(xa, ca_r[1], ca_l[1])                    # bore arc, + to -
    poly += [cb_l] + arc(xb, cb_l[1], cb_r[1])[1:] + [ca_r]
    # same sector clip as build_cage (0.5 mm inside the +-20 deg bisectors)
    t, d = math.tan(math.radians(20.0)), 0.5 / math.cos(math.radians(20.0))
    poly = [(x, math.copysign(min(abs(y), x * t - d), y)) for x, y in poly]
    a = R.node_az(n)
    c, s = math.cos(a), math.sin(a)
    return [(x * c - y * s, x * s + y * c) for x, y in poly]

def to_coil(n, x, y=0.0):
    a = R.node_az(n)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)

def template_pdf(path, mirror=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    MM = 1 / 25.4
    PW, PH = 210, 297
    # each page shows one quadrant + OVL mm across the centre lines
    OVL = 12
    EXT = 160
    VW, VH = EXT + OVL, EXT + OVL        # 172 x 172 mm drawing window
    quads = [("1 top-left", (-EXT, OVL), (-OVL, EXT)), ("2 top-right", (-OVL, EXT), (-OVL, EXT)),
             ("3 bottom-left", (-EXT, OVL), (-EXT, OVL)), ("4 bottom-right", (-OVL, EXT), (-EXT, OVL))]
    polys = {n: footprint(n) for n in R.NODES}
    fl = lambda x, y: (x, -y) if mirror else (x, y)      # mirror about the horizontal centre line
    with PdfPages(path) as pdf:
        for name, (x0, x1), (y0, y1) in quads:
            fig = plt.figure(figsize=(PW * MM, PH * MM))
            left, bottom = (PW - VW) / 2, 70
            ax = fig.add_axes([left / PW, bottom / PH, VW / PW, VH / PH])
            ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
            ax.axis("off")
            ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, lw=0.3, ls=":"))
            # overlap band shading
            ax.axvspan(-OVL, OVL, color="0.93", zorder=0)
            ax.axhspan(-OVL, OVL, color="0.93", zorder=0)
            for n, poly in polys.items():
                pp = [fl(x, y) for x, y in poly]
                xs, ys = zip(*(pp + [pp[0]]))
                ax.plot(xs, ys, "k-", lw=0.35)
                for sx in screw_xs(n):
                    cx, cy = fl(*to_coil(n, sx))
                    ax.add_patch(plt.Circle((cx, cy), HEAD_D / 2, fill=False, lw=0.25, color="0.4"))
                    ax.add_patch(plt.Circle((cx, cy), SCREW_D / 2, fill=False, lw=0.25))
                    ax.plot([cx - 2.5, cx + 2.5], [cy, cy], "k-", lw=0.2)
                    ax.plot([cx, cx], [cy - 2.5, cy + 2.5], "k-", lw=0.2)
                lx, ly = fl(*to_coil(n, 105))
                rot = math.degrees(R.node_az(n)) - 90
                if mirror:
                    rot = -rot
                ax.text(lx, ly, f"{n}", fontsize=11, ha="center", va="center", weight="bold",
                        rotation=rot,
                        bbox=dict(fc="white", ec="none", pad=0.3))
                # rib centre line (thin, dashed)
                p0, p1 = fl(*to_coil(n, R.rib_xs(n)[0] - 6)), fl(*to_coil(n, R.rib_xs(n)[1] + 6))
                ax.plot([p0[0], p1[0]], [p0[1], p1[1]], "-", color="0.6", lw=0.15, dashes=(4, 2))
            # registration: coil centre + crosses on the axes
            for (cx, cy) in [(0, 0), (0, 120), (0, -120), (120, 0), (-120, 0), (0, 60), (0, -60), (60, 0), (-60, 0)]:
                ax.plot([cx - 5, cx + 5], [cy, cy], "r-", lw=0.3)
                ax.plot([cx, cx], [cy - 5, cy + 5], "r-", lw=0.3)
                ax.add_patch(plt.Circle((cx, cy), 2, fill=False, lw=0.3, color="r"))
            ax.add_patch(plt.Circle((0, 0), R.EYE_R, fill=False, lw=0.2, color="0.5", ls="--"))
            ax.add_patch(plt.Circle((0, 0), R.RIM_R, fill=False, lw=0.2, color="0.5", ls="--"))
            side = "FLIPPED (face B up)" if mirror else "face A up"
            fig.text(0.5, (PH - 12) / PH, f"TFTR-GoldenTorus coil - {VER} rib cage template - {side} - page {name}",
                     ha="center", fontsize=10, weight="bold")
            fig.text(0.5, (PH - 19) / PH,
                     "PRINT AT 100 % / ACTUAL SIZE (no 'fit to page'). Check the 100 mm bar before use.",
                     ha="center", fontsize=8)
            fig.text(0.5, (PH - 25) / PH,
                     "Tape pages on the red crosses (grey = overlap). Coil centre = red cross at the corner. "
                     "Outlines = cage bottoms, crosses = screw centres (3.5x16, 90 deg csk).",
                     ha="center", fontsize=6.5)
            foot = ("Coil TURNED OVER for the second conductor: face B up (face A down). Mirror of the face-A "
                    "template about the horizontal centre line; node order reversed."
                    if mirror else
                    "Ribs go in with the numbered face (face A) UP. "
                    "Number in the outline = node = number engraved on the cage.")
            fig.text(0.5, (PH - 30) / PH, foot, ha="center", fontsize=6.5)
            # 100 mm scale bar in page coordinates
            sb = fig.add_axes([20 / PW, 30 / PH, 100 / PW, 8 / PH])
            sb.set_xlim(0, 100); sb.set_ylim(0, 8); sb.axis("off")
            sb.plot([0, 100], [2, 2], "k-", lw=0.8)
            for t in range(0, 101, 10):
                sb.plot([t, t], [2, 4 if t % 50 else 6], "k-", lw=0.5)
            sb.text(50, 6.5, "100 mm", ha="center", fontsize=7)
            sb2 = fig.add_axes([150 / PW, 20 / PH, 8 / PW, 50 / PH])
            sb2.set_xlim(0, 8); sb2.set_ylim(0, 50); sb2.axis("off")
            sb2.plot([2, 2], [0, 50], "k-", lw=0.8)
            for t in range(0, 51, 10):
                sb2.plot([2, 4], [t, t], "k-", lw=0.5)
            sb2.text(5, 25, "50 mm", rotation=90, va="center", fontsize=7)
            pdf.savefig(fig)
            plt.close(fig)

def main():
    for d in ("step", "stl", "template"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    cages = {}
    for n in R.NODES:
        c = build_cage(n)
        v = c.val()
        cages[n] = c
        # checks: floor under pocket, wall present, screw head flush cavity
        ins = lambda x, y, z: v.isInside(cq.Vector(x, y, z), 1e-4)
        ok = dict(
            floor=ins(100, 0, FLOOR / 2),
            pocket_open=not ins(100, 0, FLOOR + 0.5),
            wall=ins(100, R.W(100) / 2 + CLEAR + WALL / 2, H_TOTAL - 0.2),
            hole=not ins(SCREW_X0, 0, 0.2),
            csk_top=not ins(SCREW_X0 + HEAD_D / 2 - 0.1, 0, FLOOR - 0.02),
            csk_edge_flush=ins(SCREW_X0 + HEAD_D / 2 + 0.3, 0, FLOOR - 0.02),
        )
        print(f"cage {n}: valid {v.isValid()} solids {len(c.solids().vals())} vol {v.Volume():.0f} "
              f"bbox {v.BoundingBox().xlen:.2f}x{v.BoundingBox().ylen:.2f}x{v.BoundingBox().zlen:.2f} "
              f"checks {'OK' if all(ok.values()) else ok}")
        cq.exporters.export(c, os.path.join(OUT, "step", f"TFTR_cage_node{n}_{VER}.step"))
        cq.exporters.export(c, os.path.join(OUT, "stl", f"TFTR_cage_node{n}_{VER}.stl"),
                            tolerance=0.01, angularTolerance=0.1)
    # fit: the rib must sit inside its cage pocket without interference
    rib9 = R.build_rib(R.spiral_rhos_at_azimuth(R.node_az(9)), 9).translate(
        cq.Vector(0, 0, FLOOR - (R.Z_WIRE_B - R.H_SURF)))
    inter = cages[9].intersect(rib9)
    iv = sum(s.Volume() for s in inter.solids().vals()) if inter.solids().vals() else 0.0
    print(f"rib 9 in cage 9 interference volume: {iv:.4f} mm3")
    # neighbours must not collide
    worst = 0.0
    for n in R.NODES:
        m = n % 9 + 1
        a = placed(cages[n], n).intersect(placed(cages[m], m))
        vol = sum(s.Volume() for s in a.solids().vals()) if a.solids().vals() else 0.0
        worst = max(worst, vol)
    print(f"max neighbour cage overlap: {worst:.4f} mm3")
    # gap between neighbours at the bore end
    import itertools
    polys = {n: footprint(n) for n in R.NODES}
    def mind(p, q):
        return min(math.dist(a, b) for a in p for b in q)
    print("min gap between neighbouring cage bottoms: %.2f mm" %
          min(mind(polys[n], polys[n % 9 + 1]) for n in R.NODES))
    allp = [p for q in polys.values() for p in q]
    xs, ys = zip(*allp)
    print("template extents x %.1f..%.1f  y %.1f..%.1f" % (min(xs), max(xs), min(ys), max(ys)))
    template_pdf(os.path.join(OUT, "template", f"TFTR_cage_template_{VER}_4xA4.pdf"))
    template_pdf(os.path.join(OUT, "template", f"TFTR_cage_template_{VER}_4xA4_flipped.pdf"), mirror=True)
    print("templates written: face A + flipped (face B up)")

if __name__ == "__main__":
    main()
