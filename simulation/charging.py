#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""charging.py -- ring voltage and spark rate for a spark gap firing at 2.5-4 kV.

Computed, not measured.  The adjustable supply (1-10 kV) feeds the ring through two charging resistors, one per lead.  One safety bleeder sits across the feed (1A to 4B).

Run:  python charging.py
"""
import math

V_FIRE = (2500, 3000, 3500, 4000)   # firing voltage of the 0.8-1.2 mm gap
R_CHARGE = 2 * 10e6          # R1 + R2
BLEEDERS = (47e6, 68e6)      # one across the feed, either value
C_RING = 195.6e-12 + 10e-12  # 1A-4B at DC, plus an assumed 10 pF of strays

if __name__ == "__main__":
    for rb in BLEEDERS:
        ratio = rb / (rb + R_CHARGE)
        tau = C_RING * rb * R_CHARGE / (rb + R_CHARGE)
        print(f"bleeder {rb/1e6:.0f} Mohm: time constant {tau*1e3:.2f} ms, 4 kV to 50 V after switch-off in {C_RING*rb*math.log(4000/50)*1e3:.0f} ms")
        for vf in V_FIRE:
            row = [vf / (1 - math.exp(-1 / (f * tau))) / ratio / 1e3 for f in (50, 100, 200)]
            print(f"  gap fires at {vf/1e3:.1f} kV, {0.5*C_RING*vf**2*1e3:.2f} mJ: supply for 50 / 100 / 200 sparks per second  "
                  + " / ".join(f"{v:.1f}" for v in row) + " kV")
