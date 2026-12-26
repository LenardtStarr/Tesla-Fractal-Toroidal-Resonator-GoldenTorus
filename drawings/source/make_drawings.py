#!/usr/bin/env python3
"""make_drawings.py -- A4-landscape drawings of the Tesla Fractal Toroidal Resonator (TFTR-GoldenTorus), 36-turn coil.
Run:  python make_drawings.py      (needs numpy and matplotlib)
Paper units are millimetres (1 data unit = 1 mm on A4 landscape 297 x 210).  Every drawing is at the scale printed on it.
All dimensions in the drawings are REAL millimetres unless noted; phi-ladder values are computed, not typed."""
import math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Arc, FancyBboxPatch
from matplotlib.backends.backend_pdf import PdfPages

_dirs = [x for x in sys.argv[1:] if not x.startswith("--")]
OUT = os.path.abspath(_dirs[0]) if _dirs else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
phi = (1 + 5 ** .5) / 2
# ---------------- geometry (real mm) ----------------
OD = phi ** 9 * 10; HUB = phi ** 6 * 10; COIL = phi ** 7 * 10; EYE = phi ** 3 * 10
R = (HUB + COIL) / 2; rc = COIL / 2; rh = HUB / 2; re = EYE / 2
CORE, WIRE = 1.30, 1.40                              # copper / over the enamel (sold as 1.3, measured 1.4)
FACE_GAP, GAP = phi, 2.10                            # enamel surface to enamel surface: face A - face B, turn - turn
KAPTON = 0.08                                        # only on the wire segments seated in the rib grooves
SCORE = WIRE + FACE_GAP                              # 3.018 centre to centre between the two faces
CT, CW = WIRE, SCORE + WIRE                          # winding section: 1.40 radial x 4.418 axial
RIB_T, TERM = 6.786, 4.23                            # rib thickness, rib length past first / last wire
NT = 36                                              # wire passes at node 9 = 35 full revolutions
R0 = re + WIRE / 2                                   # inner wire edge of the first turn on the phi^3 eye
PITCH = WIRE + GAP                                   # 3.50
THETA_END = 2 * math.pi * (NT - 1)
Rend = R0 + PITCH * (NT - 1)
RIB_A, RIB_B = R0 - TERM, Rend + TERM
def rib_w(r): return 4.23 + (6.84 - 4.23) * (r - RIB_A) / (RIB_B - RIB_A)
def spiral_len():
    th = np.linspace(0, THETA_END, 20001); r = R0 + PITCH * th / (2 * math.pi)
    return float(np.sum(np.hypot(np.diff(r * np.cos(th)), np.diff(r * np.sin(th)))))
LCOND = spiral_len()
BLK = "#111111"; GREY = "#8a8a8a"; LG = "#cfcfcf"; CU = "#d9822b"; BLUE = "#1f4e9c"; RED = "#b3261e"; GRN = "#2b7a3d"
PT = 72 / 25.4                                      # points per mm

class Sheet:
    def __init__(self, k, ox, oy): self.k, self.ox, self.oy = k, ox, oy
    def P(self, x, y): return (self.ox + x * self.k, self.oy + y * self.k)
    def L(self, v): return v * self.k

def new_page():
    fig = plt.figure(figsize=(297 / 25.4, 210 / 25.4), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 297); ax.set_ylim(0, 210); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((5, 5), 287, 200, fill=False, lw=0.9 * PT, ec=BLK))
    ax.add_patch(Rectangle((7, 7), 283, 196, fill=False, lw=0.35 * PT, ec=BLK))
    return fig, ax

def line(ax, p, q, lw=0.25, c=BLK, ls="-", z=2): ax.plot([p[0], q[0]], [p[1], q[1]], lw=lw * PT, c=c, ls=ls, solid_capstyle="butt", zorder=z)
def txt(ax, x, y, s, fs=6.5, ha="left", va="center", rot=0, c=BLK, bg=False, w="normal", z=6, style="normal"):
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, rotation=rot, color=c, fontweight=w, zorder=z, fontstyle=style,
            bbox=dict(fc="white", ec="none", pad=0.5) if bg else None)
def centre(ax, c, rad, ext=6, lw=0.18):
    line(ax, (c[0] - rad - ext, c[1]), (c[0] + rad + ext, c[1]), lw, c=RED, ls=(0, (9, 1.5, 1.5, 1.5)), z=1)
    line(ax, (c[0], c[1] - rad - ext), (c[0], c[1] + rad + ext), lw, c=RED, ls=(0, (9, 1.5, 1.5, 1.5)), z=1)

def dim(ax, a, b, off, text, fs=6.3, side=1, ext_extra=1.8, tpos=0.5, rot=None, bg=True, c=BLK, tdy=0.0):
    a = np.array(a, float); b = np.array(b, float); d = b - a; L = np.hypot(*d)
    if L < 1e-9: return
    d /= L; n = np.array([-d[1], d[0]]) * side
    a2 = a + n * off; b2 = b + n * off
    for p, p2 in ((a, a2), (b, b2)):
        line(ax, p + n * 1.0 * np.sign(off), p2 + n * ext_extra * np.sign(off), 0.15, c=c, z=3)
    ax.annotate("", xy=b2, xytext=a2, arrowprops=dict(arrowstyle="<|-|>", lw=0.25 * PT, color=c, shrinkA=0, shrinkB=0, mutation_scale=4.5), zorder=4)
    ang = math.degrees(math.atan2(d[1], d[0]))
    if rot is None:
        rot = ang
        if rot > 90: rot -= 180
        if rot <= -90: rot += 180
    m = a2 + (b2 - a2) * tpos
    txt(ax, m[0] - n[0] * 0.0, m[1] + tdy, text, fs=fs, ha="center", rot=rot, bg=bg, c=c)

def arcmark(ax, c, a0, a1, rad, text, tr=None, fs=6.3, col=BLUE, lw=0.3, tx=None, ty=None, ha="center"):
    ax.add_patch(Arc(c, 2 * rad, 2 * rad, theta1=a0, theta2=a1, lw=lw * PT, color=col, zorder=5))
    for a_ in (a0, a1):
        r_ = math.radians(a_)
        line(ax, (c[0] + (rad - 1.2) * math.cos(r_), c[1] + (rad - 1.2) * math.sin(r_)), (c[0] + (rad + 1.2) * math.cos(r_), c[1] + (rad + 1.2) * math.sin(r_)), lw, c=col, z=5)
    mid = math.radians((a0 + a1) / 2); tr = tr or rad + 4
    x = c[0] + tr * math.cos(mid) if tx is None else tx; y = c[1] + tr * math.sin(mid) if ty is None else ty
    txt(ax, x, y, text, fs=fs, ha=ha, c=col, bg=True, w="bold")

def cable_xsec(ax, cx, cy, k, face=True):
    """one turn cut: face-A and face-B wire (enamel ring + copper), centred at (cx,cy) paper mm."""
    for dy in (-SCORE / 2, SCORE / 2):
        ax.add_patch(Circle((cx, cy + dy * k), WIRE / 2 * k, fc="#7a3b12", ec="none", zorder=4))
        ax.add_patch(Circle((cx, cy + dy * k), CORE / 2 * k, fc=CU, ec="none", zorder=4.1))

