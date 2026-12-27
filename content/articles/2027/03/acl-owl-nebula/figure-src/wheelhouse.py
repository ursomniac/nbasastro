"""NBAS wheelhouse: the figures we keep coming back to, ready to reuse.

    from wheelhouse import *
    c = use()

    same_ruler(c, 'fig-name', panels, bar_ly=500_000)       every object at ONE physical scale
    sky = SkyMap(c, 'NGC 869', width_deg=6)                 a star chart, north up, east left ...
    sky.frame('S50', angle=30)                              ... with a telescope's real field of view on it

Data (in data/): stars to V = 9 from HYG v4.1 (CC BY-SA 4.0); deep-sky positions and sizes from OpenNGC
(CC BY-SA 4.0); constellation lines from d3-celestial (BSD 3-Clause). Positions are J2000.
Map projection: azimuthal equidistant about the center. Credit the data sources in the caption.
"""
import csv, json, os, re
import numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle, Polygon
from nbas_style import use, save
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
LY_PER_PC = 3.26156

# Single-frame fields, degrees (long side, short side). See WHEELHOUSE.md for where each number comes from.
SCOPES = {'S50': (1.27, 0.71), 'S30': (2.13, 1.20), 'eQuinox 2': (47/60, 34/60)}

def _sexa(t, hours=False):
    s = -1 if t.startswith('-') else 1; a, b, c = [float(x) for x in t.lstrip('+-').split(':')]
    return s*(a+b/60+c/3600)*(15 if hours else 1)
_cat = {}
def lookup(name):
    """dict(ra, dec, major', minor', PA, type) from OpenNGC. Accepts 'M 13', 'NGC 869', 'IC 10'.
    minor is None if the catalog has none; major is None if there is no size at all."""
    if not _cat:
        for r in csv.DictReader(open(f'{D}/openngc.csv', encoding='utf-8'), delimiter=';'):
            if not r['RA'] or r['Type'] in ('Dup', 'NonEx'): continue
            f = lambda k: float(r[k]) if r[k] else None
            e = dict(ra=_sexa(r['RA'], True), dec=_sexa(r['Dec']), major=f('MajAx'), minor=f('MinAx'), pa=f('PosAng') or 0, type=r['Type'])
            _cat[r['Name']] = e
            if r['M']: _cat[f"M{int(r['M'])}"] = e
    m = re.fullmatch(r'(M|NGC|IC)\s*0*(\d+)(.*)', name.strip())
    if not m: raise KeyError(f'{name}: use M, NGC or IC numbers, or pass your own position')
    k = m[1]+(m[2] if m[1] == 'M' else m[2].zfill(4))+m[3]
    if k not in _cat: raise KeyError(f'{name} is not in OpenNGC')
    return _cat[k]

class Proj:
    """Sky to flat map, in degrees from the center. x grows to the west (right), y to the north (up)."""
    def __init__(s, ra0, dec0): s.r0, s.d0 = np.radians(ra0), np.radians(dec0)
    def __call__(s, ra, dec):
        r, d = np.radians(ra), np.radians(dec); dr = r-s.r0
        cosc = np.sin(s.d0)*np.sin(d)+np.cos(s.d0)*np.cos(d)*np.cos(dr)
        c = np.arccos(np.clip(cosc, -1, 1)); k = np.where(c < 1e-9, 1, c/np.maximum(np.sin(c), 1e-12))
        return (-np.degrees(k*np.cos(d)*np.sin(dr)), np.degrees(k*(np.cos(s.d0)*np.sin(d)-np.sin(s.d0)*np.cos(d)*np.cos(dr))))

def _shape(ax, x, y, major, minor, pa, color):
    for kw in (dict(facecolor=color, alpha=.45, lw=0), dict(facecolor='none', edgecolor=color, lw=1.1)):
        ax.add_patch(Ellipse((x, y), major, minor, angle=90+pa, zorder=5, **kw))

def _num(v): return f'{v:,.0f}' if v >= 1 else f'{v:g}'

