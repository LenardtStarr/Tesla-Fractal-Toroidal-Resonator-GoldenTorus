#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""charging.py -- ring voltage and spark rate for a supply set to 3 kV or less.

Computed, not measured.  The adjustable supply (1-10 kV) is used up to 3 kV.  It feeds the ring
through two charging resistors, one per lead.  One safety bleeder sits across the feed (1A to 4B).

Run:  python charging.py
"""
import math

V_SUPPLY = 3000.0            # highest setting used in this project
R_CHARGE = 2 * 10e6          # R1 + R2
BLEEDERS = (47e6, 68e6)      # one across the feed, either value
C_RING = 195.6e-12 + 10e-12  # 1A-4B at DC, plus an assumed 10 pF of strays

if __name__ == "__main__":
    for rb in BLEEDERS:
        v = V_SUPPLY * rb / (rb + R_CHARGE)
        tau = C_RING * rb * R_CHARGE / (rb + R_CHARGE)
        print(f"bleeder {rb/1e6:.0f} Mohm, supply {V_SUPPLY/1e3:.1f} kV: ring charges to {v/1e3:.2f} kV, "
              f"time constant {tau*1e3:.2f} ms, 3 kV to 50 V after switch-off in {C_RING*rb*math.log(3000/50)*1e3:.0f} ms")
        for vf in (1500, 1750, 2000, 2250):
            if vf < v:
                print(f"  gap fires at {vf} V: {0.5*C_RING*vf**2*1e3:.2f} mJ, {1/(-tau*math.log(1-vf/v)):.0f} sparks per second")
            else:
                print(f"  gap set for {vf} V: does not fire")