def titleblock(ax, sheet, title, scale, subtitle="", x0=166, w=124, h=39):
    ax.add_patch(Rectangle((x0, 7), w, h, fill=False, lw=0.5 * PT, ec=BLK))
    ys = (7 + 6.5, 7 + 14, 7 + 22, 7 + 32)
    for yy in ys: line(ax, (x0, yy), (x0 + w, yy), 0.25)
    line(ax, (x0 + w - 42, 7 + 6.5), (x0 + w - 42, 7 + 14), 0.25)
    txt(ax, x0 + 2, 7 + h - 3.6, "TESLA FRACTAL TOROIDAL RESONATOR / TFTR-GoldenTorus", fs=6.8, w="bold")
    txt(ax, x0 + 2, 7 + 27, title, fs=7.4, w="bold")
    txt(ax, x0 + 2, 7 + 18, f"SCALE  {scale}", fs=7.6, w="bold")
    txt(ax, x0 + 2, 7 + 10.2, subtitle, fs=5.4)
    txt(ax, x0 + w - 40, 7 + 10.2, f"SHEET  {sheet} / 4", fs=7.4, w="bold")
    txt(ax, x0 + 2, 7 + 3.2, "A4 landscape \u00b7 print at 100 % (no fit-to-page)", fs=5.4)
    txt(ax, x0 + w - 40, 7 + 3.2, "2026-12-26 \u00b7 B. Henegar \u00b7 rev C", fs=5.4)

def scalebar(ax, x, y, k, real_len, label_scale):
    L = real_len * k
    line(ax, (x, y), (x + L, y), 0.5)
    for i in range(0, 5):
        line(ax, (x + L * i / 4, y - 1.2), (x + L * i / 4, y + 1.2), 0.3)
    txt(ax, x, y + 3.4, "0", fs=5.8, ha="center"); txt(ax, x + L, y + 3.4, f"{real_len:g} mm", fs=5.8, ha="center")
    txt(ax, x + L / 2, y - 3.4, f"scale bar ({label_scale})", fs=5.5, ha="center")

def table(ax, x, y, title, rows, colx, fs=5.7, rh=3.35, w=None, head=True):
    """rows: list of tuples; colx: x offsets of each column"""
    txt(ax, x, y, title, fs=6.6, w="bold")
    yy = y - 3.2
    if w: line(ax, (x, yy + 1.5), (x + w, yy + 1.5), 0.3)
    for i, r in enumerate(rows):
        for j, cell in enumerate(r):
            txt(ax, x + colx[j], yy - rh * (i + 0.5), cell, fs=fs, w="bold" if (head and i == 0) else "normal")
        if w and (i == 0 and head): line(ax, (x, yy - rh * 1.0 - 0.0), (x + w, yy - rh * 1.0), 0.2, c=GREY)
    if w: line(ax, (x, yy - rh * len(rows) - 0.5), (x + w, yy - rh * len(rows) - 0.5), 0.3)

def spiral_pts(S, cx, cy, mirror=False, n=6000):
    th = np.linspace(0, THETA_END, n); r = R0 + PITCH * th / (2 * math.pi)
    x = r * np.cos(th); y = r * np.sin(th)
    if mirror: x = -x
    return cx + x * S.k, cy + y * S.k

def draw_coil_face(ax, S, cx, cy, mirror=False, col=CU):
    k = S.k
    ax.add_patch(Circle((cx, cy), rc * k, fc="#fbfaf6", ec=BLK, lw=0.4 * PT, zorder=1))
    for i in range(9):
        a = math.radians(40 * i); u = np.array([math.cos(a), math.sin(a)]); n = np.array([-u[1], u[0]])
        if mirror: u = u * [-1, 1]; n = n * [-1, 1]
        q = [RIB_A * u - n * rib_w(RIB_A) / 2, RIB_B * u - n * rib_w(RIB_B) / 2, RIB_B * u + n * rib_w(RIB_B) / 2, RIB_A * u + n * rib_w(RIB_A) / 2]
        ax.add_patch(Polygon([(cx + x * k, cy + y * k) for x, y in q], closed=True, fc="#dfe7ee", ec="#5b6b7a", lw=0.18 * PT, zorder=1.5))
    X, Y = spiral_pts(S, cx, cy, mirror, n=16000)
    ax.plot(X, Y, lw=WIRE * k * PT, c=col, solid_capstyle="butt", solid_joinstyle="round", zorder=2)
    ax.add_patch(Circle((cx, cy), re * k, fill=False, ec=BLK, lw=0.25 * PT, ls=(0, (4, 2)), zorder=3))

def audit(fig, name):
    """list text boxes that overlap each other or leave the frame"""
    r = fig.canvas.get_renderer(); ax = fig.axes[0]; inv = ax.transData.inverted(); bx = []
    for t in ax.texts:
        if t.get_text().strip():
            b = t.get_window_extent(r).transformed(inv); bx.append((t.get_text(), b.x0, b.y0, b.x1, b.y1))
    for i, a in enumerate(bx):
        if a[1] < 7 or a[2] < 7 or a[3] > 290 or a[4] > 203: print("  OUT", name, a[0][:60], [round(v, 1) for v in a[1:]])
        for b in bx[i + 1:]:
            ox, oy = min(a[3], b[3]) - max(a[1], b[1]), min(a[4], b[4]) - max(a[2], b[2])
            if ox > 0.3 and oy > 0.5: print("  HIT", name, "|", a[0][:45], "|", b[0][:45], round(ox, 1), round(oy, 1))

