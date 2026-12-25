#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bogdan Henegar
# SPDX-License-Identifier: MIT
"""charging.py -- voltage limit and spark rate set by the charging and bleed resistors.

Computed, not measured.  The supply feeds the ring through R1 and R2.  A bleed resistor sits
across each of the 24 rail capacitors.  At DC the coils are short circuits, so the two rails are
in parallel and the bleeds form a divider with R1 + R2.  That divider limits the ring voltage
even when the supply is at its maximum and the spark gap never fires.

Run:  python charging.py
"""
import math

V_SUPPLY_MAX = 10e3          # HVGD-10
R_CHARGE = 2 * 22e6          # R1 + R2
R_BLEED = 15e6               # one per rail capacitor
C_RING = 195.6e-12 + 10e-12  # 1A-4B at DC, plus an assumed 10 pF of strays
V_LIMIT = 3000.0


def feed_resistance(short_arc_sections=(1, 1, 1)):
    """Resistance between the feeds.  1 = both bleeds of a section intact, 2 = one of them open."""
    r = R_BLEED / 2
    short, long_ = r * sum(short_arc_sections), 9 * r
    return short * long_ / (short + long_)


def ceiling(rb, v=V_SUPPLY_MAX):
    return v * rb / (rb + R_CHARGE)


rb = feed_resistance()
ratio = rb / (rb + R_CHARGE)
tau = C_RING * rb * R_CHARGE / (rb + R_CHARGE)

if __name__ == "__main__":
    print(f"resistance between feeds     {rb/1e6:.1f} Mohm")
    print(f"ring voltage, supply 10 kV   {ceiling(rb):.0f} V   (bleeds 5 % high: {ceiling(rb*1.05):.0f} V)")
    print(f"supply voltage for 3.0 kV    {V_LIMIT/ratio/1e3:.1f} kV")
    bad = feed_resistance((1, 1, 2))
    print(f"one short-arc bleed open     {ceiling(bad):.0f} V, feed resistance {bad/1e6:.1f} Mohm  <- why the resistance check matters")
    print(f"charging time constant       {tau*1e3:.2f} ms")
    print(f"bleed time constant          {C_RING*rb*1e3:.2f} ms, below 50 V after {C_RING*rb*math.log(ceiling(rb)/50)*1e3:.0f} ms")
    print(f"power: R1, R2 {((V_SUPPLY_MAX-ceiling(rb))/2)**2/22e6:.2f} W each, bleed {(ceiling(rb)/3)**2/R_BLEED:.3f} W")
    print("\nfires at   energy    supply setting (kV) for 50 / 100 / 200 sparks per second   fastest")
    for vf in (2000, 2250, 2400):
        row = [vf / (1 - math.exp(-1 / (f * tau))) / ratio / 1e3 for f in (50, 100, 200)]
        fmax = 1 / (-tau * math.log(1 - vf / ceiling(rb)))
        cells = " / ".join(f"{v:5.2f}" if v <= 10 else "  -  " for v in row)
        print(f"{vf} V   {0.5*C_RING*vf**2*1e3:.2f} mJ      {cells}                       {fmax:.0f}/s")
