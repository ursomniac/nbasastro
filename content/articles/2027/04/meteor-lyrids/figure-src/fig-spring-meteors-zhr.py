"""Lyrids and Eta Aquariids 2027, modeled ZHR vs. date (EDT).
LYR: peak 18, Apr 23 01:40 UT (IMO 2027); exponential, FWHM 32.1 h (IMO 2020, 1988-2000 mean).
ETA: peak 50, May 6 09 UT; above ZHR 30 about May 3-10 (IMO 2027); FWHM 7-8 d (Egal et al. 2020).
Gaussian shape with FWHM 7.5 d is an illustrative choice for the broad top."""
import numpy as np, matplotlib.pyplot as plt, matplotlib.dates as md
from datetime import datetime, timedelta
from nbas_style import use, save
c = use()
t0, t1 = datetime(2027, 4, 14), datetime(2027, 5, 29)
x = np.arange(md.date2num(t0), md.date2num(t1), 1/96)
lp = md.date2num(datetime(2027, 4, 22, 21, 40)); ep = md.date2num(datetime(2027, 5, 6, 5, 0))
x = np.sort(np.append(x, lp))
lyr = 18*0.5**(np.abs(x-lp)/(32.1/24/2))
eta = np.where(x >= md.date2num(datetime(2027, 4, 19)), 50*0.5**(((x-ep)/3.75)**2), np.nan)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
fig.subplots_adjust(left=.095, right=.98, top=.96, bottom=.11)
ax.grid(axis="y"); ax.set_axisbelow(True)
ax.plot(x, lyr, color=c["a"], lw=2.4); ax.plot(x, eta, color=c["b"], lw=2.4)
ax.text(lp, 20, "Lyrids: ZHR 18\nApr 22", color=c["a"], ha="center", va="bottom", fontweight="bold")
ax.text(ep, 52, "Eta Aquariids: ZHR 50\nMay 6", color=c["b"], ha="center", va="bottom", fontweight="bold")
for d, label in ((datetime(2027,4,20,18,27), "Full\nMoon"), (datetime(2027,5,6,7,0), "New\nMoon")):
    n = md.date2num(d); ax.plot([n, n], [0, 3], color=c["ink"], lw=1.2)
    ax.text(n, 32 if "Full" in label else 12, label, ha="center", va="bottom", color=c["ink"], fontsize=9.5,
            bbox=dict(fc=c["bg"], ec="none", pad=1.5))
    ax.plot([n, n], [3, 31 if "Full" in label else 11], color=c["muted"], ls=":", lw=1)
ax.set_ylim(0, 63); ax.set_xlim(t0, t1)
ax.set_ylabel("ZHR (meteors per hour, ideal skies)")
ax.xaxis.set_major_locator(md.WeekdayLocator(byweekday=md.TH)); ax.xaxis.set_major_formatter(md.DateFormatter("%b %-d"))
ax.text(.99, .97, "Modeled profiles", transform=ax.transAxes, ha="right", va="top", color=c["muted"], fontsize=9.5)
save(fig, "fig-spring-meteors-zhr")