# =====================================================================  SHEET 1  : single coil
def sheet1():
    fig, ax = new_page(); S = Sheet(0.5, 86, 114); k = S.k; cx, cy = S.P(0, 0)
    draw_coil_face(ax, S, cx, cy); centre(ax, (cx, cy), rc * k, 5)
    txt(ax, cx, 200, "COIL  \u2013  FRONT VIEW, FACE A  (1 of 12)", fs=7.6, ha="center", w="bold")
    txt(ax, cx, 196, "two identical spirals back to back on 9 printed ribs, joined in series (US 512,340)", fs=5.9, ha="center")
    dim(ax, (cx - rc * k, cy - rc * k - 1), (cx + rc * k, cy - rc * k - 1), -7, f"\u00d8{COIL:.2f}  (\u03c6\u2077 = {COIL/10:.3f} cm)", fs=6.8)
    # call-outs on the right of the coil
    lx = cx + rc * k + 3.5
    line(ax, (cx - re * k * 0.72, cy + re * k * 0.72), (cx - 58, cy + 63), 0.2, z=8); txt(ax, 10, cy + 65, f"EYE \u00d8{EYE:.2f} (\u03c6\u00b3)", fs=6.0, ha="left", z=9)
    for r_, lab, yy in ((R0, "S", 0), (Rend, "E", 0)):
        ax.add_patch(Circle((cx + r_ * k, cy + yy), 1.0, fc=GRN, ec="white", lw=0.2 * PT, zorder=9))
    for i in range(9):
        a = math.radians(40 * i); n_ = 9 if i == 0 else i
        rr = (RIB_B + 9) * k if i else (RIB_B + 9) * k
        txt(ax, cx + rr * math.cos(a), cy + rr * math.sin(a), str(n_), fs=6.4, ha="center", c="#5b6b7a", w="bold", bg=True, z=9)
    notes = ["Numbers at the rim = rib nodes (40\u00b0 apart). Green dots on node 9 = start S (eye) and end E (rim) of the spiral.",
             f"Spiral r = r\u2080 + p\u00b7\u03b8/2\u03c0;  r\u2080 = {R0:.2f}, p = {PITCH:.2f} mm, 35 full revolutions = 36 wire passes at node 9, 35 at nodes 1\u20138.",
             "Join: outer end of face A to inner end of face B. Coil terminals: A-inner (to ring A) and B-outer (to ring B).",
             "Both spirals run the same way round seen from the front, so their magnetic fields add."]
    for i, t_ in enumerate(notes): txt(ax, 12, 29.0 - 2.9 * i, t_, fs=5.4)
    scalebar(ax, 12, 12.2, k, 100, "1:2")
    # ---- section B-B, 1:1
    x0 = 166; yc = 184; W_ = rc - re
    txt(ax, x0 - 2, 200, "SECTION THROUGH NODE 9  (scale 1:1)", fs=7.2, w="bold")
    X = lambda r: 157.0 + (r - RIB_A)
    ax.add_patch(Rectangle((X(RIB_A), yc - RIB_T / 2), RIB_B - RIB_A, RIB_T, fc="#dfe7ee", ec="#5b6b7a", lw=0.25 * PT, zorder=2))
    rad = [R0 + PITCH * m for m in range(NT)]
    for r_ in rad: cable_xsec(ax, X(r_), yc, 1.0)
    dim(ax, (X(rad[0] - 0.7), yc - RIB_T / 2), (X(rad[-1] + 0.7), yc - RIB_T / 2), -4.5, f"winding {rad[-1]-rad[0]+WIRE:.2f}  (R {rad[0]-0.7:.2f} \u2192 R {rad[-1]+0.7:.2f})", fs=5.9)
    dim(ax, (X(RIB_A), yc - RIB_T / 2), (X(RIB_B), yc - RIB_T / 2), -10, f"rib {RIB_B-RIB_A:.2f}   (4.23 past the first and last wire)", fs=5.9)
    txt(ax, X(RIB_A), yc + 6.6, "eye side", fs=5.4, ha="left"); txt(ax, X(RIB_B), yc + 6.6, "rim side", fs=5.4, ha="right")
    # ---- detail C, 6:1: left pair in the free span, right pair in a rib
    kc = 6.0; dy = 137; c1 = 184; c2 = c1 + PITCH * kc
    txt(ax, x0 - 2, 162, "DETAIL C  \u2013  two adjacent turns, free span between ribs (6:1)", fs=7.0, w="bold")
    for c_ in (c1, c2): cable_xsec(ax, c_, dy, kc)
    top, bot = dy + SCORE / 2 * kc, dy - SCORE / 2 * kc; rw = WIRE / 2 * kc
    dim(ax, (c1, top + rw), (c2, top + rw), 4.2, f"pitch {PITCH:.2f}", fs=6.0)
    dim(ax, (c1 + rw, bot - rw + 2.5), (c2 - rw, bot - rw + 2.5), -6, f"{GAP:.2f}", fs=6.0)
    dim(ax, (c1 - rw + 1.5, bot + rw), (c1 - rw + 1.5, top - rw), 7, f"{FACE_GAP:.3f} (\u03c6)", fs=6.0, side=1, rot=90)
    txt(ax, c2 + rw + 3, top, "face A", fs=6.0, w="bold"); txt(ax, c2 + rw + 3, bot, "face B", fs=6.0, w="bold")
    for i, t_ in enumerate(("wire: copper \u00d81.30, \u00d81.40 over enamel", "all gaps: wire edge to wire edge", "0.08 Kapton only where the wire", "sits in a rib groove (seat \u00d81.56)")):
        txt(ax, c2 + rw + 16, dy + 6 - i * 3.6, t_, fs=5.6)
    rows = [("PARAMETER", "VALUE"),
            ("coil diameter (\u03c6\u2077) / eye (\u03c6\u00b3)", f"{COIL:.2f} / {EYE:.2f} mm"),
            ("wire", "enamelled copper, 1.30 bare / 1.40 over enamel"),
            ("turns per face", "36 passes at node 9 (35 full revolutions)"),
            ("turn pitch / turn gap", f"{PITCH:.2f} / {GAP:.2f} mm"),
            ("gap face A \u2013 face B", f"{FACE_GAP:.3f} mm (\u03c6)"),
            ("first / last wire centre", f"R {R0:.2f} / R {Rend:.2f} mm"),
            ("wire per face / per coil", f"{LCOND/1000:.2f} / {2*LCOND/1000:.2f} m, plus leads"),
            ("thickness: winding / rib", f"{CW:.2f} / {RIB_T:.2f} mm"),
            ("inductance L", "654 \u00b5H  (computed)"),
            ("self-capacitance C_eq", "70 pF  (computed, with 9 v12 spacers)"),
            ("single-coil resonance", "742 kHz  (computed, a result not a target)")]
    table(ax, 166, 104, "COIL SCHEDULE", rows, [0, 48], rh=3.5, w=124)
    titleblock(ax, 1, "COIL  \u2013  front view, section through node 9, detail C", "1:2 (view)   1:1 (section)   6:1 (detail)", "dimensions in mm \u00b7 gaps are wire edge to wire edge")
    return fig

