#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""charging.py -- ring voltage and spark rate set by the charging resistors and the bleeder.

Computed, not measured.  The supply feeds the ring through two charging resistors, one per lead.
One safety bleeder sits across the main feed (1A to 4B).

These resistors do NOT hold the ring at 3 kV.  The supply setting and the spark gap do.

Run:  python charging.py
"""
import math

R_CHARGE = 2 * 10e6          # R1 + R2
BLEEDERS = (47e6, 68e6)      # one across the feed, either value
C_RING = 195.6e-12 + 10e-12  # 1A-4B at DC, plus an assumed 10 pF of strays
V_LIMIT, V_SUPPLY_MAX = 3000.0, 10e3

if __name__ == "__main__":
    for rb in BLEEDERS:
        ratio = rb / (rb + R_CHARGE)
        tau = C_RING * rb * R_CHARGE / (rb + R_CHARGE)
        print(f"bleeder {rb/1e6:.0f} Mohm")
        print(f"  supply setting for 3.0 kV on the ring, gap not firing   {V_LIMIT/ratio/1e3:.2f} kV")
        print(f"  ring voltage with the supply at 10 kV, gap not firing   {V_SUPPLY_MAX*ratio/1e3:.2f} kV   <- far above the limit")
        print(f"  charging time constant {tau*1e3:.2f} ms, bleed time constant {C_RING*rb*1e3:.1f} ms, "
              f"3 kV to 50 V in {C_RING*rb*math.log(V_LIMIT/50)*1e3:.0f} ms")
        for vf in (2000, 2250, 2400):
            row = [vf / (1 - math.exp(-1 / (f * tau))) / ratio / 1e3 for f in (50, 100, 200)]
            print(f"  fires at {vf} V, {0.5*C_RING*vf**2*1e3:.2f} mJ: supply for 50 / 100 / 200 per second  "
                  + " / ".join(f"{v:.2f}" for v in row) + " kV")
