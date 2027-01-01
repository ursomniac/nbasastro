"""FOV 5 -- fig-lacaille-slit: how Lacaille observed the whole southern sky through a narrow slit in the roof.
Sourced: 10 cm opening; 3-deg field; lens 13.5 mm; telescope 75.7 cm long (Cozens ch. 2); telescope fixed to the quadrant in
the meridian, left alone all night, then set to another height (Cahiers Clairaut 144; DSB); survey from the Tropic of
Capricorn to the south pole. Angles are computed for latitude 33.9 S. OURS: lens 0.5 m below the roof, pier and room height.
At 0.5 m: slit must be 0.5*(tan 56.1 + tan 10.5) = 0.84 m long; the 3-deg view is 1.35 + 2*50*tan(1.5) = 4.0 cm wide
overhead and 6.0 cm at the pole's slant, so it clears 10 cm.
Run from the figure folder: python3 figure-src/fig-lacaille-slit.py   (NBAS_THEME=print for the light version)
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mp
from nbas_style import use, save

c = use()
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 4.3), gridspec_kw=dict(width_ratios=[1.75, 1]))
fig.subplots_adjust(left=0.01, right=0.99, top=0.91, bottom=0.02, wspace=0.03)
for ax in (a, b):
    ax.axis("off"); ax.set_aspect("equal")
LAT, H, LEN = 33.93, 0.5, 0.757
u = lambda z: np.array([np.sin(np.radians(z)), np.cos(np.radians(z))])   # z = degrees from overhead, + = north

# --- left: side view along the north-south line. Lens at (0,0), roof at y = H.
lo, hi = -56.07, 10.49                         # south pole, Tropic of Capricorn
x0, x1 = H * np.tan(np.radians(lo)) - .03, H * np.tan(np.radians(hi)) + .03
a.plot([-1.65, x0], [H, H], color=c["ink"], lw=6, solid_capstyle="butt")
a.plot([x1, 1.15], [H, H], color=c["ink"], lw=6, solid_capstyle="butt")
def beam(ax, z, r, col, al): ax.add_patch(mp.Polygon([(0, 0), r * u(z - 1.5), r * u(z + 1.5)], facecolor=col, alpha=al, lw=0))
def tube(z, **k): p = -LEN * u(z); a.plot([0, p[0]], [0, p[1]], solid_capstyle="butt", **k)
for z in (lo, hi):
    tip = 1.42 * u(z); a.plot([0, tip[0]], [0, tip[1]], color=c["b"], lw=1.3, ls="--")
    tube(z, color=c["muted"], lw=4, alpha=.45)
Z = -26
beam(a, Z, 1.5, c["a"], .55); tube(Z, color=c["a"], lw=7)
th = np.radians(np.linspace(90 - lo, 90 - hi, 60)); a.plot(1.2 * np.cos(th), 1.2 * np.sin(th), color=c["b"], lw=1.3)
a.plot(0, 0, "o", ms=5, color=c["strong"], zorder=5)
t = lambda ax, x, y, s, **k: ax.text(x, y, s, fontsize=k.pop("fontsize", 9.5), va=k.pop("va", "center"), **k)
t(a, *(1.47 * u(lo) + [0, .09]), "South pole\nof the sky", ha="center", color=c["b"], va="bottom")
t(a, *(1.47 * u(hi) + [.0, .03]), "Tropic of\nCapricorn", ha="left", color=c["b"])
t(a, *(1.56 * u(Z)), "Tonight\u2019s strip: 3\u00b0", ha="center", va="bottom", color=c["a"], weight="bold", fontsize=10.5)
a.annotate("slit in the roof", (.1, H), (.42, .2), fontsize=9.5, color=c["ink"], ha="left", va="center", arrowprops=dict(arrowstyle="->", color=c["ink"], lw=1))
t(a, .48, -.55, "Locked at one\nheight all night", ha="left", color=c["a"])
t(a, -1.62, H - .1, "SOUTH", ha="left", color=c["strong"], weight="bold"); t(a, 1.13, H - .1, "NORTH", ha="right", color=c["strong"], weight="bold")
e = -LEN * u(Z); a.annotate("eye here", e, (e[0] - .35, e[1] - .17), fontsize=9.5, color=c["ink"], ha="right", va="center", arrowprops=dict(arrowstyle="->", color=c["ink"], lw=1))
a.set_xlim(-1.7, 1.2); a.set_ylim(-1.0, 1.72)
a.set_title("From the side: one strip at a time", fontsize=10.5, color=c["a"], weight="bold")

# --- right: looking south along the slit, same lens height, scale about 3x the left panel. Units: cm.
s, w = 50, 5.0
b.plot([-17, -w], [s, s], color=c["ink"], lw=10, solid_capstyle="butt"); b.plot([w, 17], [s, s], color=c["ink"], lw=10, solid_capstyle="butt")
half = lambda y: .675 + y * np.tan(np.radians(1.5))
b.add_patch(mp.Polygon([(-half(0), 0), (-half(68), 68), (half(68), 68), (half(0), 0)], facecolor=c["a"], alpha=.55, lw=0))
b.add_patch(mp.Rectangle((-1.4, -14), 2.8, 14, facecolor=c["a"], lw=0))
b.annotate("", (12, 64), (-12, 64), arrowprops=dict(arrowstyle="->", color=c["strong"], lw=1.4)); b.plot(-12, 64, "*", ms=11, color=c["strong"])
t(b, 0, 72, "the star drifts past", ha="center", color=c["strong"])
t(b, -16.5, 58, "EAST", ha="left", color=c["strong"], weight="bold"); t(b, 16.5, 58, "WEST", ha="right", color=c["strong"], weight="bold")
b.annotate("", (w, 44), (-w, 44), arrowprops=dict(arrowstyle="<->", color=c["ink"], lw=1.2, shrinkA=0, shrinkB=0))
t(b, 6, 42, "slit: 10 cm\n(4 inches)", ha="left", color=c["ink"])
t(b, 3.2, 20, "3\u00b0 view:\n4 cm wide\nat the roof", ha="left", color=c["a"])
t(b, 3.2, -6, "telescope", ha="left", color=c["a"])
b.set_xlim(-17, 17); b.set_ylim(-16, 78)
b.set_title("Looking south", fontsize=10.5, color=c["a"], weight="bold")
b.set_aspect("auto")
save(fig, "fig-lacaille-slit")
