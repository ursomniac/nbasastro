import requests
import os
import time
from icalendar import Calendar
import recurring_ical_events
from datetime import datetime, date, timedelta

ICS_SOURCES = [
    {
        "url": "https://calendar.google.com/calendar/ical/nbasastro%40gmail.com/public/basic.ics",
        "tag": "NBAS"
    },
    {
        "url": "https://calendar.google.com/calendar/ical/3b32e873531bab30292740da69ae860281131db1ff6ae69874f6f6924dc275af%40group.calendar.google.com/public/basic.ics",
        "tag": "LOCAL"
    }
]

CALENDAR_FILE = "assets/calendar/calendar_nbas.txt"
# Copy published with the site by the last build, used when Google is unreachable.
PUBLISHED_URL = "https://nbasastro.org/data/calendar-nbas.txt"
# The deploy workflow sets this so each build publishes that copy.
PUBLISH_PATH = os.environ.get("CALENDAR_PUBLISH_PATH")
ATTEMPTS = 3
RETRY_WAIT_S = 10


def fetch_calendar(url):
    """Download and parse one calendar, retrying. Raises if every try fails."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()
            return Calendar.from_ical(response.content)
        except Exception:
            if attempt == ATTEMPTS:
                raise
            time.sleep(RETRY_WAIT_S)


def previous_entries(tag, start_date):
    """Upcoming entries for one calendar from the newest copy we have: the
    published one, else the one in the repo."""
    text = ""
    try:
        response = requests.get(PUBLISHED_URL, timeout=20)
        response.raise_for_status()
        response.encoding = "utf-8"
        if " | " in response.text and "<html" not in response.text.lower():
            text = response.text
    except Exception as e:
        print(f"Published calendar copy unavailable: {e}")
    if not text and os.path.exists(CALENDAR_FILE):
        with open(CALENDAR_FILE, encoding="utf-8") as f:
            text = f.read()
    entries = []
    for line in text.splitlines():
        parts = line.split(" | ")
        if len(parts) >= 4 and parts[2] == tag and parts[0] >= start_date.isoformat():
            entries.append(line)
    return entries


def sync():
    start_date = date.today()
    end_date = start_date + timedelta(days=366)
    all_entries = []

    for source in ICS_SOURCES:
        try:
            calendar = fetch_calendar(source["url"])
            events = recurring_ical_events.of(calendar).between(start_date, end_date)
        except Exception as e:
            print(f"CONNECTION ERROR ({source['tag']}): {e}")
            kept = previous_entries(source["tag"], start_date)
            all_entries.extend(kept)
            print(f"::warning title={source['tag']} calendar not updated::Google Calendar "
                  f"could not be read. Keeping {len(kept)} events from the last good copy.")
            continue

        for event in events:
            dtstart = event.get('dtstart').dt
            date_str = dtstart.strftime("%Y-%m-%d")
            if isinstance(dtstart, datetime):
                time_str = dtstart.strftime("%H:%M")
            else:
                time_str = "--:--"
            summary = str(event.get('summary'))
            location = str(event.get('location', ''))
            all_entries.append(f"{date_str} | {time_str} | {source['tag']} | {summary} | {location}")

    # Sort all events by date
    all_entries.sort()

    for path in filter(None, (CALENDAR_FILE, PUBLISH_PATH)):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_entries))

    print(f"SUCCESS: Generated {len(all_entries)} upcoming events.")

if __name__ == "__main__":
    sync()
