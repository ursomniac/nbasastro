#!/usr/bin/env python3
"""
fetch_galilean_events.py
Ticket #22 — Galilean satellite phenomena table

UPDATE 2026-10-31 (supersedes the notes below where they disagree):
  - IMCCE is now the PRIMARY source again, parsing the real per-year file
    ftp_jupiter_Events_UT_<year>.txt (fixed-width, four events per line; see
    parse_imcce_events_text). Live fetch first, then a committed copy at
    static/data/_cache/ftp_jupiter_Events_UT_<year>.txt. Project Pluto is the
    fallback if IMCCE yields nothing. Checked against Project Pluto for
    2027-01-10..14: all 12 events agree within 2 minutes.
  - Visibility filter fixed: it dropped every event whenever Jupiter rose
    after 00:00 UTC (dusk was taken from the wrong evening), and the equation
    of time had the wrong sign in the twilight calculation.
  - Known limitation (both sources): only events with BOTH phases in the
    window are kept (pair_imcce_half_events). Single-phase events -- e.g. an
    eclipse disappearance whose reappearance happens behind Jupiter -- are
    dropped. Mutual events are not covered at all.

Fetch strategy (original notes):
  Project Pluto jevent.htm is the primary (and currently only enabled) source.
  Covers all four classical phenomena: eclipse, occultation, transit, shadow transit.
  The page itself is correct and complete (confirmed by hand: full year, no
  gaps, right format) -- but a live fetch of it from inside this GitHub
  Actions job comes back HTTP 200 with content that parses to zero events,
  while the identical URL fetched by hand (curl, or a normal browser UA)
  works fine. No exception is raised either way, so this fails silently.
  Root cause not fully confirmed under time pressure -- leading suspects are
  the bot-like User-Agent this script used to send, or GitHub's shared
  runner IPs getting different treatment from Project Pluto's server.

  To not depend on solving that today, load_pluto_html() now: (1) tries a
  live fetch with a normal browser User-Agent, in case that alone was the
  problem; (2) validates the response actually looks like a populated page
  (hundreds of event-code hits expected) rather than trusting any HTTP 200;
  (3) automatically falls back to a cached, git-committed copy of the page
  (PLUTO_CACHE_PATH) if either of those fail. Nothing here requires anyone
  to remember to run anything for the site to keep showing correct-ish data
  -- refresh the cache by hand (scripts/fetch_pluto_cache.sh) whenever
  convenient, or wire up a low-frequency job later.

  IMCCE phenjupiter (intended as the authoritative NOE-5-2021 source) is
  PARKED, not deleted -- set USE_IMCCE=true to re-enable it. As of 2026-07:

    - The original IMCCE_PHEN_URL_TMPL path (phen_jup_<year>.txt) does not
      exist on IMCCE's server at all -- confirmed via the real directory
      listing at https://ftp.imcce.fr/pub/ephem/satel/phenjupiter/. It was
      apparently guessed or copied from stale documentation and has never
      worked, silently falling through to Project Pluto every run.
    - The real per-year files there are named ftp_jupiter_Events_UT_<year>.txt
      (confirmed against a real downloaded 2027 copy). That one is a dense,
      fixed-width, four-column-per-line layout that doesn't match the
      delimited format _parse_imcce_line() expects.
    - Also present, untried: phenE.<year> / phenF.<year> (~57K, vs. ~72K for
      the Events_UT file) -- possibly English/French-labeled variants in a
      different, more delimited format. Worth checking first before writing
      a parser for the packed Events_UT layout.

  Whichever file ends up being used, update IMCCE_PHEN_URL_TMPL and
  _parse_imcce_line() together, then flip USE_IMCCE back on. Project Pluto
  covers the same four phenomena and has been reliably correct every night
  this whole time, so there's no urgency here.

Jupiter rise/set filtering:
  Uses IMCCE Miriade RTS API to determine whether Jupiter is above the horizon
  during night hours for each event date, at the fixed observer coordinates.
  Observer: lat=42.7°N, lon=73.11°W  (Albany/Troy NY area)
  Note: times are accurate to within ~5 minutes for observers within ~60 miles
  of this coordinate; the RTS horizon calculation does not account for terrain.

CLI options (Ticket #22 follow-up -- added to debug the "0 events" filtering bug):
  --no-filter             Skip the Jupiter-visibility filter entirely. Every raw
                          event from the source (Pluto/IMCCE) is written out,
                          so you can confirm the fetch/parse stage independently
                          of the filter.
  --date-range START END  Override the default "today .. today+WINDOW_DAYS"
                          window with an explicit range (YYYY-MM-DD YYYY-MM-DD,
                          END exclusive). Useful for probing a future date to
                          see whether events start showing up.
  --help                  List all options.
  (no options)            Same as before: today .. today+WINDOW_DAYS, filter applied.

Output: static/data/galilean-events.json (relative to repo root)
Run:    python scripts/fetch_galilean_events.py
        python scripts/fetch_galilean_events.py --no-filter
        python scripts/fetch_galilean_events.py --date-range 2026-12-01 2026-12-15
        python scripts/fetch_galilean_events.py --no-filter --date-range 2026-12-01 2026-12-15
        python scripts/fetch_galilean_events.py --help
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import URLError

# ── Configuration ──────────────────────────────────────────────────────────────

OBSERVER_LAT = float(os.environ.get("OBSERVER_LAT", "42.7"))
OBSERVER_LON = float(os.environ.get("OBSERVER_LON", "-73.11"))   # west = negative
WINDOW_DAYS  = int(os.environ.get("WINDOW_DAYS", "15"))
OUTPUT_PATH  = Path(os.environ.get("OUTPUT_PATH",
                    Path(__file__).parent.parent / "static" / "data" / "galilean-events.json"))

# IMCCE is parked (see module docstring above) -- defaults OFF so the working
# Project Pluto path is what actually runs, without deleting the IMCCE code.
# 2026-10-31: IMCCE re-enabled as the primary source now that the parser
# matches the real file layout; Project Pluto remains the fallback.
USE_IMCCE = os.environ.get("USE_IMCCE", "true").strip().lower() in ("1", "true", "yes")

# Project Pluto's jevent.htm reads correctly (full year, right format) when
# fetched from a normal machine -- confirmed by hand with curl. It reads back
# as 0 events when fetched live from inside this GitHub Actions job, with no
# fetch error logged, meaning something about the CI environment (shared IP
# range, the bot-like User-Agent below, or similar) gets a different response
# without triggering an exception. Rather than chase that down under time
# pressure, PLUTO_CACHE_PATH lets a periodically-refreshed, git-committed
# copy of the page stand in for the live fetch: refresh it by hand (or via a
# separate low-frequency job later) from somewhere proven to work. Priority
# is: (1) live fetch, now with a real browser User-Agent instead of the
# bot-like one below, in case that's what triggered CI getting back different
# content than a hand-run curl gets; (2) if that fails, or "succeeds" but the
# response doesn't actually look like a populated events page, fall back to
# this cached copy automatically -- no one has to remember to run anything
# for the site to keep showing correct-ish data even if the live fetch never
# gets fixed. Refresh the cache by hand whenever convenient (see the
# fetch_pluto_cache.sh helper), or wire up a low-frequency job later.
PLUTO_CACHE_PATH = Path(os.environ.get("PLUTO_CACHE_PATH",
                        Path(__file__).parent.parent / "static" / "data" / "_cache" / "jevent.htm"))
PLUTO_USER_AGENT = os.environ.get("PLUTO_USER_AGENT",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

# Miriade RTS numeric body codes: 5=Jupiter, 10=Sun
# Comma must be URL-encoded as %2C in the query string
RTS_URL = (
    "https://ssp.imcce.fr/webservices/miriade/api/rts.php"
    "?-body=5"
    "&-nbd={nbd}"
    "&-step=1"
    "&-observer={lon}+{lat}"
    "&-ep={ep}"
    "&-twilight=1"
    "&-mime=json"
    "&-from=SSO-Dashboard-ticket22"
)

# Per IMCCE's own Miriade rts docs (https://ssp.imcce.fr/webservices/miriade/api/rts),
# -nbd must satisfy 1 <= nbd < 731. Checked here so a large --date-range fails
# fast with a clear message instead of silently getting an API error.
RTS_MAX_NBD = 730

# IMCCE phenjupiter data file (HTTPS mirror of the FTP). Published one file
# per calendar year as phen_jup_<YEAR>.txt -- NOT hardcoded to a single year:
# fetch_imcce_events() below fills in {year} for every calendar year touched
# by the requested [start, end) window, so this keeps working every January
# without anyone needing to edit this file again.
# 2026-10-31: the real per-year file (confirmed against the downloaded 2027 copy).
IMCCE_PHEN_URL_TMPL = "https://ftp.imcce.fr/pub/ephem/satel/phenjupiter/ftp_jupiter_Events_UT_{year}.txt"
# Committed fallback copies, one per year, same filename as on IMCCE's server:
#   static/data/_cache/ftp_jupiter_Events_UT_<year>.txt
# Used automatically if the live fetch fails or doesn't parse. Drop next
# year's file in here once IMCCE publishes it.
IMCCE_CACHE_DIR = Path(os.environ.get("IMCCE_CACHE_DIR",
                       Path(__file__).parent.parent / "static" / "data" / "_cache"))

# Project Pluto fallback
PLUTO_URL = "https://www.projectpluto.com/jevent.htm"

# ── Satellite / event-type mappings ───────────────────────────────────────────

SAT_NAME = {"I": "Io", "II": "Europa", "III": "Ganymede", "IV": "Callisto",
            "501": "Io", "502": "Europa", "503": "Ganymede", "504": "Callisto",
            "1": "Io", "2": "Europa", "3": "Ganymede", "4": "Callisto"}

# IMCCE codes (old and new style)
EVENT_TYPE_MAP = {
    # Eclipse by Jupiter
    "E.C": "eclipse_start", "E.F": "eclipse_end",
    "EC.D": "eclipse_start", "EC.F": "eclipse_end",
    # Occultation by Jupiter
    "IM": "occultation_start", "EM": "occultation_end",
    "OC.D": "occultation_start", "OC.F": "occultation_end",
    # Transit (satellite in front of Jupiter)
    "P.C": "transit_start", "P.F": "transit_end",
    "TR.D": "transit_start", "TR.F": "transit_end",
    # Shadow transit (satellite shadow on Jupiter disk)
    "O.C": "shadow_transit_start", "O.F": "shadow_transit_end",
    "SH.D": "shadow_transit_start", "SH.F": "shadow_transit_end",
    # ftp_jupiter_Events_UT_<year>.txt codes (2026-10-31):
    #   EC D/R eclipse disappearance/reappearance, OC D/R occultation,
    #   TR I/E transit ingress/egress, SH I/E shadow ingress/egress
    "EC D": "eclipse_start",        "EC R": "eclipse_end",
    "OC D": "occultation_start",    "OC R": "occultation_end",
    "TR I": "transit_start",        "TR E": "transit_end",
    "SH I": "shadow_transit_start", "SH E": "shadow_transit_end",
}

# Project Pluto codes
PLUTO_TYPE_MAP = {
    "Ecl": "eclipse",
    "Occ": "occultation",
    "Tra": "transit",
    "Sha": "shadow_transit",
}
PLUTO_SAT_MAP = {"I": "Io", "II": "Europa", "III": "Ganymede", "IV": "Callisto"}

DISPLAY_LABELS = {
    "eclipse":             "Eclipse (by Jupiter)",
    "occultation":         "Occultation (by Jupiter)",
    "transit":             "Transit (front of Jupiter)",
    "shadow_transit":      "Shadow Transit",
    "mutual_eclipse":      "Mutual Eclipse",
    "mutual_occultation":  "Mutual Occultation",
}

# ── Helpers ───────────────────────────────────────────────────────────────────

def fetch_url(url: str, timeout: int = 20, user_agent: str = "SSO-Dashboard/1.0 (ticket#22)"):
    """Fetch a URL, returning bytes or None on failure."""
    try:
        req = Request(url, headers={"User-Agent": user_agent})
        with urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except (URLError, Exception) as exc:
        print(f"[WARN] fetch failed: {url}\n       {exc}", file=sys.stderr)
        return None


def date_window():
    now = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    return now, now + timedelta(days=WINDOW_DAYS)


# ── Jupiter visibility filter ─────────────────────────────────────────────────

def fetch_jupiter_windows(start: datetime, nbd: int):
    """
    Returns {date_str: {"rise_utc": HH:MM, "set_utc": HH:MM,
                         "astro_dusk": HH:MM, "astro_dawn": HH:MM}}
    for each day in the window.  Any day where Jupiter doesn't rise or
    rises only during daytime is omitted → events on those days are filtered out.
    """
    url = RTS_URL.format(
        nbd=nbd,
        lon=OBSERVER_LON,
        lat=OBSERVER_LAT,
        ep=start.strftime("%Y-%m-%d"),
    )
    raw = fetch_url(url)
    if raw is None:
        print("[WARN] Miriade RTS unavailable — skipping visibility filter", file=sys.stderr)
        return {}

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"[WARN] Miriade RTS JSON parse error: {exc}", file=sys.stderr)
        return {}

    windows = {}

    # Response keys are the numeric body codes as strings: "5"=Jupiter, "10"=Sun
    jup_records = data.get("5", [])

    def extract_hour(field):
        """field is either None, a dict, or a list of dicts — handle all cases."""
        if not field:
            return None
        if isinstance(field, list):
            field = field[0] if field else None
        if isinstance(field, dict):
            return field.get("hour", "")
        return None

    for rec in jup_records:
        date_str = rec.get("date", "")
        rising  = rec.get("rising")
        setting = rec.get("setting")
        if not rising or not setting:
            continue   # Jupiter doesn't rise this day

        rise_hms = extract_hour(rising)
        set_hms  = extract_hour(setting)
        rise_jd  = _hms_to_jd(rise_hms, date_str)
        set_jd   = _hms_to_jd(set_hms,  date_str)
        if rise_jd is None or set_jd is None:
            continue

        # If Jupiter sets before it rises on this calendar date, it sets next day
        if set_jd < rise_jd:
            set_jd += 1.0

        windows[date_str] = (rise_jd, set_jd)

    return windows



def _dt_to_jd(dt):
    """Convert a UTC-aware datetime to Julian Date."""
    a = (14 - dt.month) // 12
    y = dt.year + 4800 - a
    m = dt.month + 12*a - 3
    jdn = dt.day + (153*m+2)//5 + 365*y + y//4 - y//100 + y//400 - 32045
    return jdn + (dt.hour - 12)/24.0 + dt.minute/1440.0 + dt.second/86400.0


def _jd_to_dt(jd):
    """Convert Julian Date to UTC-aware datetime."""
    return datetime.fromtimestamp((jd - 2440587.5) * 86400, tz=timezone.utc)


def _hms_to_jd(hms_str, date_str):
    """
    Convert a Miriade HH:MM time string + a YYYY-MM-DD date string to Julian Date.
    Both are in true UTC (no timezone offset applied).
    Returns None if parsing fails.
    """
    if not hms_str or not date_str:
        return None
    try:
        dt = datetime.strptime(f"{date_str} {hms_str}", "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        return _dt_to_jd(dt)
    except ValueError:
        return None


def _civil_twilight_jd(date_utc, lat_deg, lon_deg):
    """
    Return (jd_dawn, jd_dusk) for civil twilight (Sun at -6 deg) as Julian Dates.
    Uses Spencer (1971) solar declination — accurate to ~1 min.
    No timezone arithmetic. No modulo.
    """
    import math
    doy = date_utc.timetuple().tm_yday
    B = math.radians((360.0/365.0) * (doy - 81))
    dec = 23.45 * math.sin(B)
    eot_min = 9.87*math.sin(2*B) - 7.53*math.cos(B) - 1.5*math.sin(B)
    jd_noon = _dt_to_jd(date_utc.replace(hour=12, minute=0, second=0, microsecond=0))
    # 2026-10-31 fix: equation of time was added; it must be subtracted
    # (apparent noon = 12:00 mean - EoT). The wrong sign put dusk/dawn up to
    # ~30 min off in Feb and Nov.
    jd_solar_noon = jd_noon - eot_min/1440.0 - lon_deg/360.0
    lat   = math.radians(lat_deg)
    dec_r = math.radians(dec)
    cos_ha = (math.sin(math.radians(-6.0)) - math.sin(lat)*math.sin(dec_r)) /              (math.cos(lat)*math.cos(dec_r))
    if abs(cos_ha) > 1:
        return None, None
    ha_days = math.degrees(math.acos(cos_ha)) / 360.0
    return jd_solar_noon - ha_days, jd_solar_noon + ha_days   # jd_dawn, jd_dusk


def _jupiter_arcs_near(jd_start, jd_end, windows):
    """
    Yield every (rise_jd, set_jd) arc whose date key lies within a day of the
    event. Keys are the UTC date of each rise (see fetch_jupiter_windows).
    """
    d0 = _jd_to_dt(jd_start) - timedelta(days=1)
    d1 = _jd_to_dt(jd_end) + timedelta(days=1)
    d = d0
    seen = set()
    while d.date() <= d1.date():
        key = d.strftime("%Y-%m-%d")
        if key in windows and key not in seen:
            seen.add(key)
            yield windows[key]
        d += timedelta(days=1)


def _nights_overlapping(jd_a, jd_b):
    """
    Yield (dusk_jd, dawn_jd) for every night that could overlap [jd_a, jd_b].
    A night runs from civil dusk on UTC date D to civil dawn on UTC date D+1.

    2026-10-31 fix: the old code took dusk from the rise date and dawn from the
    set date. Whenever Jupiter rises after 00:00 UTC (7 PM EST / 8 PM EDT), the
    "dusk" of the rise date is the NEXT evening, so the computed window came out
    empty and every event was dropped -- i.e. the table was always empty from
    late summer until Jupiter started rising before 7 PM EST.
    """
    d = _jd_to_dt(jd_a).replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)
    last = _jd_to_dt(jd_b)
    while d <= last:
        _, dusk = _civil_twilight_jd(d, OBSERVER_LAT, OBSERVER_LON)
        dawn, _ = _civil_twilight_jd(d + timedelta(days=1), OBSERVER_LAT, OBSERVER_LON)
        if dusk is not None and dawn is not None:
            yield dusk, dawn
        d += timedelta(days=1)


def event_visible(start_utc, end_utc, windows):
    """
    True if the event overlaps, at all, a time when Jupiter is above the
    horizon AND it is dark (Sun below -6 deg, civil twilight).

    Overlap test: event_start < obs_end AND event_end > obs_start, so an event
    that starts in twilight but ends in darkness is included, and one that
    starts before Jupiter sets but finishes after is included.

    end_utc may be None (unpaired event) -- treated as a point event at start.
    """
    if not windows:
        return True

    jd_start = _dt_to_jd(start_utc)
    jd_end   = _dt_to_jd(end_utc) if end_utc else jd_start

    for rise_jd, set_jd in _jupiter_arcs_near(jd_start, jd_end, windows):
        for dusk_jd, dawn_jd in _nights_overlapping(rise_jd, set_jd):
            obs_start = max(rise_jd, dusk_jd)
            obs_end   = min(set_jd, dawn_jd)
            if obs_end <= obs_start:
                continue
            if jd_start < obs_end and jd_end > obs_start:
                return True
    return False




# ── IMCCE phenjupiter parser ──────────────────────────────────────────────────

_IMCCE_BLOCK_RE = re.compile(
    r"^\s*(\d{1,2})\s([ \d]{2})([ \d]{2})\s+(I|II|III|IV)\s(SH|TR|EC|OC)\s([IEDR])\s*$"
)


def parse_imcce_events_text(text: str, year: int, start: datetime, end: datetime):
    """
    Parse IMCCE's ftp_jupiter_Events_UT_<year>.txt (times in UT).

    Layout (fixed width, confirmed on the 2027 file, 2026-10-31):
      cols 0-1  two-digit year ("27"), cols 2-3 month (%2d), then four
      19-character blocks per line, each one event:
        day (%2d, 0 = last day of the previous month), HH (%2d), MM (%2d),
        satellite (I-IV), code (SH/TR/EC/OC), phase (I/E or D/R).
      e.g. "27 1  0  836    I SH I   7 1537   II OC R  ..."
           -> 2026-12-31 08:36 Io shadow ingress; 2027-01-07 15:37 Europa occ. reappearance
    The file also has trailing tables (satellite coordinates, conjunction
    times in TT); their lines don't start with the two-digit year + month
    and are ignored.
    """
    yy = f"{year % 100:02d}"
    line_re = re.compile(rf"^{yy}[ \d]\d\s")
    half_events = []
    for line in text.splitlines():
        if not line_re.match(line) or line.startswith(str(year)):
            continue
        month = int(line[2:4])
        for k in range(4):
            blk = line[4 + 19 * k: 4 + 19 * (k + 1)]
            if not blk.strip():
                continue
            m = _IMCCE_BLOCK_RE.match(blk)
            if not m:
                print(f"[WARN] IMCCE: unparsed block {blk!r}", file=sys.stderr)
                continue
            day_s, hh_s, mm_s, sat_roman, code, phase = m.groups()
            ev_half = EVENT_TYPE_MAP.get(f"{code} {phase}")
            sat = SAT_NAME.get(sat_roman)
            if not ev_half or not sat:
                continue
            try:
                utc = (datetime(year, month, 1, tzinfo=timezone.utc)
                       + timedelta(days=int(day_s) - 1, hours=int(hh_s), minutes=int(mm_s)))
            except ValueError:
                continue
            if start <= utc < end:
                half_events.append({"satellite": sat, "event_half": ev_half, "utc": utc})
    return half_events


def _load_imcce_year(year: int):
    """Live fetch of one year's file; fall back to the committed cache copy."""
    url = IMCCE_PHEN_URL_TMPL.format(year=year)
    raw = fetch_url(url)
    if raw is not None and len(raw) > 5000:
        print(f"[INFO] Live IMCCE fetch for {year} ({len(raw)} bytes)")
        return raw.decode("utf-8", errors="replace"), "live"
    cache = IMCCE_CACHE_DIR / f"ftp_jupiter_Events_UT_{year}.txt"
    if cache.exists():
        print(f"[INFO] Using cached IMCCE file {cache}")
        return cache.read_text(encoding="utf-8", errors="replace"), "cache"
    print(f"[WARN] IMCCE file unavailable for {year} (tried {url} and {cache})", file=sys.stderr)
    return None, None


