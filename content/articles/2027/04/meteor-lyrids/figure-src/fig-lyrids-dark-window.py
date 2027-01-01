"""Lyrids peak night, April 22-23, 2027, from North Adams, MA (42.7 N, 73.11 W):
radiant and Moon altitude (astropy), flat horizon. Radiant RA 271, Dec +34 (IMO 2027)."""
import numpy as np, matplotlib.pyplot as plt, warnings
warnings.filterwarnings("ignore")
from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy="ignore"
from astropy.time import Time
from astropy.coordinates import EarthLocation, AltAz, SkyCoord, get_sun, get_body
import astropy.units as u
from nbas_style import use, save
c = use()
loc = EarthLocation(lat=42.7*u.deg, lon=-73.11*u.deg, height=300*u.m)
x = np.linspace(20, 29, 541)                     # hours EDT, April 22
t = Time("2027-04-22 00:00") + (x+4)*u.hour
f = AltAz(obstime=t, location=loc)
rad = SkyCoord(271*u.deg, 34*u.deg).transform_to(f).alt.deg
moon = get_body("moon", t, loc).transform_to(f).alt.deg
sun = get_sun(t).transform_to(f).alt.deg
dark = x[sun < -18]; d0, d1 = dark[0], dark[-1]
rise = x[np.argmax(moon > -0.3)]
def hm(h):
    m = int(round(h*60)); return f"{(m//60)%12 or 12}:{m%60:02d}"
print("dark", hm(d0), "moonrise", hm(rise), "dawn", hm(d1))
fig, ax = plt.subplots(figsize=(7.2, 3.8))
fig.subplots_adjust(left=.085, right=.98, top=.97, bottom=.115)
ax.axvspan(20, d0, color=c["muted"], alpha=.18, lw=0); ax.axvspan(d1, 29, color=c["muted"], alpha=.18, lw=0)
ax.axvspan(d0, rise, color=c["a"], alpha=.22, lw=0)
ax.grid(axis="y"); ax.set_axisbelow(True)
ax.plot(x, np.where(rad>0, rad, np.nan), color=c["a"], lw=2.4)
ax.plot(x, np.where(moon>0, moon, np.nan), color=c["b"], lw=2.4, ls="--")
ax.text(25.2, 69, "Lyrid radiant", color=c["a"], ha="right", fontweight="bold")
ax.text(26.3, 25, "Moon (94% lit)", color=c["b"], ha="center", fontweight="bold")
ax.text((d0+rise)/2, 72, f"Dark, no Moon\n{hm(d0)}–{hm(rise)}", ha="center", va="center", color=c["strong"], fontweight="bold")
ax.text((20+d0)/2, 45, "Twilight", ha="center", color=c["ink"], rotation=90, va="center")
ax.text((d1+29)/2, 45, "Dawn", ha="center", color=c["ink"], rotation=90, va="center")
ax.set_xlim(20, 29); ax.set_ylim(0, 90)
ax.set_xticks(range(20, 30)); ax.set_xticklabels(["8 PM","9","10","11","Midnight","1 AM","2","3","4","5"])
ax.set_ylabel("Height above horizon (degrees)")
save(fig, "fig-lyrids-dark-window")
