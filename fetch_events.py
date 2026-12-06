"""Descarga el .ics (URL en env ICS_URL, o ruta local) y escribe events.json con los próximos 120 días."""
import json, os, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
import icalendar, recurring_ical_events

src = os.environ.get("ICS_URL") or sys.exit("Falta ICS_URL")
data = open(src, "rb").read() if os.path.exists(src) else urllib.request.urlopen(src, timeout=30).read()
cal = icalendar.Calendar.from_ical(data)
now = datetime.now(timezone.utc)
out = []
for e in recurring_ical_events.of(cal).between(now - timedelta(hours=3), now + timedelta(days=120)):
    start, end = e["DTSTART"].dt, e.get("DTEND")
    allday = not isinstance(start, datetime)
    iso = lambda d: d.isoformat() if d else None
    out.append({
        "title": str(e.get("SUMMARY", "(sin título)")),
        "start": iso(start), "end": iso(end.dt if end else None), "allDay": allday,
        # Solo título y fecha por defecto: la ubicación queda fuera para no exponer direcciones.
        "description": str(e.get("DESCRIPTION", "")).strip(),
        "location": str(e.get("LOCATION", "")) if os.environ.get("SHOW_LOCATION") == "1" else "",
    })
out.sort(key=lambda x: x["start"])
json.dump({"updated": now.isoformat(), "events": out}, open("events.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(out)} eventos")