def fetch_imcce_events(start: datetime, end: datetime):
    """
    Download (or read from cache) and parse IMCCE's per-year event file(s),
    one per calendar year touched by [start, end), and merge them.

    Returns a list of half-events (each one start or end boundary), or None if
    no year's file could be loaded or nothing fell in the window.
    """
    # end is exclusive, so the last real moment in-window is (end - 1 second)
    years = sorted({start.year, (end - timedelta(seconds=1)).year})
    half_events: list[dict] = []
    any_loaded = False
    for year in years:
        text, _how = _load_imcce_year(year)
        if text is None:
            continue
        any_loaded = True
        half_events.extend(parse_imcce_events_text(text, year, start, end))
    # A file's "day 0" rows repeat the previous year's last day; drop duplicates
    # when a window spans New Year and both files are loaded.
    seen = set()
    unique = []
    for ev in half_events:
        key = (ev["satellite"], ev["event_half"], ev["utc"])
        if key not in seen:
            seen.add(key)
            unique.append(ev)
    half_events = unique
    if not any_loaded:
        return None
    if not half_events:
        print("[WARN] IMCCE file(s) loaded but yielded 0 events in window", file=sys.stderr)
        return None
    return half_events


def pair_imcce_half_events(half_events: list):
    """
    Pair start/end half-events into complete event records.
    Strategy: match nearest end to each start within 6 hours, same satellite and base type.
    """
    events: list[dict] = []
    used = set()

    # Strip _start or _end suffix to get base type
    # e.g. 'shadow_transit_start' → 'shadow_transit', 'eclipse_start' → 'eclipse'
    def base_type(h):
        if h.endswith("_start"):
            return h[:-6]
        if h.endswith("_end"):
            return h[:-4]
        return h

    # Sort by time first so pairing is stable across merged multi-year fetches
    half_events = sorted(half_events, key=lambda e: e["utc"])

    for i, start_ev in enumerate(half_events):
        if i in used:
            continue
        if not start_ev["event_half"].endswith("_start"):
            continue

        btype = base_type(start_ev["event_half"])
        best_j = None
        best_gap = timedelta(hours=6)

        for j, end_ev in enumerate(half_events):
            if j in used or j == i:
                continue
            if not end_ev["event_half"].endswith("_end"):
                continue
            if base_type(end_ev["event_half"]) != btype:
                continue
            if end_ev["satellite"] != start_ev["satellite"]:
                continue
            gap = end_ev["utc"] - start_ev["utc"]
            if timedelta(0) < gap < best_gap:
                best_gap = gap
                best_j = j

        if best_j is not None:
            end_ev = half_events[best_j]
            used.add(i)
            used.add(best_j)
            dur_min = round(best_gap.total_seconds() / 60)
            events.append({
                "type":       btype,
                "satellite":  start_ev["satellite"],
                "start_utc":  start_ev["utc"].strftime("%Y-%m-%dT%H:%M:%SZ"),
                "end_utc":    end_ev["utc"].strftime("%Y-%m-%dT%H:%M:%SZ"),
                "duration_min": dur_min,
            })
        else:
            # Unpaired start (e.g. occultation that ends outside the window) — skip
            # rather than show a confusing row with — end time and no duration
            used.add(i)

    events.sort(key=lambda e: e["start_utc"])
    return events