# =====================================================================  SHEET 2  : vertical section A-A
def sheet2():
    fig, ax = new_page(); S = Sheet(0.25, 148.5, 97)
    P = S.P
    # planes and axis
    z0 = 0; z1 = COIL
    for z in (z0, z1):
        line(ax, P(-OD / 2 - 55, z), P(OD / 2 + 55, z), 0.2, c=GREY, ls=(0, (6, 2)))
    line(ax, P(0, -20), P(0, COIL + 40), 0.2, c=RED, ls=(0, (9, 1.5, 1.5, 1.5)))
    txt(ax, P(0, 0)[0] - 1.8, P(0, COIL)[1] + 6.5, "torus axis", fs=5.4, ha="center", c=RED, rot=90)
    cz = rc  # centre height
    right = P(R, cz); left = P(-R, cz)
    draw_coil_face(ax, S, right[0], right[1], mirror=False, col="#efc9a2")
    draw_coil_face(ax, S, left[0], left[1], mirror=True, col="#efc9a2")
    for c_ in (right, left): centre(ax, c_, rc * S.k, 4)
    # hub circle (kissing) dashed
    C = P(0, cz)
    ax.add_patch(Circle(C, rh * S.k, fill=False, ec=GRN, lw=0.3 * PT, ls=(0, (4, 2)), zorder=4))
    # contact points
    Bp = P(R, z0); Tp = P(R, z1); Bm = P(-R, z0); Tm = P(-R, z1)
    for p in (Bp, Tp, Bm, Tm): ax.add_patch(Circle(p, 0.9, fc=RED, ec=RED, zorder=7))
    ax.add_patch(Circle(C, 0.9, fc=BLUE, ec=BLUE, zorder=7))
    # construction: C-B, C-T lines (both sides), equator
    for q in (Bp, Tp, Bm, Tm): line(ax, C, q, 0.3, c=BLUE, z=5)
    line(ax, P(-R - rc, cz), P(R + rc, cz), 0.2, c=BLUE, ls=(0, (3, 1.6)), z=4)
    # golden right triangle C-Pc-B filled
    ax.add_patch(Polygon([C, right, Bp], closed=True, fc="#d6e4f7", ec="none", alpha=0.55, zorder=1.5))
    # right-angle mark at Pc
    s_ = 2.2; ax.add_patch(Polygon([(right[0] - s_, right[1]), (right[0] - s_, right[1] - s_), (right[0], right[1] - s_)], closed=False, fill=False, ec=BLUE, lw=0.25 * PT, zorder=6))
    # angles at C (right side)
    th = math.degrees(math.atan(rc / R))      # 31.7175
    arcmark(ax, C, -th, th, 17, "", col=BLUE)
    txt(ax, C[0] + 18.3, C[1], "\u2220BCT = 63.435\u00b0", fs=6.3, ha="left", c=BLUE, bg=True, w="bold")
    arcmark(ax, C, 0, th, 29, "", col=BLUE); txt(ax, C[0] + 30.2, C[1] + 8.0, f"{th:.3f}\u00b0", fs=6.2, ha="left", c=BLUE, bg=True, w="bold")
    arcmark(ax, C, -90, -th, 11.5, "", col=BLUE)
    txt(ax, C[0] + 2.5, C[1] - 14.5, "58.283\u00b0", fs=6.2, ha="left", c=BLUE, bg=True, w="bold")
    # tangent lines from C to coil circle
    ta = math.degrees(math.asin(rc / R))      # 38.17
    for sg in (1, -1):
        tl = math.sqrt(R * R - rc * rc)
        ex = C[0] + tl * S.k * math.cos(math.radians(sg * ta)); ey = C[1] + tl * S.k * math.sin(math.radians(sg * ta))
        line(ax, C, (ex, ey), 0.2, c=GRN, ls=(0, (4, 1.5)), z=4)
    arcmark(ax, C, 0, ta, 40, "", col=GRN)
    txt(ax, C[0] + 41.4, C[1] + 22.8, f"{ta:.3f}\u00b0 tangent", fs=5.9, ha="left", c=GRN, bg=True, w="bold")
    # external tangents from X (left rim) to right coil: half angle asin(phi^-3)
    X = P(-OD / 2, cz); kt = math.degrees(math.asin(phi ** -3))
    L_ = (R + OD / 2) * S.k * 0.93
    for sg in (1, -1):
        # tangent point on right circle: from X along direction angle
        d = math.sqrt((R + OD / 2) ** 2 - rc ** 2) if False else None
    # exact tangent length from X to the right coil circle:
    dX = (OD / 2 + R); tlen = math.sqrt(dX ** 2 - rc ** 2)
    ang_t = math.degrees(math.asin(rc / dX))   # angle between X->Pc and tangent
    for sg in (1, -1):
        e = (X[0] + tlen * S.k * math.cos(math.radians(sg * ang_t)), X[1] + tlen * S.k * math.sin(math.radians(sg * ang_t)))
        line(ax, X, e, 0.2, c="#7a3db8", ls=(0, (2, 1.4)), z=4)
    # the kissing tangents (hub circle <-> coil) have half-angle asin(phi^-3):
    for sg in (1, -1):
        e = (X[0] + (OD / 2 + R + rc) * S.k * math.cos(math.radians(sg * kt)) * 0.0, 0)
    for sg in (1, -1):
        # tangent to hub circle from X : length sqrt(|XC|^2 - rh^2), |XC| = OD/2
        tl2 = math.sqrt((OD / 2) ** 2 - rh ** 2)
        a_h = math.degrees(math.asin(rh / (OD / 2)))
        e = (X[0] + tl2 * S.k * math.cos(math.radians(sg * a_h)), X[1] + tl2 * S.k * math.sin(math.radians(sg * a_h)))
        line(ax, X, e, 0.28, c="#7a3db8", z=4)
    arcmark(ax, X, 0, kt, 24, "", col="#7a3db8")
    txt(ax, X[0] + 26.5, X[1] + 7.6, f"{kt:.3f}\u00b0 = asin \u03c6\u207b\u00b3", fs=5.9, ha="left", c="#7a3db8", bg=True, w="bold")
    # pentagon inscribed in right coil circle with vertex at B
    pts = [(right[0] + rc * S.k * math.cos(math.radians(-90 + 72 * i)), right[1] + rc * S.k * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
    ax.add_patch(Polygon(pts, closed=True, fill=False, ec=RED, lw=0.3 * PT, ls=(0, (5, 1.8)), zorder=4))
    for v in pts: ax.add_patch(Circle(v, 0.55, fc=RED, ec=RED, zorder=6))
    # labels pentagon
    txt(ax, right[0] + 6, right[1] - 22, "108\u00b0", fs=6.0, c=RED, bg=True, w="bold")
    arcmark(ax, right, -90, -18, 9, "72\u00b0", tr=13.5, col=RED, fs=6.0)
    # labels of right triangle sides
    txt(ax, (C[0] + right[0]) / 2, C[1] + 2.6, f"R {R:.2f}", fs=6.2, ha="center", c=BLUE, bg=True)
    txt(ax, right[0] + 1.2, (right[1] + Bp[1]) / 2 - 12, f"r {rc:.2f}", fs=6.2, ha="left", c=BLUE, bg=True)
    mid = ((C[0] + Bp[0]) / 2, (C[1] + Bp[1]) / 2)
    txt(ax, mid[0] - 3.0, mid[1] - 2.6, f"CB {math.hypot(R, rc):.2f}", fs=6.0, ha="center", c=BLUE, bg=True, rot=-math.degrees(math.atan(rc / R)) )
    # point labels
    for p, s_, dx_, dy_ in ((Bp, "B", 2.5, 2.8), (Tp, "T", 2.5, 3.0), (Bm, "B'", -4.5, 2.8), (Tm, "T'", -4.5, 3.0), (C, "C", 2.0, -3.2)):
        txt(ax, p[0] + dx_, p[1] + dy_, s_, fs=6.8, w="bold", c=RED if s_ != "C" else BLUE)
    # ---------- dimensions
    yb = P(0, 0)[1]
    ex0 = lambda xr: P(xr, 0)[0]
    # hub dimension (extension from equator down)
    for xr in (-rh, rh): line(ax, P(xr, cz), (P(xr, 0)[0], yb - 7), 0.12, c=GREY, ls=(0, (2, 2)))
    for xr in (-R, R): line(ax, P(xr, 0), (P(xr, 0)[0], yb - 15), 0.12, c=GREY, ls=(0, (2, 2)))
    for xr in (-OD / 2, OD / 2): line(ax, P(xr, cz), (P(xr, 0)[0], yb - 23), 0.12, c=GREY, ls=(0, (2, 2)))
    def hdim(x1, x2, yy, text):
        a = (P(x1, 0)[0], yy); b = (P(x2, 0)[0], yy)
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<|-|>", lw=0.25 * PT, color=BLK, shrinkA=0, shrinkB=0, mutation_scale=4.5), zorder=4)
        txt(ax, (a[0] + b[0]) / 2, yy + 1.9, text, fs=6.5, ha="center", bg=True)
    hdim(-rh, rh, yb - 6, f"BORE  \u00d8{HUB:.2f}  (\u03c6\u2076 = {HUB/10:.3f} cm)")
    hdim(-R, R, yb - 14, f"COIL CENTRES  {2*R:.2f}  (\u03c6\u2078 = {2*R/10:.3f} cm)")
    hdim(-OD / 2, OD / 2, yb - 22, f"OVERALL  \u00d8{OD:.2f}  (\u03c6\u2079 = {OD/10:.3f} cm)")
    # vertical dims right
    xr_ = P(OD / 2 + 16, 0)[0]
    for z, yy in ((0, 0), (COIL, 0)): line(ax, P(OD / 2 + 3, z), (xr_ + 2, P(0, z)[1]), 0.12, c=GREY, ls=(0, (2, 2)))
    ax.annotate("", xy=(xr_, P(0, COIL)[1]), xytext=(xr_, P(0, 0)[1]), arrowprops=dict(arrowstyle="<|-|>", lw=0.25 * PT, color=BLK, shrinkA=0, shrinkB=0, mutation_scale=4.5))
    txt(ax, xr_ + 1.8, P(0, COIL / 2)[1], f"CYLINDER HEIGHT {COIL:.2f}  (= coil \u00d8, \u03c6\u2077)", fs=6.2, rot=90, ha="center", bg=True)
    # radius row on top
    yt = P(0, COIL)[1] + 12
    ax.annotate("", xy=(P(R, 0)[0], yt), xytext=(P(0, 0)[0], yt), arrowprops=dict(arrowstyle="<|-|>", lw=0.25 * PT, color=BLK, shrinkA=0, shrinkB=0, mutation_scale=4.5))
    line(ax, P(R, COIL), (P(R, 0)[0], yt + 2), 0.12, c=GREY, ls=(0, (2, 2))); line(ax, P(0, COIL), (P(0, 0)[0], yt + 2), 0.12, c=GREY, ls=(0, (2, 2)))
    txt(ax, (P(0, 0)[0] + P(R, 0)[0]) / 2, yt + 2.0, f"R {R:.2f}  (\u03c6\u2078/2)", fs=6.3, ha="center", bg=True)
    ax.annotate("", xy=(P(R + rc, 0)[0], yt - 6), xytext=(P(R - rc, 0)[0], yt - 6), arrowprops=dict(arrowstyle="<|-|>", lw=0.25 * PT, color=BLK, shrinkA=0, shrinkB=0, mutation_scale=4.5))
    txt(ax, P(R, 0)[0], yt - 3.9, f"COIL \u00d8{COIL:.2f} (\u03c6\u2077)", fs=6.3, ha="center", bg=True)
    line(ax, P(R - rc, COIL), (P(R - rc, 0)[0], yt - 4), 0.12, c=GREY, ls=(0, (2, 2))); line(ax, P(R + rc, COIL), (P(R + rc, 0)[0], yt - 4), 0.12, c=GREY, ls=(0, (2, 2)))
    # eye call-out and coil labels
    line(ax, (right[0] + 1.0, right[1] + 4.0), (right[0] + 28, right[1] + 33), 0.15)
    txt(ax, right[0] + 28.5, right[1] + 33.5, f"EYE \u00d8{EYE:.2f}", fs=5.8, ha="left", bg=True)
    txt(ax, right[0], right[1] - rc * S.k - 4.2, "COIL #1  (azimuth 0\u00b0)", fs=5.8, ha="center", w="bold")
    txt(ax, left[0], left[1] - rc * S.k - 4.2, "COIL #7  (azimuth 180\u00b0, seen mirrored)", fs=5.8, ha="center", w="bold")
    txt(ax, 148.5, 197, "VERTICAL SECTION A\u2013A  \u2013  through the torus axis, in the plane of coils #1 and #7 (180\u00b0 apart)", fs=8.0, ha="center", w="bold")
    txt(ax, 148.5, 193, "coils stand in meridian planes (30\u00b0 pitch), so the section plane contains two coils face-on; bore \u00d8179.44 lies between them", fs=5.8, ha="center")
    # tables
    rows = [("ANGLE", "VALUE", "DEFINITION / SOURCE"),
            ("\u2220BCT (contact points B, T seen from C)", "63.4349\u00b0", "2\u00b7atan(1/\u03c6) = atan 2 = icosahedron edge central angle \u2013 exact"),
            ("half-angle to equator", f"{th:.4f}\u00b0", "atan(r/R) = atan(1/\u03c6)"),
            ("cone half-angle from axis", f"{90-th:.4f}\u00b0", "atan(R/r) = atan \u03c6"),
            ("tangent half-angle C \u2192 coil circle", f"{ta:.4f}\u00b0", "asin(r/R) = asin(1/\u03c6)  ; full 76.345\u00b0"),
            ("tangent half-angle X \u2192 hub & far coil", f"{kt:.4f}\u00b0", f"asin((r\u2212r_h)/(r+r_h)) = asin \u03c6\u207b\u00b3 ; full {2*kt:.3f}\u00b0 ; X = rim point of coil #7"),
            ("pentagon in coil circle", "72\u00b0 / 108\u00b0 / 36\u00b0", "centre / interior / base ; side 170.66, diagonal 276.13 = CB = 2r sin72\u00b0"),
            ("coil pitch (azimuth)", "30\u00b0 (15\u00b0)", "12 coils (24-coil option)")]
    table(ax, 9, 66, "ANGLE SCHEDULE  (blue = at C, violet = from X, red = pentagon, green = tangents)", rows, [0, 62, 86], rh=3.45, w=157, fs=5.3)
    rows2 = [("LENGTH", "mm", "\u03c6-power"),
             ("bore \u00d8", f"{HUB:.2f}", "\u03c6\u2076"), ("coil \u00d8 = cylinder h.", f"{COIL:.2f}", "\u03c6\u2077"),
             ("coil centres", f"{2*R:.2f}", "\u03c6\u2078"), ("overall \u00d8", f"{OD:.2f}", "\u03c6\u2079")]
    table(ax, 172, 69.5, "LINEAR SCHEDULE   (R/r = %.5f = \u03c6 ; 2R : coil \u00d8 = \u03c6)" % (R / rc), rows2, [0, 40, 62], rh=3.45, w=116, fs=5.5)
    scalebar(ax, 12, 22, S.k, 200, "1:4")
    titleblock(ax, 2, "VERTICAL SECTION A\u2013A \u2013 two opposite coils, bore, angles", "1:4", "B,T = contact points on the cylinder planes; C = axis at mid-height", x0=170, w=120)
    return fig

# =====================================================================  SHEET 3  : horizontal section
def sheet3():
    fig, ax = new_page(); S = Sheet(0.2, 92, 108); P = S.P; O = P(0, 0)
    # circles
    for d_, ls_, lw_, c_ in ((OD, "-", 0.5, BLK), (HUB, "-", 0.5, BLK), (2 * R, (0, (9, 1.5, 1.5, 1.5)), 0.2, RED)):
        ax.add_patch(Circle(O, d_ / 2 * S.k, fill=False, ec=c_, lw=lw_ * PT, ls=ls_, zorder=3))
    centre(ax, O, OD / 2 * S.k, 8)
    # 24-coil option lines
    for i in range(12):
        a = math.radians(30 * i + 15)
        line(ax, (O[0] + rh * S.k * math.cos(a), O[1] + rh * S.k * math.sin(a)), (O[0] + OD / 2 * S.k * math.cos(a), O[1] + OD / 2 * S.k * math.sin(a)), 0.12, c=GREY, ls=(0, (2, 2)), z=1)
    # coil strips with cut cable sections
    outer_r = [R0 + PITCH * m for m in range(NT)]               # alpha = 0 side  (outwards)
    inner_r = [R0 + PITCH * (m + 0.5) for m in range(NT - 1)]       # alpha = pi side (towards hub)
    for i in range(12):
        a = math.radians(30 * i); u = np.array([math.cos(a), math.sin(a)]); n = np.array([-math.sin(a), math.cos(a)])
        # former envelope
        corners = [P(*(rh * u + n * CW / 2)), P(*((rh + COIL) * u + n * CW / 2)), P(*((rh + COIL) * u - n * CW / 2)), P(*(rh * u - n * CW / 2))]
        ax.add_patch(Polygon(corners, closed=True, fill=False, ec=GREY, lw=0.15 * PT, zorder=2))
        rects = [R + r_ for r_ in outer_r] + [R - r_ for r_ in inner_r]
        for rr in rects:
            for off in (-SCORE / 2, SCORE / 2):
                c0 = rr * u + off * n; h = WIRE / 2
                ax.add_patch(Polygon([P(*(c0 + h * (sx * u + sy * n))) for sx, sy in ((1, 1), (1, -1), (-1, -1), (-1, 1))], closed=True, fc=CU, ec="none", zorder=4))
        # eye gap mark at coil centre
        # coil number / azimuth label
        if i in (0, 6):
            sg = 1 if i == 0 else -1
            xx = O[0] + sg * (OD / 2 + 28) * S.k
            txt(ax, xx, O[1] + 2.1, f"#{i+1}", fs=5.8, ha="center", w="bold"); txt(ax, xx, O[1] - 2.1, f"{30*i}\u00b0", fs=5.0, ha="center", c=BLUE)
        else:
            lp = (OD / 2 + 32) * u; lp2 = (OD / 2 + 14) * u
            txt(ax, P(*lp)[0], P(*lp)[1], f"#{i+1}", fs=5.8, ha="center", w="bold")
            txt(ax, P(*lp2)[0], P(*lp2)[1], f"{30*i}\u00b0", fs=5.0, ha="center", c=BLUE)
    # pentagon construction (dashed): vertices at coil #1 centre, #7 centre, and three more
    rho = COIL / (2 * math.sin(math.radians(36)))
    yc = -rho * math.sin(math.radians(54)) * 0 + (0 - rho * math.cos(math.radians(72)))   # centre y so that shoulders at y=0
    yc = -rho * math.cos(math.radians(72)) * 1.0
    verts = [(rho * math.cos(math.radians(90 + 72 * i)), yc + rho * math.sin(math.radians(90 + 72 * i))) for i in range(5)]
    # verify: shoulders at (+-R, 0)
    vp = [P(*v) for v in verts]
    ax.add_patch(Polygon(vp, closed=True, fill=False, ec=RED, lw=0.35 * PT, ls=(0, (5, 1.8)), zorder=5))
    for v_, lab, dx, dy in zip(vp, ("B", "C", "D", "E", "A"), (0, -4, -3, 3, 4), (4, 3, -4, -4, 3)):
        ax.add_patch(Circle(v_, 0.7, fc=RED, ec=RED, zorder=7)); txt(ax, v_[0] + dx, v_[1] + dy, lab, fs=6.5, c=RED, w="bold", ha="center")
    # dimensions: side and diagonal
    Aq, Cq = vp[4], vp[1]
    dim(ax, Cq, Aq, -0.001, "", fs=1)
    txt(ax, O[0], O[1] - 3.1, f"diagonal AC = {2*R:.2f} = \u03c6\u2078/10 \u00b7 coil centres #7\u2013#1", fs=5.6, ha="center", c=RED, bg=True)
    mAB = ((vp[0][0] + vp[4][0]) / 2, (vp[0][1] + vp[4][1]) / 2)
    txt(ax, mAB[0] + 12, mAB[1] + 6, f"side {COIL:.2f}", fs=5.6, c=RED, ha="center", bg=True, rot=-math.degrees(math.atan2(vp[0][1] - vp[4][1], vp[4][0] - vp[0][0])))
    # coil #1 detail labels
    c1 = P(R, 0)
    # dims: hub gap, rim gap
    a1 = math.radians(0); a2 = math.radians(30)
    h1 = (rh * math.cos(a1), rh * math.sin(a1)); h2 = (rh * math.cos(a2), rh * math.sin(a2))
    dim(ax, P(*h1), P(*h2), -4.5, "46.44", fs=5.6, side=1)
    q1 = ((OD / 2) * math.cos(a1), (OD / 2) * math.sin(a1)); q2 = ((OD / 2) * math.cos(a2), (OD / 2) * math.sin(a2))
    # angle marks near hub
    arcmark(ax, O, 0, 30, 4.4, "30\u00b0", tr=6.6, col=BLUE, fs=5.8)
    arcmark(ax, O, 30, 45, 27, "15\u00b0", tr=30.0, col=GREY, fs=5.6)
    txt(ax, O[0] + 29, O[1] + 36, "24-coil option", fs=5.0, c=GREY, ha="left")
    # circle labels
    def lab_c(d_, ang, text, c_=BLK):
        a = math.radians(ang); p = (O[0] + d_ / 2 * S.k * math.cos(a), O[1] + d_ / 2 * S.k * math.sin(a))
        txt(ax, p[0], p[1], text, fs=5.4, ha="center", c=c_, bg=True)
    lab_c(OD, 135, f"\u00d8{OD:.2f}  \u03c6\u2079"); lab_c(2 * R, 118, f"\u00d8{2*R:.2f}  \u03c6\u2078", RED); txt(ax, O[0], O[1] + 11.5, f"\u00d8{HUB:.2f} \u03c6\u2076", fs=5.4, ha="center", bg=True)
    txt(ax, 92, 197, "HORIZONTAL SECTION B\u2013B  \u2013  equatorial plane z = 145.17 (mid-height of the coils)", fs=8.0, ha="center", w="bold")
    txt(ax, 92, 193, "12 coils cut across their diameters; the two wire faces of every coil are drawn to scale", fs=5.8, ha="center")
    scalebar(ax, 12, 17, S.k, 200, "1:5")
    # tables right
    rows = [("PLAN DATA", "mm"),
            ("hub \u00d8 (\u03c6\u2076)", f"{HUB:.2f}"), ("coil-centre circle \u00d8 (\u03c6\u2078)", f"{2*R:.2f}"), ("overall \u00d8 (\u03c6\u2079)", f"{OD:.2f}"),
            ("hub clear gap, coil to coil (chord \u2212 rib 6.79)", f"{2*rh*math.sin(math.radians(15))-RIB_T:.2f}"),
            ("hub chord / rim chord", f"{2*rh*math.sin(math.radians(15)):.2f} / {OD*math.sin(math.radians(15)):.2f}"),
            ("24-coil option: hub chord", f"{2*rh*math.sin(math.radians(7.5)):.2f}"),
            ("coil planes", "12 \u00d7 30\u00b0 (6 diametral planes)")]
    table(ax, 176, 192, "", rows, [0, 70], rh=3.5, w=112, fs=5.5)
    rows = [("PENTAGON  ABCDE  (construction)", ""),
            ("side AB = coil \u00d8 (\u03c6\u2077)", f"{COIL:.2f}"), ("diagonal AC = coil centres (\u03c6\u2078)", f"{2*R:.2f}"),
            ("circumradius side/(2 sin 36\u00b0)", f"{rho:.2f}"), ("height of B above AC (= side sin 36\u00b0\u00b7\u2026)", f"{verts[0][1]:.2f}"),
            ("D, E: x = \u2213coil radius, y", f"{verts[2][0]:.2f} / {verts[2][1]:.2f}"),
            ("interior angle / central angle", "108\u00b0 / 72\u00b0"), ("diagonal : side", f"{2*R/COIL:.5f} = \u03c6")]
    table(ax, 176, 152, "", rows, [0, 72], rh=3.5, w=112, fs=5.5)
    notes = ["READING THE FRAME",
             "\u2022 The 12 meridian planes give 12-fold (dodecagonal) azimuthal symmetry; the pentagonal /",
             "  icosahedral content lives in the meridian section (sheet 2): contact angle 63.435\u00b0 = atan 2,",
             "  R/r = \u03c6, diagonal : side = \u03c6.",
             "\u2022 Pentagon ABCDE is a CONSTRUCTION, not a member: its diagonal AC joins the centres of",
             "  coils #7 and #1 and its side equals the coil diameter. B lies on coil plane #4 (90\u00b0);",
             "  D, E fall 2.3\u00b0 off the 30\u00b0 grid (at \u221262.3\u00b0, \u2212117.7\u00b0).",
             "\u2022 Dashed grey radials = positions of the extra 12 coils in the 24-coil option (15\u00b0 pitch,",
             "  hub chord 23.4 mm)."]
    yy = 118
    for i, s_ in enumerate(notes):
        txt(ax, 176, yy - i * 3.5, s_, fs=5.6 if i else 6.6, w="bold" if i == 0 else "normal")
    titleblock(ax, 3, "HORIZONTAL SECTION B\u2013B \u2013 pentagonal / dodecagonal frame", "1:5", "equatorial plane z = 145.17 ; wire sections in copper", x0=176, w=114)
    return fig

# =====================================================================  SHEET 4  : wiring
def resistor(ax, p, L=10, h=2.6, rot=0):
    x, y = p; w_, h_ = (L, h) if not rot else (h, L)
    ax.add_patch(Rectangle((x - w_ / 2, y - h_ / 2), w_, h_, fc="white", ec=BLK, lw=0.35 * PT, zorder=6))

def sheet4():
    fig, ax = new_page(); O = np.array([92.0, 106.0]); ra, rb = 42.0, 66.0
    txt(ax, 92, 199, "RING WIRING  \u2013  12 coils, 24 rail capacitors", fs=7.8, ha="center", w="bold")
    txt(ax, 92, 195, "schematic, not to scale; coil 1 drawn at the right, numbering counter-clockwise", fs=5.6, ha="center")
    pt = lambda r, deg: O + r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
    for r_, c_ in ((ra, BLUE), (rb, RED)):
        for i in range(12):
            a0 = 30 * i; g = math.degrees(1.0 / r_)
            for lo, hi in ((a0, a0 + 15 - g), (a0 + 15 + g, a0 + 30)):
                th = np.radians(np.linspace(lo, hi, 30)); ax.plot(O[0] + r_ * np.cos(th), O[1] + r_ * np.sin(th), c=c_, lw=0.45 * PT, zorder=3)
            for sgn in (-1, 1):
                m = a0 + 15 + sgn * g; p = pt(r_ - 2.4, m); q = pt(r_ + 2.4, m); line(ax, p, q, 0.5, c=c_, z=4)
    for i in range(12):
        a_ = 30 * i; p, q = pt(ra, a_), pt(rb, a_)
        u = (q - p) / np.linalg.norm(q - p); n = np.array([-u[1], u[0]]); L = np.linalg.norm(q - p)
        t = np.linspace(0, 1, 200); env = np.where((t > 0.2) & (t < 0.8), 1.0, 0.0)
        path = p[None] + (t * L)[:, None] * u[None] + (1.7 * np.abs(np.sin((t - 0.2) / 0.6 * math.pi * 5)) * env)[:, None] * n[None]
        ax.plot(path[:, 0], path[:, 1], c=CU, lw=0.5 * PT, zorder=4)
        for z_ in (p, q): ax.add_patch(Circle(z_, 0.8, fc=BLK, ec=BLK, zorder=6))
        lp = pt(rb + 5.5, a_ + (4.5 if i in (0, 3) else 0)); txt(ax, lp[0], lp[1], str(i + 1), fs=7.0, ha="center", w="bold")
    txt(ax, O[0], O[1] + 27, "RING A (inner, blue)", fs=6.2, ha="center", c=BLUE, w="bold"); txt(ax, O[0], O[1] + 23.4, "joins the A-inner coil ends", fs=5.4, ha="center", c=BLUE)
    txt(ax, O[0], O[1] - 23, "RING B (outer, red)", fs=6.2, ha="center", c=RED, w="bold"); txt(ax, O[0], O[1] - 26.6, "joins the B-outer coil ends", fs=5.4, ha="center", c=RED)
    f1, f4 = pt(ra, 0), pt(rb, 90)
    for f_, t_, d_ in ((f1, "FEED 1:  1A", (-3, -4.4)), (f4, "FEED 2:  4B", (-15, 5.2))):
        ax.add_patch(Circle(f_, 2.0, fill=False, ec=GRN, lw=0.7 * PT, zorder=8)); txt(ax, f_[0] + d_[0], f_[1] + d_[1], t_, fs=6.4, c=GRN, w="bold", ha="right" if d_[0] == -3 else "center", bg=True, z=9)
    txt(ax, O[0], O[1] + 5, "every gap in a ring:", fs=5.8, ha="center"); txt(ax, O[0], O[1] + 1.4, "one capacitor, 220 pF 2000 V", fs=5.8, ha="center", w="bold"); txt(ax, O[0], O[1] - 2.2, "(12 in ring A + 12 in ring B)", fs=5.8, ha="center")
    # ---- feed circuit
    x0 = 178; txt(ax, x0, 199, "SUPPLY AND SPARK GAP", fs=7.8, w="bold")
    yp, ym = 184, 158
    ax.add_patch(Rectangle((x0, ym - 5), 24, yp - ym + 10, fc="#f3f3f3", ec=BLK, lw=0.5 * PT, zorder=3))
    for i, t_ in enumerate(("HVGD-10", "1\u201310 kV", "\u2264 5 mA")): txt(ax, x0 + 12, 175 - 4 * i, t_, fs=6.2, ha="center", w="bold" if i == 0 else "normal")
    txt(ax, x0 + 22.5, yp, "+", fs=8, ha="right", w="bold"); txt(ax, x0 + 22.5, ym, "\u2212", fs=8, ha="right", w="bold")
    xg = x0 + 66; xb = x0 + 55
    line(ax, (xb, yp), (xb, 174.5), 0.4); line(ax, (xb, ym), (xb, 167.5), 0.4)
    ax.add_patch(Rectangle((xb - 1.3, 167.5), 2.6, 7, fc="white", ec=BLK, lw=0.5 * PT, zorder=6))
    for y_ in (yp, ym): ax.add_patch(Circle((xb, y_), 0.9, fc=BLK, ec=BLK, zorder=6))
    txt(ax, xb - 2.6, 172.8, "BLEEDER", fs=5.6, ha="right", w="bold"); txt(ax, xb - 2.6, 169.4, "47 or 68 M\u03a9", fs=5.6, ha="right")
    for y_, nm in ((yp, "R1  10 M\u03a9"), (ym, "R2  10 M\u03a9")):
        line(ax, (x0 + 24, y_), (xg + 26, y_), 0.4); resistor(ax, (x0 + 42, y_)); txt(ax, x0 + 42, y_ + 4, nm, fs=6.0, ha="center", w="bold")
        ax.add_patch(Circle((xg, y_), 0.9, fc=BLK, ec=BLK, zorder=6))
    line(ax, (xg, yp), (xg, 174), 0.6); line(ax, (xg, ym), (xg, 168), 0.6)
    ax.add_patch(Circle((xg, 174), 1.3, fc="#777777", ec=BLK, lw=0.2 * PT, zorder=6)); ax.add_patch(Polygon([(xg - 1.2, 167), (xg + 1.2, 167), (xg, 171.2)], closed=True, fc="#777777", ec=BLK, lw=0.2 * PT, zorder=6))
    txt(ax, xg + 3, 175, "round (+)", fs=5.6); txt(ax, xg + 3, 168, "pointed (\u2212)", fs=5.6); txt(ax, xg + 3, 171.5, "SPARK GAP", fs=6.0, w="bold")
    for y_, t_ in ((yp, "to 4B"), (ym, "to 1A")):
        ax.add_patch(Circle((xg + 26, y_), 1.2, fill=False, ec=GRN, lw=0.6 * PT, zorder=8)); txt(ax, xg + 28.5, y_, t_, fs=6.6, c=GRN, w="bold")
    txt(ax, xg + 13, yp - 3.4, "< 10 cm", fs=5.4, ha="center", style="italic"); txt(ax, xg + 13, ym + 3.4, "< 10 cm", fs=5.4, ha="center", style="italic")
    rows = [("OPERATING POINT (computed)", "VALUE"),
            ("maximum voltage anywhere on the ring", "3.0 kV"),
            ("highest supply setting", "3.8 kV  (at 10 kV, gap not firing: 7 \u2013 8 kV on the ring)"),
            ("recommended firing voltage", "2.0 \u2013 2.4 kV"),
            ("voltage per rail capacitor at 2.25 kV", "750 V  (rated 2000 VDC)"),
            ("highest coil voltage after a 2.25 kV spark", "1.5 kV  (0.76 kV face to face)"),
            ("capacitance seen by the supply", "196 pF + strays"),
            ("energy per spark at 2.25 kV", "0.5 mJ"),
            ("spark rate at 2.25 kV", "50 \u2013 180 per second for 2.9 \u2013 3.8 kV on the supply"),
            ("3 kV limit is kept by", "the supply setting and the gap, not by a component")]
    table(ax, x0, 146, "", rows, [0, 52], rh=3.7, w=110, fs=5.4)
    warn = ["DANGER \u2013 HIGH VOLTAGE. The supply side of R1 and R2 reaches 10 kV.",
            "Switch off, unplug, wait 1 minute, then short BOTH ends of EVERY capacitor",
            "with a grounded discharge stick before touching anything. See SAFETY.md."]
    ax.add_patch(Rectangle((x0 - 1, 86), 111, 15, fc="#fdecea", ec=RED, lw=0.6 * PT, zorder=1))
    for i, t_ in enumerate(warn): txt(ax, x0 + 1, 97.5 - 4 * i, t_, fs=5.7, c=RED, w="bold" if i == 0 else "normal")
    ns = ["Why 1A to 4B: crossing from ring A to ring B is what drives the n = 0 (toroidal) mode;",
          "the 90\u00b0 step cancels n = 2 and n = 6. A single gap gives a standing pattern; a rotating",
          "one needs two feeds a quarter period apart.",
          "At DC each coil is a short circuit, so 1A\u20131B and 4A\u20134B charge together: 3 capacitor",
          "steps on the short side, 9 on the long side.",
          "Not yet built or measured. Work in progress."]
    for i, t_ in enumerate(ns): txt(ax, x0, 78 - 3.7 * i, t_, fs=5.5, w="bold" if i == 5 else "normal")
    titleblock(ax, 4, "WIRING  \u2013  ring, supply, spark gap, safety bleeder", "none (schematic)", "values from simulation/spark_transient.py", x0=176, w=114)
    return fig

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    figs = [("1_coil", sheet1), ("2_vertical-section", sheet2), ("3_horizontal-section", sheet3), ("4_wiring", sheet4)]
    with PdfPages(os.path.join(OUT, "GoldenTorus_A4_landscape_set.pdf")) as pdf:
        for name, fn in figs:
            f = fn(); pdf.savefig(f); f.savefig(os.path.join(OUT, f"GoldenTorus_sheet{name}.pdf"))
            f.savefig(os.path.join(OUT, f"GoldenTorus_sheet{name}.svg")); f.savefig(os.path.join(OUT, f"GoldenTorus_sheet{name}_300dpi.png"), dpi=300)
            if "--audit" in sys.argv: audit(f, name)
            plt.close(f); print("ok", name)
