#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""rib_spacer_v11.py -- the 9 printed ribs that hold one TFTR-GoldenTorus coil (version v11).

Each rib carries both wire faces back to back and sets every spacing (wire edge to wire edge):
  face A to face B 1.618 mm (phi), turn to turn 2.10 mm (pitch 3.50), 36 grooves at node 9.
First turn: inner wire edge on the phi^3 circle, diameter 42.36 mm.
Wire: enamelled copper, 1.40 mm over the enamel (sold as 1.3).  A 0.08 mm Kapton layer goes only
on the segments that sit in a groove, so the seat is 1.56 mm.  A 2 mm pinch band in the middle of
each groove is 0.07 mm tighter and grips the wire.
Print on the side in polypropylene.  The node number is engraved on the upper side face.

Run (from hardware/ribs, needs cadquery):
  python rib_spacer_v11.py          all 9 ribs, STEP + STL
  python rib_spacer_v11.py 9        check node 9 only, nothing written
  python rib_spacer_v11.py grip     grip coupon (4 pinch values)
"""

import math, json, os, sys
import cadquery as cq

OUT = os.path.dirname(os.path.abspath(__file__))
phi = (1 + 5 ** 0.5) / 2
STL_TOL, STL_ANG = 0.01, 0.16        # keeps each STL under the 10 MB GitHub viewer limit

# ---- wire / coil ----
D_BARE = 1.40                        # magnet wire over the enamel, measured (1.30 copper)
T_KAPTON = 0.08                      # measured Kapton thickness, only on the segments that seat in the grooves
D_S = D_BARE + 2 * T_KAPTON          # 1.56 = OD of a seated (Kapton-dressed) segment = seat size
R_WIRE = D_S / 2                     # 0.78 = seated segment radius
PINCH = 0.07                         # mm radial interference in the pinch band (set from the grip coupon)
BAND = 2.0                           # pinch band length along the groove (centre of the rib width)
GAP = 2.10                           # turn-to-turn gap, EDGE-TO-EDGE between adjacent bare 1.4 mm turns
PITCH = D_BARE + GAP                 # 3.50
P = PITCH / 2
BB_SPACING = D_BARE + phi             # 3.018 centre-centre -> BARE wire edge to BARE wire edge = phi = 1.618 (through the rib and between ribs); PP between the 1.56 seats 1.458
EYE_R = phi ** 3 * 10 / 2            # 21.18
RIM_R = phi ** 7 * 10 / 2            # 145.17 = coil wire outer radius (29 cm coil OD)
R0 = EYE_R + D_BARE / 2              # 21.88: first turn INNER wire edge (bare 1.4 wire) on the phi^3 circle, 4.236 cm edge to edge
N_TURNS = 36                         # winding reaches the 29 cm rim: last bare-wire outer edge R 145.08 (< rim 145.17)
R_LAST = R0 + PITCH * (N_TURNS - 1)  # 144.38 = spiral end (35 revolutions from R0)
TERM = 4.23                          # termination length past the first / last winding
X_A = R0 - TERM                      # 17.65 = bore end of node 9 (4.23 before the first groove) = taper reference
X_B = R_LAST + TERM                  # 148.61 = outer end of node 9 (36 grooves) = taper reference
L_RIB = X_B - X_A                    # 130.96 = EVERY rib is cut to this length
W_A, W_B = 4.23, 6.84                # taper line (width per radius), reference span X_A..X_B

def W(x):
    return W_A + (W_B - W_A) * (x - X_A) / (X_B - X_A)

def rib_xs(n):
    """(bore end, outer end) of rib n. Bore termination is TERM for every rib (each rib's
    bore end is TERM before its own first groove); all ribs have the same length L_RIB,
    so the outer termination is TERM on node 9 (the tallest row) and 7.73 mm on nodes 1-8."""
    xa = spiral_rhos_at_azimuth(node_az(n))[0] - TERM
    return xa, xa + L_RIB

# ---- groove + lips ----
R_S = R_WIRE                         # 0.78 plain seat = seated segment size (1.40 bare + 2 x 0.08 Kapton)
MOUTH = 0.75
THROAT = 0.15
D_LIP = 2.10
R_LIP = D_LIP / 2
OVERSHOOT = 0.6

def heights(mouth=MOUTH):
    a = mouth / 2
    hm = math.sqrt(R_S ** 2 - a ** 2)
    ht = hm + THROAT
    return a, hm, ht, ht + R_LIP          # top of lips = rib surface

H_SURF = heights()[3]
Z_WIRE_A, Z_WIRE_B = +BB_SPACING / 2, -BB_SPACING / 2

NODE_AZ_DEG = {1: 50, 2: 10, 3: 330, 4: 290, 5: 250, 6: 210, 7: 170, 8: 130, 9: 90}
NODES = list(range(1, 10))

def node_az(n):
    return math.radians(90.0 - NODE_AZ_DEG[n])

def spiral_rhos_at_azimuth(theta):
    out = []
    for k in range(N_TURNS):
        rho = R0 + P / math.pi * (theta + 2 * math.pi * k)
        if R0 - 1e-6 <= rho <= R_LAST + 1e-6:      # only where the wire exists
            out.append(rho)
    return out

def _path_plane(rho, face_z, half_w, t0=None, t1=None):
    t0 = -half_w if t0 is None else t0
    t1 = half_w if t1 is None else t1
    pts = []
    for tau in (t0 / rho, (t0 + t1) / 2 / rho, t1 / rho):
        r = rho + P / math.pi * tau
        pts.append((r * math.cos(tau), r * math.sin(tau)))
    path = cq.Workplane("XY").moveTo(*pts[0]).threePointArc(pts[1], pts[2])
    tg = path.val().tangentAt(0)
    x1, y1 = pts[0]
    rr = math.hypot(x1, y1)
    plane = cq.Plane(origin=(x1, y1, face_z), xDir=(x1 / rr, y1 / rr, 0),
                     normal=(tg.x, tg.y, 0))
    return path, plane

def groove_cut(rho, wire_z, top, half_w, mouth=MOUTH, rs=None, t0=None, t1=None):
    """Seat (radius rs) + throat + funnel between two R_LIP lips, swept on the spiral
    from t0 to t1 (mm along the groove).  Throat top / lips / surface are those of the
    plain seat, so a smaller rs only narrows the seat (longer throat)."""
    rs = R_S if rs is None else rs
    path, plane = _path_plane(rho, wire_z, half_w, t0, t1)
    s = -1 if top else +1                 # plane yDir = -Z
    a, _, ht, hs = heights(mouth)
    hm = math.sqrt(rs ** 2 - a ** 2)
    y = lambda v: s * v
    c = 1 / math.sqrt(2)
    prof = (cq.Workplane(plane)
            .moveTo(a, y(hm)).lineTo(a, y(ht))
            .threePointArc((a + R_LIP * (1 - c), y(ht + R_LIP * c)), (a + R_LIP, y(hs)))
            .lineTo(a + R_LIP, y(hs + OVERSHOOT))
            .lineTo(-(a + R_LIP), y(hs + OVERSHOOT))
            .lineTo(-(a + R_LIP), y(hs))
            .threePointArc((-(a + R_LIP * (1 - c)), y(ht + R_LIP * c)), (-a, y(ht)))
            .lineTo(-a, y(hm))
            .threePointArc((0, y(-rs)), (a, y(hm)))
            .close())
    return prof.sweep(path).val()

def pinch_collar(rho, wire_z, top, half_w, mouth=MOUTH, pinch=None, band=BAND):
    """Material put back inside the plain seat over the pinch band: a U-shaped ring
    between the small seat circle (R_S - pinch) and R_S + 0.05 (overlaps the rib body),
    closed at the top by the line where the small circle meets the mouth.  It never
    touches the throat walls, so there are no coincident faces in the booleans."""
    pinch = PINCH if pinch is None else pinch
    b = band / 2
    path, plane = _path_plane(rho, wire_z, half_w, -b, b)
    s = -1 if top else +1
    a = mouth / 2
    rp, ro = R_S - pinch, R_S + 0.05
    hp = math.sqrt(rp ** 2 - a ** 2)           # small circle meets the mouth width here
    xo = math.sqrt(ro ** 2 - hp ** 2)
    y = lambda v: s * v
    prof = (cq.Workplane(plane)
            .moveTo(a, y(hp)).lineTo(xo, y(hp))
            .threePointArc((0, y(-ro)), (-xo, y(hp)))
            .lineTo(-a, y(hp))
            .threePointArc((0, y(-rp)), (a, y(hp)))
            .close())
    return prof.sweep(path).val()

def groove_void(rho, wire_z, top, half_w, mouth=MOUTH, pinch=None):
    """The void cut for one groove: plain seat full length minus the pinch collar.
    Built per groove (small, robust booleans), then all voids are cut in one go."""
    pinch = PINCH if pinch is None else pinch
    v = groove_cut(rho, wire_z, top, half_w, mouth)
    if pinch <= 0:
        return v
    expect = math.pi * (R_S ** 2 - (R_S - pinch) ** 2) * BAND * 0.4   # lower bound (U ring, no top)
    for band in (BAND, BAND + 0.002, BAND - 0.003):    # OCC occasionally drops a cut;
        r = v.cut(pinch_collar(rho, wire_z, top, half_w, mouth, pinch, band))  # nudge
        if r.isValid() and v.Volume() - r.Volume() > expect:
            return r
    raise RuntimeError(f"pinch collar cut failed at rho {rho:.3f}")

DIGIT_FONT = 3.6        # digit ~2.6 tall x 1.9 wide
DIGIT_DEPTH = 0.5
DIGIT_ZC = 1.0          # digit centre above the mid-plane (clear of a 3 mm cage wall)

def side_digit(n, xc):
    """Node number engraved into the +Y side face at x = xc (reads with face A up)."""
    k = (W_B - W_A) / 2 / (X_B - X_A)          # side-face slope dy/dx
    N = math.hypot(k, 1)
    nx, ny = -k / N, 1 / N                      # outward normal of the +Y side face
    yf = W(xc) / 2
    plane = cq.Plane(origin=(xc + nx * 0.3, yf + ny * 0.3, DIGIT_ZC),
                     xDir=(-1 / N, -k / N, 0), normal=(nx, ny, 0))   # yDir = +Z
    return (cq.Workplane(plane).text(str(n), DIGIT_FONT, -(DIGIT_DEPTH + 0.3), combine=False,
                                     kind="bold", halign="center", valign="center"))

def surf(mouth=MOUTH):
    hs = heights(mouth)[3]
    return Z_WIRE_B - hs, Z_WIRE_A + hs

def build_rib(rhos, n, mouth=MOUTH):
    zb, zt = surf(mouth)
    xa, xb = rib_xs(n)
    pts = [(xa - 1, -W(xa - 1) / 2), (xb + 1, -W(xb + 1) / 2),
           (xb + 1, W(xb + 1) / 2), (xa - 1, W(xa - 1) / 2)]
    body = cq.Workplane("XY").workplane(offset=zb).polyline(pts).close().extrude(zt - zb)
    ring = (cq.Workplane("XY").workplane(offset=zb - 1)
            .circle(xb).circle(xa).extrude(zt - zb + 2))
    body = body.intersect(ring)
    cuts = []
    for i, rho in enumerate(rhos):
        hw = W(rho) / 2 + 1.0
        for top, wz in ((True, Z_WIRE_A), (False, Z_WIRE_B)):
            cuts.append(groove_void(rho, wz, top, hw, mouth))
    body = body.cut(cq.Workplane().add(cq.Compound.makeCompound(cuts)))
    # node number on the +Y side face of both terminations (centre of the free side face
    # between the rib end and the nearest seat, R_S + 0.05 off the wire centre)
    for x0, x1 in ((xa, rhos[0] - R_S - 0.05), (rhos[-1] + R_S + 0.05, xb)):
        body = body.cut(side_digit(n, (x0 + x1) / 2))
    return body

def make_grip_coupon(pinches=(0.04, 0.07, 0.10, 0.13), rho0=80.0):
    """Grip coupon: a 5-pitch piece of the real rib at R ~ 80 (real width, real 1.618 wall,
    real groove + lips), one groove per PINCH value on each face, same order on both faces.
    PINCH increases away from the notched end.  Exported lying on its side like the ribs."""
    zb, zt = surf()
    n = len(pinches)
    x0, x1 = rho0 - PITCH, rho0 + PITCH * n
    w = W(rho0)
    body = (cq.Workplane("XY").workplane(offset=zb)
            .center((x0 + x1) / 2, 0).rect(x1 - x0, w).extrude(zt - zb))
    cuts = []
    for i, pc in enumerate(pinches):
        rho = rho0 + i * PITCH
        for top, wz in ((True, Z_WIRE_A), (False, Z_WIRE_B)):
            cuts.append(groove_void(rho, wz, top, w / 2 + 1, pinch=pc))
    body = body.cut(cq.Workplane().add(cq.Compound.makeCompound(cuts)))
    notch = (cq.Workplane("XY").workplane(offset=zb - 1)
             .polyline([(x0 - 0.1, w / 2 + 0.1), (x0 + 1.0, w / 2 + 0.1), (x0 - 0.1, w / 2 - 1.0)])
             .close().extrude(zt - zb + 2))
    return body.cut(notch)

def section_check(body, rho, wire_z, top, mouth=MOUTH, pinch=None, half_w=None):
    """Probes in the radial section at the rib centreline (pinch band) and 0.4 mm inside
    the side face (plain seat)."""
    pinch = PINCH if pinch is None else pinch
    s = body.val()
    up = 1 if top else -1
    a, hm, ht, hs = heights(mouth)
    ck = {}
    ys = [("band", 0.0, R_S - pinch)]
    if half_w is not None:
        ys.append(("plain", half_w - 0.4, R_S))
    for tag, yy, rs in ys:
        ins = lambda dx, dz: s.isInside(cq.Vector(rho + dx, yy, wire_z + up * dz), 1e-4)
        hmr = math.sqrt(rs ** 2 - a ** 2)
        ck.update({
            f"{tag}_seat_void": not ins(0, 0) and not ins(0, -(rs - 0.03)) and not ins(rs - 0.03, 0),
            f"{tag}_seat_wall": ins(rs + 0.03, 0) and ins(0, -(rs + 0.03)),
            f"{tag}_throat_void": not ins(0, (hmr + ht) / 2),
            f"{tag}_lip_+": ins(a + 0.05, (hmr + ht) / 2),
            f"{tag}_lip_-": ins(-(a + 0.05), (hmr + ht) / 2),
            f"{tag}_funnel_open": not ins(a + 0.1, hs - 0.1),
        })
    ck["wire_below_surface"] = D_S / 2 < hs
    return ck

def main():
    for d in ("step", "stl"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    args = sys.argv[1:]
    if args and args[0] == "grip":
        pinches = [float(a) for a in args[1:]] or [0.04, 0.07, 0.10, 0.13]
        c = make_grip_coupon(pinches)
        v = c.val()
        bb = v.BoundingBox()
        print("grip coupon PINCH (from notch)", pinches, "valid", v.isValid(),
              "solids", len(c.solids().vals()), "vol", round(v.Volume(), 1),
              "size", round(bb.xlen, 2), round(bb.ylen, 2), round(bb.zlen, 2))
        for i, pc in enumerate(pinches):
            for top, wz in ((True, Z_WIRE_A), (False, Z_WIRE_B)):
                ck = section_check(c, 80 + i * PITCH, wz, top, pinch=pc, half_w=W(80) / 2)
                bad = [k for k, ok in ck.items() if not ok]
                print("  ", pc, "face A" if top else "face B", "OK" if not bad else bad)
        side = c.rotate((0, 0, 0), (1, 0, 0), 90)            # on its side, like the ribs
        side = side.translate(cq.Vector(0, 0, -side.val().BoundingBox().zmin))
        cq.exporters.export(side, os.path.join(OUT, "step", "TFTR_grip_coupon_v11.step"))
        cq.exporters.export(side, os.path.join(OUT, "stl", "TFTR_grip_coupon_v11.stl"),
                            tolerance=STL_TOL, angularTolerance=STL_ANG)
        return
    only = [int(a) for a in args] or NODES
    a, hm, ht, hs = heights()
    res = {"D_S": D_S, "SEAT_R": R_S, "PINCH": PINCH, "BAND": BAND, "PITCH": PITCH, "MOUTH": MOUTH, "THROAT": THROAT, "D_LIP": D_LIP,
           "H_SURF": hs, "thickness": BB_SPACING + 2 * hs, "TERM": TERM, "L_RIB": L_RIB,
           "X_A_ref": X_A, "X_B_ref": X_B, "ribs": {}}
    ribs = {}
    for n in only:
        rhos = spiral_rhos_at_azimuth(node_az(n))
        ribs[n] = build_rib(rhos, n)
        v = ribs[n].val()
        cks = [section_check(ribs[n], rhos[k], wz, top, half_w=W(rhos[k]) / 2)
               for k in (0, 1, len(rhos) // 2, -2, -1) for top, wz in ((True, Z_WIRE_A), (False, Z_WIRE_B))]
        ok = all(all(c.values()) for c in cks)
        xa, xb = rib_xs(n)
        res["ribs"][n] = dict(n_wires=len(rhos), first_rho=rhos[0], last_rho=rhos[-1],
                              x_bore=xa, x_outer=xb, term_bore=rhos[0] - xa, term_outer=xb - rhos[-1],
                              volume=v.Volume(), valid=v.isValid(),
                              solids=len(ribs[n].solids().vals()), section_ok=ok)
        print(f"node {n}: wires {len(rhos)} vol {v.Volume():.1f} valid {v.isValid()} "
              f"solids {res['ribs'][n]['solids']} section_ok {ok}")
        if not ok:
            print("   ", [[k for k, ok in c.items() if not ok] for c in cks if not all(c.values())])
    if only != NODES:
        return
    for n in NODES:
        cq.exporters.export(ribs[n], os.path.join(OUT, "step", f"TFTR_rib_node{n}_v11.step"))
        cq.exporters.export(ribs[n], os.path.join(OUT, "stl", f"TFTR_rib_node{n}_v11.stl"),
                            tolerance=STL_TOL, angularTolerance=STL_ANG)
    json.dump(res, open(os.path.join(OUT, "rib_nodes_v11.json"), "w"), indent=1)
    print({k: v for k, v in res.items() if k != "ribs"})

if __name__ == "__main__":
    main()