# ── Project Pluto fallback parser ─────────────────────────────────────────────

def _looks_like_populated_pluto_page(raw: bytes) -> bool:
    """
    Sanity check that a fetch actually returned a real, populated events
    page rather than something that came back HTTP 200 but empty, blocked,
    or otherwise not what we expect (which is exactly what happened when
    this was fetched live from inside GitHub Actions -- no fetch error, just
    zero parseable events). A real page has hundreds of event lines; require
    a reasonable minimum before trusting it.
    """
    if not raw or len(raw) < 5000:
        return False
    text = raw.decode("utf-8", errors="replace")
    hits = len(re.findall(r"\b(Ecl|Occ|Tra|Sha)\b", text))
    return hits > 20


def load_pluto_html():
    """
    Return the raw bytes of jevent.htm. Tries a live fetch first (with a
    normal browser User-Agent); if that fails outright, or "succeeds" but
    doesn't look like a real populated page, falls back automatically to a
    cached, git-committed copy (PLUTO_CACHE_PATH). See the config comment
    above for the full story on why both paths exist. Returns None only if
    neither source works.
    """
    raw = fetch_url(PLUTO_URL, user_agent=PLUTO_USER_AGENT)
    if raw is not None and _looks_like_populated_pluto_page(raw):
        print(f"[INFO] Live Pluto fetch looks valid ({len(raw)} bytes)")
        return raw

    if raw is not None:
        print(f"[WARN] Live Pluto fetch returned {len(raw)} bytes but doesn't look like a "
              f"populated events page — falling back to cache", file=sys.stderr)

    if PLUTO_CACHE_PATH.exists():
        try:
            raw = PLUTO_CACHE_PATH.read_bytes()
            age_days = (datetime.now(timezone.utc).timestamp() - PLUTO_CACHE_PATH.stat().st_mtime) / 86400
            print(f"[INFO] Using cached Pluto file: {PLUTO_CACHE_PATH} "
                  f"({len(raw)} bytes, {age_days:.1f} days old)")
            if age_days > 30:
                print(f"[WARN] Pluto cache is {age_days:.0f} days old — consider refreshing it "
                      f"(run scripts/fetch_pluto_cache.sh)", file=sys.stderr)
            return raw
        except OSError as exc:
            print(f"[WARN] Could not read Pluto cache at {PLUTO_CACHE_PATH}: {exc}", file=sys.stderr)

    print("[ERROR] No valid live fetch and no usable cache file — giving up on Pluto", file=sys.stderr)
    return None


