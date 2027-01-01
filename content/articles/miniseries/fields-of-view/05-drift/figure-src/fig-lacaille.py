"""FOV 5 -- fig-lacaille: how Lacaille covered the southern sky without gaps, and got a star's height from a clock.
Left: 3-deg fields on strips 2.7 deg apart (Cozens pp. 19-20; DSB). To scale with each other; overlap 0.3 deg is ours (3 - 2.7).
Right: the diamond-shaped opening. Two stars at different heights; the lower crossing is shorter. Proportions of the diamond are simplified.
Run from the figure folder: python3 figure-src/fig-lacaille.py   (NBAS_THEME=print for the light version)
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mp
from nbas_style import use, save

c = use()
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw=dict(width_ratios=[1.12, 1]))
fig.subplots_adjust(left=0.01, right=0.99, top=0.89, bottom=0.03, wspace=0.04)
for ax in (a, b):
    ax.axis("off"); ax.set_aspect("equal")

# --- left: three neighboring strips, each the full 3-deg height of the field
for i, col in enumerate((c["b"], c["a"], c["b"])):
    y = (1 - i) * 2.7
    a.add_patch(mp.Rectangle((0, y - 1.5), 8.6, 3, facecolor=col, alpha=0.20, lw=0))
    a.add_patch(mp.Circle((1.75, y), 1.5, fill=False, edgecolor=col, lw=1.8, ls="-" if i != 1 else "--"))
    a.text(3.65, y, f"Session {i + 1}", va="center", fontsize=10.5, color=c["strong"], weight="bold")
a.annotate("", (8.25, 1.5), (8.25, -1.5), arrowprops=dict(arrowstyle="<->", color=c["ink"], lw=1.2))
a.text(8.05, 0, "view: 3\u00b0", ha="right", va="center", fontsize=9.5, color=c["ink"])
a.annotate("seen twice", (7.5, 1.35), (7.5, 2.55), ha="center", va="center", fontsize=9.5, color=c["ink"],
           arrowprops=dict(arrowstyle="->", color=c["ink"], lw=1))
a.annotate("next strip:\n2.7\u00b0 lower", (9.0, -2.7), (9.0, 0.35), ha="left", va="center", fontsize=9.5, color=c["ink"])
a.annotate("", (8.85, -2.7), (8.85, 0), arrowprops=dict(arrowstyle="->", color=c["ink"], lw=1.2))
a.set_xlim(-0.1, 11.6); a.set_ylim(-4.5, 4.5)
a.set_title("No gaps: strips that overlap", fontsize=10.5, color=c["a"], weight="bold")

# --- right: the diamond
b.add_patch(mp.Circle((0, 0), 1.0, facecolor=c["rule"], edgecolor=c["ink"], lw=1.5))
b.add_patch(mp.Polygon([(0, 1), (1, 0), (0, -1), (-1, 0)], facecolor="#03060d" if c["name"] == "web" else "white", edgecolor=c["ink"], lw=1))
for y, lab, ls in ((0.12, "near the middle:\nlong crossing", "-"), (-0.62, "near the bottom:\nshort crossing", "-")):
    w = 1 - abs(y)
    b.annotate("", (w, y), (-w, y), arrowprops=dict(arrowstyle="->", color=c["a"], lw=1.8, shrinkA=0, shrinkB=0))
    for s in (-w, w):
        b.plot(s, y, "o", ms=5, color=c["a"], zorder=5)
    b.text(1.12, y, lab, va="center", fontsize=9.5, color=c["ink"])
b.set_xlim(-1.1, 2.15); b.set_ylim(-1.15, 1.15)
b.set_title("A star\u2019s height, from a clock", fontsize=10.5, color=c["a"], weight="bold")
save(fig, "fig-lacaille")
