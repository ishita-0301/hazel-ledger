"""Small date parsing/formatting helpers."""
from datetime import date, timedelta
from typing import Optional


def parse_due(text: str, today: Optional[date] = None) -> date:
    """Parse 'today', 'tomorrow', 'in N days', or an ISO date."""
    today = today or date.today()
    text = text.strip().lower()
    if text == "today":
        return today
    if text == "tomorrow":
        return today + timedelta(days=1)
    if text.startswith("in ") and text.endswith(" days"):
        return today + timedelta(days=int(text[3:-5]))
    return date.fromisoformat(text)


def is_today(d: date, today: Optional[date] = None) -> bool:
    return d == (today or date.today())


def humanize(d: date, today: Optional[date] = None) -> str:
    delta = (d - (today or date.today())).days
    if delta == 0:
        return "today"
    if delta == 1:
        return "tomorrow"
    if delta == -1:
        return "yesterday"
    return "in %d days" % delta if delta > 0 else "%d days ago" % -delta
