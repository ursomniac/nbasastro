from wheelhouse import *
c = use()
s = SkyMap(c, (171.0, 54.9), width_deg=13, size=(7.2, 4.6))
M, P = (165.460, 56.3824), (178.4577, 53.6948)           # Merak, Phecda (J2000)
(x1, y1), (x2, y2) = s.P(*M), s.P(*P); d = np.array([x2-x1, y2-y1]); L = np.hypot(*d); u = d/L
s.ax.annotate('', xy=(x1+u[0]*(L-.3), y1+u[1]*(L-.3)), xytext=(x1+u[0]*.3, y1+u[1]*.3), arrowprops=dict(arrowstyle='->', color=c['b'], lw=1.4, ls=(0, (5, 3)), shrinkA=0, shrinkB=0), zorder=2)
for a, b in ((M, (165.932, 61.7510)), (P, (183.8565, 57.0326)), ((165.932, 61.7510), (183.8565, 57.0326)), (P, M)):
    if (a, b) != (P, M):
        p, q = s.P(*a), s.P(*b); s.ax.plot([p[0], q[0]], [p[1], q[1]], color=c['rule'], lw=1.1, zorder=1)
s.label(M, 'Merak', dx=.15, dy=.12, bold=True); s.label(P, 'Phecda', dx=-.15, dy=-.14, ha='right', bold=True)
s.obj('M 97', 'M 97, the Owl', dx=-.1, dy=-.3, ha='center'); s.obj('M 108', dx=.18, dy=.08)
mid = ((168.6988+167.8790)/2, (55.019+55.674)/2)
s.frame('S50', at=mid, angle=0, text=None); s.moon()
x, y = s.P(*mid); s.ax.text(x+.45, y-.5, 'Seestar S50', color=c['b'], ha='left', va='center', fontsize=9.5, bbox=s._bg(), zorder=9)
s.save('fig-owl-finder') if hasattr(s, 'save') else save(s.fig, 'fig-owl-finder')
