#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""coil_model.py -- inductance, capacitance and ring modes of the 36-turn TFTR-GoldenTorus coil.

All values printed here are COMPUTED, not measured.

Geometry (v11 ribs, v12 long spacer), all in mm:
  wire          copper 1.30, 1.40 over the enamel (sold as 1.3, measured 1.4)
  face gap      1.618 enamel surface to enamel surface (centres 3.018)
  turn gap      2.10 enamel surface to enamel surface (pitch 3.50)
  turns         36 wire passes at node 9 (R 21.880 ... 144.380) = 35 full revolutions
  ring          12 coils at 30 deg, major radius 234.89

Capacitance is a 2-D finite-difference solve of one turn pair, periodic in the
radial direction, for three cross-sections (air span, rib, spacer), then weighted
by the share of wire length that each one covers.
Folded-line convention of the project: Ceq = C' * l / 4,  f0 = 1 / (2 pi sqrt(L Ceq)).

Run:  python coil_model.py          (about a minute; writes coil_model.json)
"""
import json
import math
import os

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import ellipe, ellipk

PHI = (1 + 5 ** 0.5) / 2
MU0, EPS0 = 4e-7 * math.pi, 8.8541878128e-12
D_CU, D_WIRE = 1.30, 1.40
T_KAPTON = 0.08
FACE_GAP, TURN_GAP = PHI, 2.10
PITCH = D_WIRE + TURN_GAP
CC = D_WIRE + FACE_GAP
N_TURNS = 36
R0 = PHI ** 3 * 10 / 2 + D_WIRE / 2
R_LAST = R0 + PITCH * (N_TURNS - 1)
TERM = 4.23
X_A, X_B = R0 - TERM, R_LAST + TERM
N_RIBS = N_SPACERS = 9
EPS_ENAMEL, EPS_KAPTON, EPS_PP = 3.5, 3.4, 2.2
N_COILS, C_RAIL = 12, 220e-12
R_MAJOR = PHI ** 8 * 10 / 2


def wire_length_mm():
    th = np.linspace(0, 2 * math.pi * (N_TURNS - 1), 400001)
    r = R0 + PITCH * th / (2 * math.pi)
    return float(np.sum(np.hypot(np.diff(r * np.cos(th)), np.diff(r * np.sin(th)))))


def m_coax(a, b, d):
    k2 = 4 * a * b / ((a + b) ** 2 + d ** 2)
    k = math.sqrt(k2)
    return MU0 * math.sqrt(a * b) * ((2 / k - k) * ellipk(k2) - 2 / k * ellipe(k2))


def loop_radii(convention):
    """Loop radii (mm) that stand in for the spiral.
    "spiral": one loop per full revolution at its mean radius (35 loops, the real wire length)
    "passes": one loop per groove at node 9 (36 loops, the earlier project convention)"""
    k = np.arange(N_TURNS - 1) + 0.5 if convention == "spiral" else np.arange(N_TURNS)
    return R0 + PITCH * k


def inductance(convention="spiral"):
    """Both faces in series aiding, each turn a coaxial loop, high-frequency self term."""
    radii = list(loop_radii(convention) * 1e-3)
    loops = [(r, z) for z in (0.0, CC * 1e-3) for r in radii]
    a = D_CU / 2 * 1e-3
    total = 0.0
    for i, (ri, zi) in enumerate(loops):
        total += MU0 * ri * (math.log(8 * ri / a) - 2)
        for rj, zj in loops[i + 1:]:
            total += 2 * m_coax(ri, rj, zi - zj)
    return total


def c_per_m(section, h=0.0125, zmax=9.0):
    """F/m between the two facing conductors for one cross-section."""
    nx = int(round(PITCH / h))
    h = PITCH / nx
    nz = int(round(2 * zmax / h)) + 1
    x = (np.arange(nx) + 0.5) * h - PITCH / 2
    z = (np.arange(nz) - (nz - 1) / 2) * h
    X, Z = np.meshgrid(x, z, indexing="ij")
    ra, rb = np.hypot(X, Z - CC / 2), np.hypot(X, Z + CC / 2)
    rmin = np.minimum(ra, rb)
    eps = np.ones_like(X)
    if section == "rib":
        half = FACE_GAP / 2 - T_KAPTON
        eps[np.abs(Z) <= half] = EPS_PP
        eps[rmin <= D_WIRE / 2 + T_KAPTON] = EPS_KAPTON
    elif section == "spacer":
        eps[np.abs(Z) <= 0.80] = EPS_PP
    eps[rmin <= D_WIRE / 2] = EPS_ENAMEL
    fixed = rmin <= D_CU / 2
    v = np.where(ra <= D_CU / 2, 0.5, np.where(rb <= D_CU / 2, -0.5, 0.0))
    n = nx * nz
    idx = np.arange(n).reshape(nx, nz)
    rows, cols, vals = [], [], []
    diag = np.zeros(n)

    def link(i, j, w):
        i, j, w = i.ravel(), j.ravel(), w.ravel()
        rows.extend((i, j)); cols.extend((j, i)); vals.extend((-w, -w))
        np.add.at(diag, i, w); np.add.at(diag, j, w)

    ex = np.roll(eps, -1, axis=0)
    wx = 2 * eps * ex / (eps + ex)
    link(idx, np.roll(idx, -1, axis=0), wx)
    wz = 2 * eps[:, :-1] * eps[:, 1:] / (eps[:, :-1] + eps[:, 1:])
    link(idx[:, :-1], idx[:, 1:], wz)
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(diag)
    A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols)))).tocsr()
    free = np.flatnonzero(~fixed.ravel())
    fix = np.flatnonzero(fixed.ravel())
    vv = v.ravel().copy()
    vv[free] = spsolve(A[free][:, free], -A[free][:, fix] @ vv[fix])
    energy = 0.5 * float(vv @ (A @ vv)) * EPS0
    return 2 * energy                                   # V = 1 between the conductors


def coverage():
    """Share of wire length under ribs and under spacers (straight tapers)."""
    radii = R0 + PITCH * np.arange(N_TURNS)
    s = (radii - X_A) / (X_B - X_A)
    total = np.sum(2 * math.pi * radii)
    rib = N_RIBS * np.sum(4.23 + (6.84 - 4.23) * s) / total
    spacer = N_SPACERS * np.sum(6.84 + (11.00 - 6.84) * s) / total
    return float(rib), float(spacer)


def m_ring(convention="spiral"):
    """Mutual inductance of two coils k*30 deg apart on the ring (Neumann, filament loops)."""
    radii = loop_radii(convention) * 1e-3
    n = 48
    t = (np.arange(n) + 0.5) * 2 * math.pi / n
    dt = 2 * math.pi / n
    R = R_MAJOR * 1e-3
    out = []

    def loops(az):
        er = np.array([math.cos(az), math.sin(az), 0.0]); ez = np.array([0, 0, 1.0])
        p = np.concatenate([R * er + r * (np.cos(t)[:, None] * er + np.sin(t)[:, None] * ez) for r in radii])
        d = np.concatenate([r * dt * (-np.sin(t)[:, None] * er + np.cos(t)[:, None] * ez) for r in radii])
        return p, d

    p0, d0 = loops(0.0)
    for k in range(1, N_COILS // 2 + 1):
        p1, d1 = loops(2 * math.pi * k / N_COILS)
        dist = np.linalg.norm(p0[:, None, :] - p1[None, :, :], axis=2)
        out.append(float(MU0 / (4 * math.pi) * np.sum((d0 @ d1.T) / dist)) * 4)   # 2 faces x 2 faces
    return out


def ring_modes(L, Ceq, M, Cr=C_RAIL):
    """Two rails, one capacitor per rail per section (24 in total)."""
    res = []
    for n in range(N_COILS // 2 + 1):
        th = 2 * math.pi * n / N_COILS
        Ln = L + sum(2 * M[m - 1] * math.cos(m * th) for m in range(1, 6)) + M[5] * math.cos(6 * th)
        Cn = Ceq + Cr * (1 - math.cos(th))
        res.append(1 / (2 * math.pi * math.sqrt(Ln * Cn)))
    return res


def solve(convention, c_mix):
    length = float(np.sum(2 * math.pi * loop_radii(convention))) * 1e-3
    L, M, Ceq = inductance(convention), m_ring(convention), c_mix * length / 4
    return {
        "wire_per_face_m": length, "L_uH": L * 1e6, "Ceq_pF": Ceq * 1e12,
        "f0_single_kHz": 1 / (2 * math.pi * math.sqrt(L * Ceq)) / 1e3,
        "M_uH_30_to_180deg": [m * 1e6 for m in M],
        "ring_modes_kHz_n0_to_n6": [f / 1e3 for f in ring_modes(L, Ceq, M)],
    }


def main():
    c = {s: c_per_m(s) for s in ("air", "rib", "spacer")}
    f_rib, f_sp = coverage()
    c_mix = f_rib * c["rib"] + f_sp * c["spacer"] + (1 - f_rib - f_sp) * c["air"]
    out = {
        "status": "computed, not measured",
        "passes_at_node_9": N_TURNS, "full_revolutions": N_TURNS - 1,
        "R0_mm": R0, "R_last_mm": R_LAST, "pitch_mm": PITCH,
        "spiral_length_check_m": wire_length_mm() * 1e-3,
        "C_section_pF_per_m": {k: v * 1e12 for k, v in c.items()},
        "rib_share": f_rib, "spacer_share": f_sp, "C_mix_pF_per_m": c_mix * 1e12,
        "spiral": solve("spiral", c_mix), "passes": solve("passes", c_mix),
    }
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "coil_model.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
