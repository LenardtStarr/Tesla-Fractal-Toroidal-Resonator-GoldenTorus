#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""spark_transient.py -- what one spark does to the 12-coil ring, for several wirings.

Computed, not measured.  Linear circuit, solved exactly step by step:
  * 12 coils (L, all mutual inductances, Ceq, series loss) between rail A and rail B
  * 24 rail capacitors of 220 pF, one per rail per section
  * stray capacitance to ground on each of the 24 junctions
  * spark gap = resistance + lead inductance while conducting, open circuit after quench
At DC every coil is a short circuit, so junctions A(k) and B(k) charge to the same voltage.

Run after coil_model.py:  python spark_transient.py      (writes spark_transient.json)
"""
import json
import math
import os

import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = json.load(open(os.path.join(HERE, "coil_model.json")))["spiral"]
V_FIRE = 4000.0                      # every voltage scales in proportion
N, CR = 12, 220e-12
L0, CEQ = MODEL["L_uH"] * 1e-6, MODEL["Ceq_pF"] * 1e-12
MUT = [m * 1e-6 for m in MODEL["M_uH_30_to_180deg"]]
Q_COIL = 500.0                       # assumed
C_STRAY = 3e-12                      # per junction, assumed
R_ARC, L_LEAD = 3.0, 100e-9          # assumed; 100 nH is about 10 cm of loop
A = lambda k: (k - 1) % N
B = lambda k: N + (k - 1) % N
NAMES = [f"A{k}" for k in range(1, 13)] + [f"B{k}" for k in range(1, 13)]

LM = np.array([[L0 if i == j else MUT[min(abs(i - j), N - abs(i - j)) - 1] for j in range(N)] for i in range(N)])
R_COIL = 2 * math.pi * 500e3 * L0 / Q_COIL


def cap_matrix():
    C = np.eye(2 * N) * C_STRAY

    def add(i, j, c):
        C[i, i] += c; C[j, j] += c; C[i, j] -= c; C[j, i] -= c

    for k in range(1, N + 1):
        add(A(k), A(k + 1), CR); add(B(k), B(k + 1), CR); add(A(k), B(k), CEQ)
    return C


CM = cap_matrix()
CI, LI = np.linalg.inv(CM), np.linalg.inv(LM)
D = np.hstack([np.eye(N), -np.eye(N)])          # coil voltage = D v


def system(gap=None):
    """x = [24 junction voltages, 12 coil currents, gap current]"""
    n = 2 * N + N + 1
    M = np.zeros((n, n))
    M[:24, 24:36] = -CI @ D.T
    M[24:36, :24] = LI @ D
    M[24:36, 24:36] = -LI * R_COIL
    if gap:
        i, j = gap
        e = np.zeros(24); e[i], e[j] = 1, -1
        M[:24, 36] = -CI @ e
        M[36, :24] = e / L_LEAD
        M[36, 36] = -R_ARC / L_LEAD
    return M


def dc_state(ka, kb, v):
    """Junction ka at v, junction kb at 0, capacitors in each arc share equally."""
    n1 = (kb - ka) % N
    pot = np.zeros(N)
    for s in range(N):
        pot[(ka - 1 + s) % N] = v * (1 - s / n1) if s <= n1 else v * (s - n1) / (N - n1)
    x = np.zeros(37)
    x[:12] = pot; x[12:24] = pot
    x[:24] -= v / 2                              # floating supply: symmetric about ground
    return x


def mode_energy(x):
    v, i = D @ x[:24], x[24:36]
    vn, jn = np.fft.fft(v) / math.sqrt(N), np.fft.fft(i) / math.sqrt(N)
    out = np.zeros(7)
    for n in range(N):
        th = 2 * math.pi * n / N
        ln = L0 + sum(2 * MUT[m - 1] * math.cos(m * th) for m in range(1, 6)) + MUT[5] * math.cos(6 * th)
        cn = CEQ + CR * (1 - math.cos(th)) + C_STRAY / 2
        out[min(n, N - n)] += 0.5 * cn * abs(vn[n]) ** 2 + 0.5 * ln * abs(jn[n]) ** 2
    return out


def run(gap, ka, kb, v, t_quench):
    x = dc_state(ka, kb, v)
    e0 = 0.5 * x[:24] @ CM @ x[:24]
    dt1, dt2 = 0.5e-9, 10e-9
    P1, P2 = expm(system(gap) * dt1), expm(system() * dt2)
    peak = dict(coil=0.0, rail=0.0, gap_after=0.0, i_gap=0.0)

    def track(x, closed):
        vj = x[:24]
        peak["coil"] = max(peak["coil"], np.max(np.abs(D @ vj)))
        rail = max(np.max(np.abs(vj[:12] - np.roll(vj[:12], -1))), np.max(np.abs(vj[12:] - np.roll(vj[12:], -1))))
        peak["rail"] = max(peak["rail"], rail)
        if closed:
            peak["i_gap"] = max(peak["i_gap"], abs(x[36]))
        else:
            peak["gap_after"] = max(peak["gap_after"], abs(vj[gap[0]] - vj[gap[1]]))

    track(x, True)
    t, last = 0.0, 0.0
    while True:
        x = P1 @ x; t += dt1
        track(x, True)
        if t >= t_quench and last * x[36] <= 0:
            break                                # arc goes out at a current zero
        last = x[36]
    x[36] = 0.0
    modes = mode_energy(x)
    for _ in range(int(60e-6 / dt2)):
        x = P2 @ x
        track(x, False)
    return dict(V_fire=v, stored_mJ=e0 * 1e3, quench_us=t * 1e6,
                peak_coil_V=peak["coil"], peak_rail_cap_V=peak["rail"],
                peak_gap_V_after_quench=peak["gap_after"], peak_gap_A=peak["i_gap"],
                mode_share_pct=[round(float(100 * m / modes.sum()), 1) for m in modes])


def dc_capacitance(steps):
    c = 2 * CR
    return c / steps + c / (N - steps)


WIRINGS = {                                      # gap terminals, DC feed junctions
    "1A-4B (90 deg)": ((A(1), B(4)), 1, 4),
    "1A-4A (90 deg, same rail)": ((A(1), A(4)), 1, 4),
    "1A-7B (180 deg)": ((A(1), B(7)), 1, 7),
    "1A-3B (60 deg)": ((A(1), B(3)), 1, 3),
    "1A-2B (30 deg)": ((A(1), B(2)), 1, 2),
}

if __name__ == "__main__":
    out = {"status": "computed, not measured",
           "assumed": dict(Q_coil=Q_COIL, stray_pF=C_STRAY * 1e12, arc_ohm=R_ARC, lead_nH=L_LEAD * 1e9),
           "V_fire": V_FIRE, "wirings": {}}
    for name, (gap, ka, kb) in WIRINGS.items():
        steps = (kb - ka) % N
        runs = [run(gap, ka, kb, V_FIRE, tq) for tq in (0.02e-6, 0.5e-6, 2e-6, 5e-6, 10e-6)]
        worst = {k: max(r[k] for r in runs) for k in
                 ("peak_coil_V", "peak_rail_cap_V", "peak_gap_V_after_quench", "peak_gap_A")}
        out["wirings"][name] = dict(C_dc_pF=dc_capacitance(steps) * 1e12, V_per_cap_dc=V_FIRE / min(steps, N - steps),
                                    worst=worst, runs=runs)
        print(f"{name:28s} Cdc {dc_capacitance(steps)*1e12:6.1f} pF  V/cap dc {V_FIRE/min(steps,N-steps):6.0f}  "
              + "  ".join(f"{k[5:]} {v:6.0f}" for k, v in worst.items()))
        for r in runs:
            print(f"      quench {r['quench_us']:6.2f} us  coil {r['peak_coil_V']:5.0f}  rail {r['peak_rail_cap_V']:5.0f}"
                  f"  gap {r['peak_gap_V_after_quench']:5.0f}  modes n0..n6 % {r['mode_share_pct']}")
    json.dump(out, open(os.path.join(HERE, "spark_transient.json"), "w"), indent=1)
