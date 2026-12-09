from datetime import datetime, timezone

from khazri.collect import current_slot


def test_slot_just_before_six():
    t = datetime(2026, 12, 9, 5, 59, tzinfo=timezone.utc)
    assert current_slot(t) == "2026-12-09T00"