"""W UMa: a computed model of two touching stars and the light they send us over one orbit.
Roche surface for mass ratio 0.551/1.139 = 0.484, inclination 88.4 deg, period 0.3336 d (values: Wikipedia, W Ursae Majoris).
ASSUMED: contact fill-out 0.10, linear limb darkening 0.6, gravity darkening exponent 0.32 (flux ~ g^0.32). The small star's surface
is set 25% brighter so that the dip when it is hidden comes out 0.05 mag deeper than the other, as observed (0.73 and 0.68; Villanova 1997 has
a 0.03 difference). Real spots and the unequal maxima (0.02 mag) are left out. Hour 0 is the deeper dip: small star behind."""
from nbas_style import use, save
import numpy as np, matplotlib.pyplot as plt
from scipy.optimize import brentq
c = use()
q, inc, P, FILL = 0.551 / 1.139, np.radians(88.4), 24 * 0.3336352, 0.10
SMALL = 1.25
from scipy.ndimage import gaussian_filter
def pot(x, y, z):
    return 1/np.sqrt(x*x+y*y+z*z) + q/np.sqrt((x-1)**2+y*y+z*z) + (1+q)/2*((x-q/(1+q))**2+y*y)
def dpx(x, h=1e-6): return (pot(x+h, 0, 0) - pot(x-h, 0, 0)) / (2*h)
L1 = brentq(dpx, .1, .9); L2 = brentq(dpx, 1.05, 2.5)
O = pot(L1, 0, 0) + FILL * (pot(L2, 0, 0) - pot(L1, 0, 0))
RMAX = L2 - q/(1+q)            # stay inside L2: farther out the rotation term rises again
com = np.array([q/(1+q), 0, 0])
def view(phase):               # unit vector to the observer; at phase 0 the small star is behind
    a = 2*np.pi*(phase + .5)
    return np.array([np.sin(inc)*np.cos(a), -np.sin(inc)*np.sin(a), np.cos(inc)])
def image(phase, px=.02, step=.02):
    """March along each line of sight to the surface -> (picture of the disk, total light)"""
    o = view(phase); e = np.cross([0, 0, 1], o); e /= np.linalg.norm(e); n = np.cross(o, e)
    U, V = np.meshgrid(np.arange(-1.3, 1.3+px/2, px), np.arange(-.66, .66+px/2, px))
    base = com + U.ravel()[:, None]*e + V.ravel()[:, None]*n
    hit = np.full(len(base), np.nan)
    def inside(p):
        r2 = (p[:, 0]-com[0])**2 + p[:, 1]**2
        return (pot(*p.T) > O) & (r2 < RMAX**2)
    for w in np.arange(1.3, -1.3, -step):
        todo = np.flatnonzero(np.isnan(hit)); hit[todo[inside(base[todo] + w*o)]] = w
    ok = np.flatnonzero(~np.isnan(hit)); lo, hi = hit[ok], hit[ok] + step
    for _ in range(14):
        mid = (lo+hi)/2; i = inside(base[ok] + mid[:, None]*o); lo = np.where(i, mid, lo); hi = np.where(i, hi, mid)
    p = base[ok] + lo[:, None]*o; h = np.eye(3)*1e-5
    g = np.stack([(pot(*(p+k).T) - pot(*(p-k).T))/2e-5 for k in h], -1); G = np.linalg.norm(g, axis=1)
    mu = np.clip(-(g @ o)/G, 0, 1)
    img = np.full(U.size, np.nan); img[ok] = (G/G0)**.32 * np.where(p[:, 0] > L1, SMALL, 1) * (1-.6*(1-mu))
    return img.reshape(U.shape), np.nansum(img)*px**2
G0 = abs((pot(0, 0, .44+1e-5) - pot(0, 0, .44-1e-5))/2e-5)     # gravity near the big star's pole, for scale
phs = np.linspace(-.1, 1.1, 121); L = np.array([image(x % 1)[1] for x in phs]); m = gaussian_filter(-2.5*np.log10(L/L.max()), 1.0, mode='nearest'); m -= m.min()
i0, i5 = np.argmin(abs(phs)), np.argmin(abs(phs-.5))
if __name__ == "__main__":
    print("L1 %.3f; model eclipse depths %.2f and %.2f mag (observed 0.73 and 0.68)" % (L1, m[i0], m[i5]))
    fig = plt.figure(figsize=(7.2, 4.4))
    ax = fig.add_axes([.1, .13, .87, .5])
    ax.plot(phs*P, m, color=c["a"]); ax.set_ylim(.88, -.08); ax.set_xlim(-.1*P, 1.1*P)
    ax.set_xticks(range(0, 9, 2)); ax.set_xlabel("Hours"); ax.set_yticks([0, .7]); ax.set_yticklabels(["brightest", "half as\nbright"])
    ax.grid(axis="y")
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list("w", [c["muted"], c["strong"]]) if c["name"] == "web" else LinearSegmentedColormap.from_list("w", ["#333333", "#bbbbbb"])
    for x in (0, .25, .5, .75, 1):
        xx = .1 + .87*((x+.1)/1.2)
        a2 = fig.add_axes([xx-.105, .69, .21, .25]); a2.axis("off")
        img = image(x % 1, px=.005, step=.01)[0]; a2.imshow(img, origin="lower", cmap=cm, vmin=.4, vmax=1.2, extent=[-1.3, 1.3, -.66, .66], interpolation="antialiased")
        a2.set_xlim(-1.15, 1.15); a2.set_ylim(-.6, .6)
        k = np.argmin(abs(phs-x)); ax.plot([x*P], [m[k]], "o", ms=6, color=c["strong"], zorder=4)
    for x, s in ((0, "deeper"), (.5, "shallower"), (1, "deeper")):
        ax.text(x*P, .80, s, ha="center", va="center", color=c["ink"])
    save(fig, "fig-w-uma")
