"""Toy model, integrated along the line of sight: a filled, evenly glowing ball (radius 1) with two empty lobes on one axis.
Simplified from Guerrero et al. 2003 (cavity axis tilted 10-30 deg from our line of sight). Not a fit to data."""
from nbas_style import *; import numpy as np
from matplotlib.colors import LinearSegmentedColormap
c = use(); n = 260; g = np.linspace(-1.12, 1.12, n); X, Y, Z = np.meshgrid(g, g, g, indexing='xy')
ball = 1/(1+np.exp((np.sqrt(X**2+Y**2+Z**2)-.95)/.035))
def view(tilt, pa=20):
    t, p = np.radians(tilt), np.radians(pa); a = np.array([np.sin(t)*np.cos(p), np.sin(t)*np.sin(p), np.cos(t)])
    s = X*a[0]+Y*a[1]+Z*a[2]; r2 = X**2+Y**2+Z**2-s**2; hole = 0
    for o in (-.52, .52): hole = np.maximum(hole, 1/(1+np.exp((np.sqrt(((s-o)/.36)**2+r2/.27**2)-1)/.08)))
    return (ball*(1-hole)).sum(2)
V = [(30, 'The way we see it'), (90, 'From the side'), (0, 'Straight down the axis')]; I = [view(t) for t, _ in V]; m = max(i.max() for i in I)
for i in I: print('center/peak %.2f' % (i[n//2, n//2]/i.max()), 'min inside half radius/peak %.2f' % (i[n//4+20:3*n//4-20, n//4+20:3*n//4-20].min()/i.max()))
cm = LinearSegmentedColormap.from_list('o', ['#05080f', '#1d5a5a', '#7fe0d0'] if c['name'] == 'web' else ['#ffffff', '#8fc9c0', '#1d5a5a'])
fig = plt.figure(figsize=(7.2, 2.75))
for k, ((_, t), im) in enumerate(zip(V, I)):
    ax = fig.add_axes([.005+k*.3325, .02, .325, .325*7.2/2.75]); ax.imshow((im/m), cmap=cm, vmin=0, vmax=1, origin='lower', interpolation='bicubic'); ax.axis('off')
    fig.text(.1675+k*.3325, .935, t, ha='center', va='center', color=c['strong'], fontweight='bold')
save(fig, 'fig-owl-turned')
