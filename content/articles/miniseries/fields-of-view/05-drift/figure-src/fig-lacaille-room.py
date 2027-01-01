"""FOV 5 -- fig-lacaille-room: floor plan of Lacaille's 1751 observatory in Cape Town, seen from above, north up.
Source: Cozens thesis, ch. 2 (after Evans 1992, p. 112): 4.1 m square, corners to N/E/S/W; quadrant on the northern
pedestal, sector western, sextant eastern; bed, table, chairs in the southern part; door near the S corner on the
western side; window in the SE wall. Redrawn from that DESCRIPTION, not traced from the published plan.
Clock, and placement of stands and furniture, follow the modern reconstruction on slide 6 of J. Lequeux's 2013 talk:
https://html5.ens-lyon.fr/Acces/Astronomie/20131019/abbelacailledecouvreurducielaustral_audio.html (read by eye)
Room size is to scale. Pedestal sizes, furniture shapes, and exact positions along the walls are OURS (schematic).
Run from the figure folder: python3 figure-src/fig-lacaille-room.py   (NBAS_THEME=print for the light version)
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mp
import matplotlib.transforms as mt
import numpy as np
from nbas_style import use, save

c = use()
fig, ax = plt.subplots(figsize=(7.2, 4.4))
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
ax.axis("off"); ax.set_aspect("equal")
h = 4.1 / np.sqrt(2)                       # center to corner, meters
N, E, S, W = map(np.array, ((0, h), (h, 0), (0, -h), (-h, 0)))
at = lambda p, q, t: p + (q - p) * t
ax.add_patch(mp.Polygon([N, E, S, W], facecolor=c["rule"], alpha=0.45, lw=0))

def wall(p, q, lw=5): ax.plot(*zip(p, q), color=c["ink"], lw=lw, solid_capstyle="projecting")
wall(W, N); wall(N, E)
wall(W, at(W, S, 0.66)); wall(at(W, S, 0.88), S)          # door gap, near the S corner
wall(E, at(E, S, 0.38)); wall(at(E, S, 0.62), S)          # window, SE wall
for d in (-0.045, 0.045):
    n = np.array([1, -1]) / np.sqrt(2) * d
    ax.plot(*zip(at(E, S, 0.38) + n, at(E, S, 0.62) + n), color=c["ink"], lw=1)

def box(x, y, w, hh, rot=45, **k):
    ax.add_patch(mp.Rectangle((x - w / 2, y - hh / 2), w, hh, transform=mt.Affine2D().rotate_deg_around(x, y, rot) + ax.transData, **k))
def call(txt, xy, at_, col=c["ink"], ha="left", w="normal"):
    ax.annotate(txt, xy, at_, ha=ha, va="center", fontsize=10, color=col, weight=w,
                arrowprops=dict(arrowstyle="-", color=col, lw=1, shrinkA=4, shrinkB=0))
box(0, 1.5, .62, .62, rot=0, facecolor=c["a"], edgecolor=c["strong"], lw=1.2)
box(-.8, .65, .62, .62, rot=0, facecolor=c["bg"], edgecolor=c["b"], lw=1.8)
box(.8, .65, .62, .62, rot=0, facecolor=c["bg"], edgecolor=c["b"], lw=1.8)
k = dict(facecolor="none", edgecolor=c["muted"], lw=1.3)
box(-1.62, -.55, .8, 1.75, rot=45, **k)            # bed, along the SW wall
box(.72, -1.35, .6, 1.1, rot=-45, **k)             # table, by the SE wall
box(.22, -.92, .3, .3, rot=45, **k)                # chair
box(.28, 2.2, .28, .28, facecolor="none", edgecolor=c["ink"], lw=1.3)     # clock
call("Quadrant, carrying the\n8\u00d7 telescope", (.33, 1.5), (2.05, 1.9), c["a"], w="bold")
call("Clock", (.45, 2.25), (1.2, 2.7))
call("Sextant", (1.13, .65), (3.1, .75), c["b"]); call("Sector", (-1.13, .65), (-3.1, .75), c["b"], "right")
call("Window", at(E, S, .5) + [.06, -.06], (2.5, -2.05))
call("Door", at(W, S, .77), (-1.75, -2.5), ha="right")
call("Bed", (-1.75, -.7), (-3.1, -1.25), ha="right")
call("Table\nand chair", (.85, -1.5), (1.5, -2.65))
off = np.array([-1, 1]) / np.sqrt(2) * .3                  # dimension along NW wall
ax.annotate("", N + off, W + off, arrowprops=dict(arrowstyle="<->", color=c["ink"], lw=1.1, shrinkA=0, shrinkB=0))
m = at(W, N, .5) + off * 1.9
ax.text(*m, "4.1 m (13\u00bd feet)", rotation=45, ha="center", va="center", fontsize=10, color=c["ink"])
ax.annotate("", (-4.3, 2.55), (-4.3, 1.6), arrowprops=dict(arrowstyle="->", color=c["strong"], lw=1.6))
ax.text(-4.3, 2.75, "N", ha="center", va="center", fontsize=11, color=c["strong"], weight="bold")
ax.set_xlim(-5.05, 5.05); ax.set_ylim(-3.1, 3.07)
save(fig, "fig-lacaille-room")
