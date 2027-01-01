"""Lyrids 2027 modeled activity profile (ZHR vs. date, Eastern Daylight Time).
Peak ZHR 18 at 2027-04-23 01:40 UT: IMO 2027 calendar.
Width: full width at half maximum, mean 32.1 h, range 14.8-61.7 h (1988-2000): IMO 2020 calendar.
Shape: ZHR = ZHRmax * 10^(-B|t-t0|), the form used by Jenniskens (1994), symmetric.
Full Moon 2027-04-20 22:27 UT."""
import numpy as np, matplotlib.pyplot as plt, matplotlib.dates as md
from datetime import datetime, timedelta
from nbas_style import use, save
c = use()
EDT = timedelta(hours=-4)
peak = datetime(2027, 4, 23, 1, 40) + EDT
full = datetime(2027, 4, 20, 22, 27) + EDT
t0, t1 = datetime(2027, 4, 14), datetime(2027, 5, 1)
h = np.sort(np.append(np.arange(0, (t1-t0).total_seconds()/3600, 0.25), (peak-t0).total_seconds()/3600))
t = [t0 + timedelta(hours=float(x)) for x in h]
dh = np.abs(h - (peak-t0).total_seconds()/3600)
zhr = lambda fwhm: 18 * 0.5**(dh/(fwhm/2))
fig, ax = plt.subplots(figsize=(7.2, 3.8))
fig.subplots_adjust(left=.095, right=.98, top=.96, bottom=.11)
ax.grid(axis="y"); ax.set_axisbelow(True)
ax.fill_between(t, zhr(14.8), zhr(61.7), color=c["a"], alpha=.22, lw=0)
ax.plot(t, zhr(32.1), color=c["a"], lw=2.4)
ax.axvline(full, color=c["b"], ls="--", lw=1.4, ymax=.80)
ax.text(full, 20.3, "Full Moon\nApr 20, 6:27 PM EDT", color=c["b"], ha="center", va="bottom", fontweight="bold", linespacing=1.15, bbox=dict(fc=c["bg"], ec="none", pad=1.5))
ax.text(peak+timedelta(hours=8), 18.3, "Lyrids: ZHR 18\nApr 22, 9:40 PM EDT", color=c["a"], ha="left", va="bottom", fontweight="bold", linespacing=1.15, bbox=dict(fc=c["bg"], ec="none", pad=1.5))
ax.annotate("Shading: how much the width\nvaried from year to year", xy=(peak+timedelta(hours=27), 7.2), xytext=(peak+timedelta(hours=58), 10.5),
            color=c["ink"], fontsize=9.5, va="center", bbox=dict(fc=c["bg"], ec="none", pad=1.5), arrowprops=dict(arrowstyle="-", color=c["muted"], lw=1))
ax.set_ylim(0, 25); ax.set_xlim(t0, t1)
ax.set_ylabel("ZHR (meteors per hour, ideal skies)")
ax.xaxis.set_major_locator(md.DayLocator(bymonthday=range(14, 31, 2))); ax.xaxis.set_major_formatter(md.DateFormatter("Apr %d"))
save(fig, "fig-lyrids-zhr")