def fetch_pluto_events(start: datetime, end: datetime):
    """
    Parse Project Pluto's jevent.htm (see load_pluto_html() for where the
    bytes actually come from).
    Format:  "<SAT_ROMAN> <CODE> <phase>: <YYYY> <Mon> <DD> <HH:MM>"
    e.g.:    "II Sha start: 2026 Jan 01 02:01"
    """
    raw = load_pluto_html()
    if raw is None:
        return None

    text = raw.decode("utf-8", errors="replace")

    pattern = re.compile(
        r"^(I{1,3}V?|IV)\s+(Ecl|Occ|Tra|Sha)\s+(start|end)\s*:\s*"
        r"(\d{4})\s+(\w{3})\s+(\d{1,2})\s+(\d{2}:\d{2})",
        re.MULTILINE
    )

    half_events: list[dict] = []
    for m in pattern.finditer(text):
        sat_roman, code, phase, yr, mon, day, hm = m.groups()
        sat = PLUTO_SAT_MAP.get(sat_roman)
        btype = PLUTO_TYPE_MAP.get(code)
        if not sat or not btype:
            continue
        try:
            utc = datetime.strptime(f"{yr} {mon} {day} {hm}", "%Y %b %d %H:%M")
            utc = utc.replace(tzinfo=timezone.utc)
        except ValueError:
            continue
        if start <= utc < end:
            half_events.append({
                "satellite":  sat,
                "event_half": f"{btype}_{phase}",
                "utc":        utc,
            })

    if not half_events:
        return None

    # Reuse IMCCE pairing logic
    return pair_imcce_half_events(half_events)


