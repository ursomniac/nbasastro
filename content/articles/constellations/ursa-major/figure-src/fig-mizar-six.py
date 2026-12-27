"""Mizar and Alcor: two stars by eye, three in a telescope, six in all. Schematic, not to scale.
Numbers: 11.8' Mizar-Alcor (computed, astropy); 14.4" Mizar A-B, 20.54 d, 175 d (Wikipedia, Mizar);
Alcor A-B 28 AU projected (Mamajek et al. 2010, arXiv 0911.5028)."""
from nbas_style import use, save
import matplotlib.pyplot as plt
c = use()
fig, ax = plt.subplots(figsize=(7.2, 4.3))
fig.subplots_adjust(0, 0, 1, 1)
ax.set_xlim(0, 7.2); ax.set_ylim(0, 4.3); ax.axis("off")

Y = [3.55, 2.2, 0.8]
rows = [("With your eyes", "2 stars"), ("In a small telescope", "3 stars"), ("Too close to split\nin a small telescope", "6 stars")]
for y, (how, n) in zip(Y, rows):
    ax.text(0.2, y + 0.1, n, fontsize=14, weight="bold", color=c["a"], va="bottom")
    ax.text(0.2, y + 0.03, how, fontsize=10.5, color=c["ink"], va="top", linespacing=1.25)
for y in (2.93, 1.57):
    ax.plot([0.2, 7.0], [y, y], color=c["rule"], lw=1)

def link(x0, y0, x1, y1):
    ax.plot([x0, x1], [y0, y1], color=c["muted"], lw=1.3, zorder=1)
def star(x, y, s, col):
    ax.scatter([x], [y], s=s, color=col, zorder=3, edgecolor=c["bg"], linewidth=2.5)
def gap(x0, x1, y, t):
    ax.annotate("", (x1, y), (x0, y), arrowprops=dict(arrowstyle="<->", color=c["b"], lw=1.2, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + 0.06, t, ha="center", va="bottom", fontsize=9.5, color=c["ink"])

W = c["strong"]
M, A, B, AL = 3.8, 3.05, 4.55, 6.2
link(M, Y[0], A, Y[1]); link(M, Y[0], B, Y[1]); link(AL, Y[0], AL, Y[1])
for x, d in ((A, .3), (B, .3), (AL, .3)):
    link(x, Y[1], x - d, Y[2]); link(x, Y[1], x + d, Y[2])
star(M, Y[0], 330, W); star(AL, Y[0], 150, W)
star(A, Y[1], 270, W); star(B, Y[1], 170, W); star(AL, Y[1], 150, W)
star(A - .3, Y[2], 190, W); star(A + .3, Y[2], 190, W)
star(B - .3, Y[2], 150, W); star(B + .3, Y[2], 60, W)
star(AL - .3, Y[2], 150, W); star(AL + .3, Y[2], 60, W)

ax.text(M, Y[0] + .24, "Mizar", ha="center", weight="bold", color=W)
ax.text(AL, Y[0] + .24, "Alcor", ha="center", weight="bold", color=W)
gap(M + .3, AL - .25, Y[0], "12′ apart")
gap(A + .25, B - .22, Y[1], "14″ apart")
for x, t in ((A, "orbit in\n20½ days"), (B, "orbit in about\n6 months"), (AL, "a small red\ncompanion")):
    ax.text(x, Y[2] - .22, t, ha="center", va="top", fontsize=9.5, linespacing=1.2)
save(fig, "fig-mizar-six")