# ------------------------------------------------------------------------------------------------ same ruler
def same_ruler(c, name, panels, bar_ly, width_ly=None, cols=3, colors=None):
    """Draw each panel's objects at one physical scale, projected on the sky.

    panels: list of dict(title, note, pc, members). pc = the ONE distance in parsecs used for that panel.
      members: catalog names, or tuples (label, ra_deg, dec_deg, major_arcmin, minor_arcmin, pa_deg).
    bar_ly: length of the shared scale bar, in light-years. width_ly: panel width; chosen to fit if left out.
    Every member needs a size: one with none in the catalog raises an error instead of being skipped."""
    done = []
    for p in panels:
        rows = []
        for m in p['members']:
            if isinstance(m, str):
                e = lookup(m)
                if e['major'] is None: raise ValueError(f'{m}: no size in OpenNGC; pass a tuple with a sourced size')
                m = (m, e['ra'], e['dec'], e['major'], e['minor'] or e['major'], e['pa'])
            rows.append(m)
        ra = np.array([m[1] for m in rows]); ra = np.degrees(np.angle(np.exp(1j*np.radians(ra)).mean()))
        P = Proj(ra, np.mean([m[2] for m in rows])); k = np.pi/180*p['pc']*LY_PER_PC       # light-years per degree
        xy = np.array([[float(v) for v in P(m[1], m[2])] for m in rows])*k
        half = np.array([m[3] for m in rows])[:, None]/120*k
        lo, hi = (xy-half).min(0), (xy+half).max(0)
        done.append((p, rows, xy-(lo+hi)/2, k, hi-lo))
    W = 7.2; pw = W/cols; ph = pw*1.2; head = .62; foot = .55; nr = -(-len(done)//cols); H = nr*ph+foot
    need = max(max(d[4][0]/.92, d[4][1]/((ph-head)/pw*.94)) for d in done); w = width_ly or need
    if w < need*.92: print(f'warning: width_ly={w:g} clips an object; {need:.0f} fits everything')
    fig = plt.figure(figsize=(W, H))
    for i, (p, rows, xy, k, _) in enumerate(done):
        ax = fig.add_axes([(i % cols)/cols, 1-(i//cols+1)*ph/H, 1/cols, ph/H]); u = w/pw                # ly per inch
        ax.set_xlim(-w/2, w/2); ax.set_ylim(-(ph-head)/2*u, ((ph-head)/2+head)*u); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(True); s.set_color(c['rule']); s.set_linewidth(1)
        for (x, y), m in zip(xy, rows): _shape(ax, x, y, m[3]/60*k, m[4]/60*k, m[5], (colors or [c['a']]*len(done))[i])
        top = ((ph-head)/2+head)*u
        ax.text(0, top-.12*u, p['title'], ha='center', va='top', color=c['strong'], fontweight='bold')
        ax.text(0, top-.34*u, p['note'], ha='center', va='top', color=c['muted'], fontsize=9.5)
    ax = fig.add_axes([0, 0, 1, foot/H]); ax.set_xlim(0, cols*w); ax.set_ylim(0, 1); ax.axis('off'); mid = cols*w/2
    ax.plot([mid-bar_ly/2, mid+bar_ly/2], [.68]*2, color=c['ink'], lw=1.8)
    ax.text(mid, .5, f'{_num(bar_ly)} light-years, the same in every panel', ha='center', va='top', color=c['ink'])
    print(f'{name}: panel width {w:,.4g} light-years'); return save(fig, name)

# ------------------------------------------------------------------------------------------------ sky map + frames
class SkyMap:
    """A star chart centered on a catalog name or an (ra_deg, dec_deg) pair."""
    def __init__(s, c, center, width_deg, maglim=9.0, size=(7.2, 6.0), lines=False):
        s.c, (W, H) = c, size; e = center if isinstance(center, tuple) else (lookup(center)['ra'], lookup(center)['dec'])
        if maglim > 9: raise ValueError('the star file stops at V = 9')
        s.center, s.P, s.hw = e, Proj(*e), width_deg/2; s.hh = s.hw*H/W; s.u = width_deg/W       # degrees per inch
        s.fig = plt.figure(figsize=size); ax = s.ax = s.fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(-s.hw, s.hw); ax.set_ylim(-s.hh, s.hh); ax.axis('off')
        R = np.array([[float(r[k]) for k in ('ra_deg', 'dec_deg', 'mag')] for r in csv.DictReader(open(f'{D}/hyg-v9.csv'))])
        x, y = s.P(R[:, 0], R[:, 1]); k = (abs(x) < s.hw) & (abs(y) < s.hh) & (R[:, 2] <= maglim)
        ax.scatter(x[k], y[k], s=2+(maglim+.6-np.maximum(R[k, 2], 0))**2*1.6, color=c['strong'], lw=0, zorder=3)
        if lines:
            for f in json.load(open(f'{D}/constellations.lines.json'))['features']:
                for L in f['geometry']['coordinates']:
                    a = np.array(L); X, Y = s.P(a[:, 0], a[:, 1])
                    if np.hypot(X, Y).max() < 90: ax.plot(X, Y, color=c['rule'], lw=1.1, zorder=1)
        ax.text(-s.hw+.12*s.u, s.hh-.12*s.u, 'N ↑   E ←', color=c['muted'], va='top', zorder=9, bbox=s._bg())
        b = next(v for v in (20, 10, 5, 2, 1, .5, .2, .1) if v <= width_deg/5)
        ax.plot([s.hw-.2*s.u-b, s.hw-.2*s.u], [-s.hh+.2*s.u]*2, color=c['ink'], lw=1.6, zorder=9)
        ax.text(s.hw-.2*s.u-b/2, -s.hh+.25*s.u, f'{b:g}°', color=c['ink'], ha='center', va='bottom', zorder=9)
        s.stars = int(k.sum())
    def _bg(s): return dict(facecolor=s.c['bg'], lw=0, pad=1.5)
    def label(s, at, text, dx=.15, dy=0, color=None, ha='left', bold=False):
        """at: catalog name or (ra, dec). dx, dy in inches on the page."""
        p = at if isinstance(at, tuple) else (lookup(at)['ra'], lookup(at)['dec']); x, y = s.P(*p)
        s.ax.text(x+dx*s.u, y+dy*s.u, text, color=color or s.c['ink'], ha=ha, va='center', zorder=9, fontweight='bold' if bold else 'normal', bbox=s._bg())
    def obj(s, name, text=None, **kw):
        """Draw a catalog object at its true size and tilt, and label it."""
        e = lookup(name); x, y = s.P(e['ra'], e['dec'])
        if e['major'] is None: raise ValueError(f'{name}: no size in OpenNGC')
        _shape(s.ax, x, y, e['major']/60, (e['minor'] or e['major'])/60, e['pa'], s.c['a']); s.label(name, text or name, color=s.c['a'], bold=True, **kw)
    def moon(s):
        """A half-degree circle in the lower left, for scale."""
        r = .25; x, y = -s.hw+r+.2*s.u, -s.hh+r+.2*s.u
        s.ax.add_patch(Circle((x, y), r, facecolor='none', edgecolor=s.c['muted'], lw=1.2, ls=(0, (4, 2)), zorder=6))
        s.ax.text(x+r+.1*s.u, y, 'Full Moon,\nsame scale', color=s.c['muted'], fontsize=9.5, va='center', zorder=9, bbox=s._bg())
    def frame(s, scope, at=None, angle=0, text=None, dashed=False):
        """A telescope's single-frame field. scope: a key of SCOPES or (long_deg, short_deg). at: center (default: map
        center). angle: tilt of the LONG side from north toward east. Alt-az scopes turn on the sky, so angle depends on
        the time of night: use outline() for a photo we actually took."""
        a, b = SCOPES[scope] if isinstance(scope, str) else scope
        p = s.center if at is None else at if isinstance(at, tuple) else (lookup(at)['ra'], lookup(at)['dec'])
        x, y = s.P(*p); t = np.radians(90+angle); U = np.array([np.cos(t), np.sin(t)]); V = np.array([-U[1], U[0]])
        q = np.array([[x, y]+i*a/2*U+j*b/2*V for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))]); s._box(q, text, dashed); return q
    def outline(s, corners, text=None, dashed=False):
        """The true outline of one of our photos: four (ra, dec) corners from a plate solution."""
        q = np.array([[float(v) for v in s.P(*p)] for p in corners]); s._box(q, text, dashed); return q
    def _box(s, q, text, dashed):
        s.ax.add_patch(Polygon(q, closed=True, facecolor='none', edgecolor=s.c['b'], lw=1.6, ls=(0, (4, 2)) if dashed else '-', zorder=4, joinstyle='miter'))
        if text:
            i = np.argmax(q[:, 1]); s.ax.text(q[i, 0], q[i, 1]+.08*s.u, text, color=s.c['b'], ha='center', va='bottom', zorder=9, bbox=s._bg())
    def save(s, name): print(f'{name}: {s.stars} stars'); return save(s.fig, name)
