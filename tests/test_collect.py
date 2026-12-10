from datetime import datetime, timezone
import pytest
import requests

from khazri.collect import current_slot
from khazri import collect


def test_slot_just_before_six():
    t = datetime(2026, 12, 9, 5, 59, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T00"


def test_slot_exactly_six():
    t = datetime(2026, 12, 9, 6, 0, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T06"


def test_slot_late_night():
    t = datetime(2026, 12, 9, 23, 59, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T18"


def test_fetch_gives_up_after_three_tries(monkeypatch):
    calls = []

    def fake_get(*args, **kwargs):
        calls.append(1)
        raise requests.exceptions.ConnectionError("no internet")

    monkeypatch.setattr(collect.requests, "get", fake_get)
    monkeypatch.setattr(collect.time, "sleep", lambda seconds: None)

    with pytest.raises(requests.exceptions.ConnectionError):
        collect.fetch("https://example.com", {})

    assert len(calls) == 3