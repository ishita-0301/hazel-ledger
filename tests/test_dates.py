from datetime import date

from tasker.dates import parse_due, is_today, humanize

TODAY = date(2025, 6, 15)


def test_parse_keywords():
    assert parse_due("today", TODAY) == TODAY
    assert parse_due("tomorrow", TODAY) == date(2025, 6, 16)
    assert parse_due("in 3 days", TODAY) == date(2025, 6, 18)


def test_parse_iso():
    assert parse_due("2025-12-31", TODAY) == date(2025, 12, 31)


def test_humanize():
    assert humanize(TODAY, TODAY) == "today"
    assert humanize(date(2025, 6, 16), TODAY) == "tomorrow"
    assert "ago" in humanize(date(2025, 6, 10), TODAY)


def test_is_today():
    assert is_today(TODAY, TODAY)
