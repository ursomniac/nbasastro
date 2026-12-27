"""Where the Hubble Deep Field is: a finder map of the Big Dipper.
Stars: HYG v4.1, to magnitude 6.0. Field position: 12h36m49.4s, +62d12'58" (J2000). North up, east left, stereographic."""
import csv, math, os
from nbas_style import use, save
import matplotlib.pyplot as plt
c = use()
HYG = os.environ.get("HYG", "../../big-dipper-swag/source/data/hyg-v9.csv")
RA0, DE0 = math.radians(12.45 * 15), math.radians(56.5)
def proj(ra, de):
    ra, de = math.radians(ra), math.radians(de)
    k = 2 / (1 + math.sin(DE0)*math.sin(de) + math.cos(DE0)*math.cos(de)*math.cos(ra-RA0))
    return (-math.degrees(k*math.cos(de)*math.sin(ra-RA0)),
            math.degrees(k*(math.cos(DE0)*math.sin(de) - math.sin(DE0)*math.cos(de)*math.cos(ra-RA0))))
HDF = proj(15*(12 + 36/60 + 49.4/3600), 62 + 12/60 + 58/3600)
names = dict(Eta="Alkaid", Zet="Mizar", Eps="Alioth", Del="Megrez", Alp="Dubhe", Bet="Merak", Gam="Phecda")
P = {}
fig = plt.figure(figsize=(7.2, 4.1)); ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(-15.6, 15.6); ax.set_ylim(-8.1, 9.667); ax.set_aspect("equal"); ax.axis("off")
for r in csv.DictReader(open(HYG)):
    m, ra, de = float(r["mag"]), float(r["ra_deg"]), float(r["dec_deg"])
    if m > 6 or de < 40: continue
    x, y = proj(ra, de); b = r["bayer"].split("-")[0].strip()
    if abs(x) > 17 or abs(y) > 12: continue
    ax.scatter(x, y, s=max(2, 3 + 8*(6-m)**1.35), color=c["strong"], edgecolor=c["bg"], linewidth=.8, zorder=3)
    if r["con"] == "UMa" and b in names and m < 3.5 and (b not in P or m < P[b][2]): P[b] = (x, y, m)
assert len(P) == 7, P
q = [P[k] for k in "Eta Zet Eps Del Alp Bet Gam Del".split()]
ax.plot([p[0] for p in q], [p[1] for p in q], color=c["b"], lw=1.6, zorder=2)
for k, (dx, dy, ha) in dict(Eta=(0, -1.0, "center"), Zet=(1.0, -1.1, "center"), Eps=(0, -1.1, "center"), Del=(-.35, -1.35, "center"),
                            Alp=(.7, .5, "left"), Bet=(.8, 0, "left"), Gam=(0, -1.1, "center")).items():
    ax.text(P[k][0]+dx, P[k][1]+dy, names[k], ha=ha, va="center", color=c["ink"])
ax.plot([P["Del"][0], HDF[0]], [P["Del"][1], HDF[1]], color=c["a"], lw=1.2, ls=(0, (4, 4)), zorder=1)
mx, my = (P["Del"][0]+HDF[0])/2, (P["Del"][1]+HDF[1])/2
ax.text(mx+.45, my+.1, "6°", color=c["a"], ha="left", va="center")
ax.plot(*HDF, "x", ms=13, mew=3, color=c["a"], zorder=5)
ax.text(HDF[0], HDF[1]+1.2, "Hubble Deep Field", color=c["a"], weight="bold", fontsize=12, ha="center", va="center")
print("HDF", HDF, "Megrez", P["Del"])
save(fig, "fig-hdf-map")
