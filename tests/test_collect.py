from datetime import datetime, timezone

from khazri.collect import current_slot


def test_slot_just_before_six():
    t = datetime(2026, 12, 9, 5, 59, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T00"


def test_slot_just_after_six():
    t = datetime(2026, 12, 9, 6, 0, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T06"


def test_slot_for_eightteen():
    t = datetime(2026, 12, 9, 23, 59, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T18"