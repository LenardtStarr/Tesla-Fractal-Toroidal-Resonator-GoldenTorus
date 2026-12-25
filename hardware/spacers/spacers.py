#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""spacers.py -- polypropylene spacers for the TFTR-GoldenTorus coil.

  long v12 : 130.96 x 1.6 mm, tapered in plan from 6.84 (eye end) to 11.00 mm (rim end), corners R 1.5,
             37 pairs of slots 2.10 x 1.00 for a 0.3 mm Dyneema tie.  Lies radially between the two wire faces.
  short    : 20 x 6 x 2.1 mm.  Holds the 2.10 mm turn gap while winding, then comes out again.
Print flat, no supports.

Run (from hardware/spacers, needs cadquery):  python spacers.py
"""
import os

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
L, W_EYE, W_RIM, T, R_CORNER = 130.96, 6.84, 11.00, 1.6, 1.5
PITCH, PAIRS, SLOT_L, SLOT_W, Y_SLOT = 3.50, 37, 2.10, 1.00, 1.30


def long_v12():
    body = (cq.Workplane("XY").polyline([(0, -W_EYE / 2), (L, -W_RIM / 2), (L, W_RIM / 2), (0, W_EYE / 2)])
            .close().extrude(T).edges("|Z").fillet(R_CORNER))
    x0 = (L - PITCH * (PAIRS - 1)) / 2
    pts = [(x0 + PITCH * i, y) for i in range(PAIRS) for y in (-Y_SLOT, Y_SLOT)]
    return body.cut(cq.Workplane("XY").workplane(offset=-1).pushPoints(pts).slot2D(SLOT_L, SLOT_W).extrude(T + 2))


def short():
    return cq.Workplane("XY").box(20.0, 6.0, 2.1, centered=(False, False, False))


if __name__ == "__main__":
    for d in ("step", "stl"):
        os.makedirs(os.path.join(HERE, d), exist_ok=True)
    for name, part in (("TFTR_spacer_long_v12", long_v12()), ("TFTR_spacer_short", short())):
        v = part.val()
        b = v.BoundingBox()
        print(name, "valid", v.isValid(), "volume", round(v.Volume(), 1), "size", round(b.xlen, 2), round(b.ylen, 2), round(b.zlen, 2))
        cq.exporters.export(part, os.path.join(HERE, "step", name + ".step"))
        cq.exporters.export(part, os.path.join(HERE, "stl", name + ".stl"), tolerance=0.005, angularTolerance=0.1)
