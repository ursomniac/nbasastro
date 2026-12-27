"""The same stars as two bears: the traditional figure, and H. A. Rey's (1952), which faces the other way.
Stars: HYG v4.1. Traditional lines follow the IAU/Sky & Telescope chart in the article. Rey's lines follow the
Stellarium "western_rey" sky culture (raw.githubusercontent.com/Stellarium/stellarium-skycultures)."""
import csv, math, os, sys
from nbas_style import use, save
import matplotlib.pyplot as plt
c = use()
HYG = os.environ.get("HYG", "../../big-dipper-swag/source/data/hyg-v9.csv")
RA0, DE0 = math.radians(11.0 * 15), math.radians(48)
def proj(ra, de):                      # stereographic, north up, east left
    k = 2 / (1 + math.sin(DE0) * math.sin(de) + math.cos(DE0) * math.cos(de) * math.cos(ra - RA0))
    return (-math.degrees(k * math.cos(de) * math.sin(ra - RA0)),
            math.degrees(k * (math.cos(DE0) * math.sin(de) - math.sin(DE0) * math.cos(de) * math.cos(ra - RA0))))
# short name -> Bayer letter in HYG ("" = 23 UMa, found by position)
A = dict(alkaid="Eta", mizar="Zet", alioth="Eps", megrez="Del", dubhe="Alp", merak="Bet", phecda="Gam",
         muscida="Omi", ups="Ups", theta="The", iota="Iot", kappa="Kap", chi="Chi", psi="Psi",
         mu="Mu", lam="Lam", nu="Nu", xi="Xi")
P = {}
for r in csv.DictReader(open(HYG)):
    if r["con"] != "UMa": continue
    m, ra, de = float(r["mag"]), float(r["ra_deg"]), float(r["dec_deg"])
    pt = (*proj(math.radians(ra), math.radians(de)), m)
    for n, b in A.items():
        if r["bayer"].split("-")[0].strip() == b and (n not in P or m < P[n][2]): P[n] = pt
    if m < 4 and abs(ra - 142.88) < .1 and abs(de - 63.06) < .1: P["h"] = pt
assert len(P) == len(A) + 1, set(A) - set(P)
DIP = ["alkaid mizar alioth megrez dubhe merak phecda megrez"]
TRAD = ["dubhe h muscida ups merak", "h ups theta kappa iota", "phecda chi psi mu lam", "chi nu xi"]
REY = ["dubhe h muscida iota kappa", "h ups theta lam mu", "alkaid chi psi nu xi"]
fig, axs = plt.subplots(2, 1, figsize=(7.2, 8.6))
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99, hspace=0.02)
def draw(ax, lines, title, labels):
    ax.set_xlim(-27.5, 25); ax.set_ylim(-19.5, 20.5); ax.set_aspect("equal"); ax.axis("off")
    for grp, col, w in ((lines, c["b"], 1.8), (DIP, c["a"], 2.8)):
        for l in grp:
            q = [P[n] for n in l.split()]
            ax.plot([p[0] for p in q], [p[1] for p in q], color=col, lw=w, zorder=2)
    for h, (x, y, m) in P.items():
        ax.scatter(x, y, s=max(8, 62 - 13 * (m - 1.7) * 1.2), color=c["strong"], edgecolor=c["bg"], linewidth=1, zorder=3)
    ax.text(-26.5, 19.2, title, fontsize=13, weight="bold", color=c["a"], va="top")
    for n, dx, dy, ha, t in labels:
        x, y, _ = P[n]
        ax.text(x + dx, y + dy, t, ha=ha, va="center", fontsize=10.5, color=c["ink"], linespacing=1.15)
draw(axs[0], TRAD, "The traditional bear", [
    ("alkaid", 0, -1.8, "center", "tail"), ("muscida", 1, 0, "left", "nose"),
    ("kappa", 0.3, -1.7, "center", "front paw"), ("mu", 0.9, -1.2, "left", "hind paw"), ("xi", 1.1, 0.6, "left", "hind paw")])
draw(axs[1], REY, "H. A. Rey's bear", [
    ("alkaid", 0, -1.8, "center", "nose"), ("alioth", 0.6, 2.1, "center", "head and neck"), ("muscida", 1, 0, "left", "rump"),
    ("kappa", 0.3, -1.7, "center", "hind paw"), ("mu", 0.9, -1.2, "left", "hind paw"), ("xi", 1.1, 0.6, "left", "front paw")])
fig.add_artist(plt.Line2D([0.02, 0.98], [0.5, 0.5], color=c["rule"], lw=1))
save(fig, "fig-two-bears")