# ── Outage fallback ───────────────────────────────────────────────────────────

PUBLISHED_URL = os.environ.get("PUBLISHED_GALILEAN_URL",
                               "https://nbasastro.org/data/galilean-events.json")
PUBLISHED_MAX_AGE_DAYS = 10   # the file covers 15 days


def keep_published_data(reason: str) -> bool:
    """
    Write the live site's own copy to OUTPUT_PATH if it is recent enough to
    still cover the coming days. Returns False (writing nothing) if it is not
    usable, so the caller carries on with what it has.
    """
    try:
        raw = fetch_url(PUBLISHED_URL)
        published = json.loads(raw)
        made = datetime.strptime(published["generated_utc"], "%Y-%m-%dT%H:%M:%SZ")
        age = datetime.now(timezone.utc) - made.replace(tzinfo=timezone.utc)
        usable = age < timedelta(days=PUBLISHED_MAX_AGE_DAYS) and bool(published["events"])
    except Exception as exc:
        print(f"[WARN] No usable published copy: {exc}", file=sys.stderr)
        usable = False
    if usable:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(json.dumps(published, indent=2, ensure_ascii=False))
        print(f"::warning title=Jupiter moon events not updated::{reason} "
              f"Keeping the live site's copy from {published['generated_utc']}.")
        return True
    print(f"::warning title=Jupiter moon events incomplete::{reason} "
          "The live site's copy was not usable either.")
    return False


