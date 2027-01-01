"""FOV 5 -- banner (1200x630) and thumbnail (600x600): the Moon sliding out of the view.
8-inch Dob, 25 mm eyepiece (48x, 50-deg view = 1.04 deg of sky), no tracking, one view per minute.
Moon 0.52 deg wide, moving 0.2415 deg per minute against a still telescope (sidereal rate minus the Moon's own motion).
The Moon is turned 180 degrees as in the other FOV banners (reflector view), so west, and the drift, is to the LEFT.
Moon: NASA SVS 60001. Run from the article's figure folder: python3 figure-src/banner.py
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mp
from PIL import Image
from nbas_style import use

c = use()
HERE = os.path.dirname(os.path.abspath(__file__))
MOON = np.asarray(Image.open(os.path.join(HERE, "assets", "moon-nasa-svs60001.webp")).convert("RGB"))[::-1, ::-1]
FIELD, MOON_D, RATE = 50 / 48, 0.52, 0.2415


def new_fig(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set_aspect("equal")
    return fig, ax


def view(ax, cx, cy, r, minutes):
    k = r / (FIELD / 2)
    ax.add_patch(mp.Circle((cx, cy), r + 4, facecolor="black", edgecolor=c["ink"], lw=2, zorder=5))
    x, rm = cx - RATE * minutes * k, MOON_D / 2 * k / 0.83          # the Moon fills ~83% of the SVS frame
    im = ax.imshow(MOON[::-1], extent=(x - rm, x + rm, cy - rm, cy + rm), origin="lower", zorder=6, interpolation="lanczos")
    im.set_clip_path(mp.Circle((cx, cy), r, transform=ax.transData))


def finish(fig, ax, w, h, name):
    ax.set_xlim(0, w); ax.set_ylim(0, h)
    fig.savefig(f"{name}.png", dpi=100, facecolor=c["bg"]); fig.savefig(f"{name}.svg", facecolor=c["bg"]); plt.close(fig)


fig, ax = new_fig(1200, 630)
for i, lab in enumerate(("centered", "1 minute", "2 minutes", "3 minutes")):
    cx = 165 + 290 * i
    view(ax, cx, 235, 130, i)
    ax.text(cx, 62, lab, ha="center", va="center", fontsize=15, weight="bold", color=c["a"])
ax.text(40, 572, "FIELDS OF VIEW  \u00b7  PART 5", va="center", fontsize=15, weight="bold", color=c["a"])
ax.text(40, 512, "Why Things Drift Out of View", va="center", fontsize=36, weight="bold", color=c["strong"])
ax.text(40, 455, "Nobody touched the telescope", va="center", fontsize=15, color=c["muted"])
ax.text(1180, 20, "8-inch Dobsonian, 25 mm eyepiece", ha="right", va="center", fontsize=12, color=c["muted"])
finish(fig, ax, 1200, 630, "banner")

fig, ax = new_fig(600, 600)
view(ax, 300, 300, 275, 1.9)
finish(fig, ax, 600, 600, "thumbnail")
