"""FOV 5 -- fig-lacaille-sky: the part of the sky Lacaille surveyed, and how much of it North Adams can see.
View from inside the sky, centered on the south pole; RA runs counterclockwise. Distance from center = distance from the pole.
Stars: HYG v9 (J2000, mag <= 4.5), assets/stars-south.csv. Lines: d3-celestial, assets/constellations.lines.json.
Everything is precessed to 2027.3 (IAU 1976). Tropic = 23.44 S. North Adams horizon: 42.70 - 90 = 47.3 S, no refraction or hills.
Run from the figure folder: python3 figure-src/fig-lacaille-sky.py   (NBAS_THEME=print for the light version)
"""
import csv, json, os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mp
import matplotlib.patheffects as pe
from nbas_style import use, save

c = use(); A = os.path.join(os.path.dirname(__file__), "assets")
T = .273; asec = lambda *k: np.radians((k[0] * T + k[1] * T**2 + k[2] * T**3) / 3600)
z0, z, th = asec(2306.2181, .30188, .017998), asec(2306.2181, 1.09468, .018203), asec(2004.3109, -.42665, -.041833)
R3 = lambda t: np.array([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0], [0, 0, 1]])
R2 = lambda t: np.array([[np.cos(t), 0, -np.sin(t)], [0, 1, 0], [np.sin(t), 0, np.cos(t)]])
P = R3(-z) @ R2(th) @ R3(-z0)
def xy(ra, de):
    r, d = np.radians(np.asarray(ra, float)), np.radians(np.asarray(de, float))
    v = P @ np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])
    rho = 90 + np.degrees(np.arcsin(v[2])); a = np.arctan2(v[1], v[0]) + np.radians(90 - 17.6 * 15)
    return rho * np.cos(a), rho * np.sin(a)

fig, ax = plt.subplots(figsize=(7.2, 7.2)); fig.subplots_adjust(left=.005, right=.995, top=.995, bottom=.005)
ax.axis("off"); ax.set_aspect("equal"); LIM = 80
clip = mp.Circle((0, 0), LIM, transform=ax.transData, facecolor="none", lw=0); ax.add_patch(clip)
TR, HZ = 90 - 23.44, 90 - 47.3
ax.add_patch(mp.Circle((0, 0), TR, facecolor=c["a"], alpha=.16, lw=0))
ax.add_patch(mp.Circle((0, 0), HZ, facecolor=c["bg"], alpha=.75, lw=0)); ax.add_patch(mp.Circle((0, 0), HZ, facecolor=c["b"], alpha=.22, lw=0))
ax.add_patch(mp.Circle((0, 0), TR, fill=False, edgecolor=c["a"], lw=2)); ax.add_patch(mp.Circle((0, 0), HZ, fill=False, edgecolor=c["b"], lw=2, ls="--"))
for f in json.load(open(os.path.join(A, "constellations.lines.json")))["features"]:
    for seg in f["geometry"]["coordinates"]:
        p = np.array(seg)
        if p[:, 1].min() > -8: continue
        x, y = xy(p[:, 0], p[:, 1]); l, = ax.plot(x, y, color=c["muted"], lw=.8, alpha=.75); l.set_clip_path(clip)
S = np.array([[float(r[k]) for k in ("ra_deg", "dec_deg", "mag")] for r in csv.DictReader(open(os.path.join(A, "stars-south.csv"))) if float(r["mag"]) <= 4.5])
x, y = xy(S[:, 0], S[:, 1]); s = ax.scatter(x, y, s=1.5 + 3.2 * (4.9 - S[:, 2])**1.55, color=c["strong"], lw=0, zorder=3); s.set_clip_path(clip)
halo = [pe.withStroke(linewidth=3, foreground=c["bg"])]
def txt(x, y, s, **k):
    k = {"ha": "center", "fontsize": 10, "color": c["strong"], **k}; ax.text(x, y, s, va="center", zorder=5, path_effects=halo, **k)
def lab(s, ra, de, dx, dy, **k): px, py = xy(ra, de); txt(px + dx, py + dy, s, **k)
lab("Antares", 247.35, -26.43, -2.2, 1.4, ha="right"); lab("The Teapot", 280, -29, -8, 11)
lab("Fomalhaut", 344.4, -29.6, -6, 5); lab("Sirius", 101.3, -16.7, 0, -4); lab("Corvus", 186, -20, 2.5, 7)
lab("Canopus", 96, -52.7, -3, .8, ha="right"); lab("Achernar", 24.4, -57.2, -2.5, 0, ha="right"); lab("Southern\nCross", 187.5, -60, -10.5, 1)
lab("Alpha\nCentauri", 219.9, -60.8, 1, 7)
for n, ra, de, w, dy in (("Large Magellanic\nCloud", 80.9, -69.76, 7, -8), ("Small Magellanic\nCloud", 13.2, -72.8, 4, -6)):
    px, py = xy(ra, de); ax.add_patch(mp.Circle((px, py), w / 2, facecolor=c["muted"], alpha=.6, lw=0, zorder=2)); txt(px, py + dy, n, color=c["ink"], fontsize=9.5)
ax.plot(0, 0, "+", ms=9, color=c["b"], mew=1.5); txt(0, 6.5, "South pole\nof the sky", color=c["b"], fontsize=9.5)
ax.plot([-80, -72], [-71, -71], color=c["a"], lw=2); txt(-70, -73.5, "Tropic of Capricorn:\nLacaille mapped\neverything inside", ha="left", color=c["a"])
ax.plot([32, 40], [-71, -71], color=c["b"], lw=2, ls="--"); txt(42, -73.5, "Our horizon: nothing\ninside ever rises in\nNorth Adams", ha="left", color=c["b"])
ax.set_xlim(-82, 82); ax.set_ylim(-82, 82)
save(fig, "fig-lacaille-sky")