# ── CLI ───────────────────────────────────────────────────────────────────────

def _parse_cli_date(value: str) -> datetime:
    """argparse type= callback: parse a YYYY-MM-DD string as a UTC midnight datetime."""
    try:
        return datetime.strptime(value, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"'{value}' is not a valid date — expected YYYY-MM-DD, e.g. 2026-12-01"
        )


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fetch_galilean_events.py",
        description="Fetch Jupiter Galilean satellite phenomena (Ticket #22) and write "
                     "the galilean-events.json dashboard data file.",
        epilog=(
            "With no options, this runs the normal nightly job: "
            f"today .. today+{WINDOW_DAYS}d, with the Jupiter-visibility filter applied. "
            "The two options below can be combined, e.g. "
            "--no-filter --date-range 2026-12-01 2026-12-15."
        ),
    )
    parser.add_argument(
        "--no-filter",
        action="store_true",
        help="Skip the Jupiter-above-horizon-at-night visibility filter. Every raw event "
             "from the source (Project Pluto, or IMCCE if enabled) is written out as-is. "
             "Use this to confirm the fetch/parse stage works independently of the filter "
             "(e.g. to check whether 'raw events' is really 0, or the filter is dropping them).",
    )
    parser.add_argument(
        "--date-range",
        nargs=2,
        metavar=("START", "END"),
        type=_parse_cli_date,
        help="Override the default 'today .. today+WINDOW_DAYS' window with an explicit "
             "range in YYYY-MM-DD format, e.g. --date-range 2026-12-01 2026-12-15. "
             "END is exclusive, same convention as the default window. Useful for probing "
             "a future date range to see whether events start appearing.",
    )
    return parser


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    args = build_arg_parser().parse_args()

    if args.date_range:
        start, end = args.date_range
        if end <= start:
            print("[ERROR] --date-range END must be after START", file=sys.stderr)
            sys.exit(1)
        window_days = (end - start).days
        if window_days + 1 > RTS_MAX_NBD:
            print(f"[ERROR] --date-range spans {window_days} days; Miriade RTS allows at "
                  f"most {RTS_MAX_NBD - 1} days per request "
                  f"(see https://ssp.imcce.fr/webservices/miriade/api/rts)", file=sys.stderr)
            sys.exit(1)
        range_note = "  [explicit --date-range]"
    else:
        start, end = date_window()
        window_days = WINDOW_DAYS
        range_note = ""

    print(f"[INFO] Window: {start.date()} → {end.date()} ({window_days}d){range_note}")
    print(f"[INFO] Observer: lat={OBSERVER_LAT}, lon={OBSERVER_LON}")
    if args.no_filter:
        print("[INFO] --no-filter set: visibility filter will be skipped")

    # 1. Fetch Jupiter visibility windows.
    #    Fetched even with --no-filter -- it's one extra API call, but it means
    #    a --no-filter run still tells you whether Miriade itself is failing,
    #    for comparison against a normal run.
    print("[INFO] Fetching Jupiter rise/set via Miriade RTS …")
    windows = fetch_jupiter_windows(start, window_days + 1)
    print(f"[INFO] Got visibility data for {len(windows)} days")

    # 2. Fetch event data
    #
    # IMCCE is parked, not deleted: as of 2026-07, the file IMCCE actually
    # publishes at this path is a dense fixed-width, four-column-per-line
    # layout that has never matched the delimited format _parse_imcce_line()
    # expects (confirmed against a real downloaded 2027 file) -- so this
    # branch has been silently failing and falling through to Project Pluto
    # every night since the feature was built. Project Pluto covers the same
    # four phenomena and has been reliably correct this whole time, so it's
    # now the default. Set USE_IMCCE=true once someone reverse-engineers the
    # real column format in fetch_imcce_events() / _parse_imcce_line().
    if USE_IMCCE:
        print("[INFO] Trying IMCCE phenjupiter data file(s) …")
        half_events = fetch_imcce_events(start, end)
        source = "IMCCE-phenjupiter"

        if half_events is None:
            print("[WARN] IMCCE unavailable; falling back to Project Pluto …")
            events = fetch_pluto_events(start, end)
            source = "Project-Pluto"
            if events is None:
                print("[ERROR] Both sources failed — writing empty JSON", file=sys.stderr)
                events = []
        else:
            events = pair_imcce_half_events(half_events)
    else:
        print("[INFO] IMCCE parser disabled (USE_IMCCE=false) — using Project Pluto")
        events = fetch_pluto_events(start, end)
        source = "Project-Pluto"
        if events is None:
            print("[ERROR] Project Pluto fetch failed — writing empty JSON", file=sys.stderr)
            events = []

    print(f"[INFO] Raw events before filter: {len(events)}")

    # Without rise/set data the filter lets everything through, including events
    # with Jupiter below the horizon, so a recent published copy is better.
    if not args.no_filter and not args.date_range:
        problem = None
        if not events:
            problem = "No events could be read from IMCCE or Project Pluto."
        elif not windows:
            problem = "Jupiter rise/set times were unavailable from Miriade."
        if problem and keep_published_data(problem):
            return

    # 3. Apply Jupiter visibility filter (unless --no-filter)
    if args.no_filter:
        visible_events = events
        print(f"[INFO] Visibility filter skipped (--no-filter) — keeping all {len(visible_events)} raw events")
    else:
        visible_events = []
        for ev in events:
            try:
                ev_utc = datetime.fromisoformat(ev["start_utc"].replace("Z", "+00:00"))
            except (ValueError, TypeError):
                visible_events.append(ev)
                continue
            try:
                ev_end_utc = datetime.fromisoformat(ev["end_utc"].replace("Z", "+00:00")) if ev.get("end_utc") else None
            except (ValueError, TypeError):
                ev_end_utc = None
            if event_visible(ev_utc, ev_end_utc, windows):
                visible_events.append(ev)

        print(f"[INFO] Events after visibility filter: {len(visible_events)}")

    # 4. Annotate with display label
    for ev in visible_events:
        ev["type_label"] = DISPLAY_LABELS.get(ev["type"], ev["type"].replace("_", " ").title())

    # 5. Write JSON
    output = {
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": source,
        "observer": {
            "lat": OBSERVER_LAT,
            "lon": OBSERVER_LON,
            "note": "Times accurate to ~5 min for observers within ~60 miles of this coordinate",
        },
        "window_days": window_days,
        "filter_applied": not args.no_filter,
        "event_count": len(visible_events),
        "events": visible_events,
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(output, indent=2, ensure_ascii=False))
    print(f"[INFO] Wrote {len(visible_events)} events → {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
