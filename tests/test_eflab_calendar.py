"""EF Lab 行情日期。不访问网络。"""

from datetime import date, datetime, timezone

import pytest

from src.eflab_calendar import last_completed_session, yahoo_exclusive_end


def test_last_completed_session_waits_for_the_hong_kong_close():
    assert last_completed_session(datetime(2026, 11, 13, 16, 9)) == date(2026, 11, 12)
    assert last_completed_session(datetime(2026, 11, 13, 16, 10)) == date(2026, 11, 13)
    assert last_completed_session(datetime(2026, 11, 14, 12, 0)) == date(2026, 11, 13)
    assert last_completed_session(datetime(2026, 11, 16, 9, 0)) == date(2026, 11, 13)
    assert last_completed_session(datetime(2026, 11, 13, 8, 9, tzinfo=timezone.utc)) == date(2026, 11, 12)
    assert yahoo_exclusive_end(datetime(2026, 11, 13, 16, 10)) == date(2026, 11, 14)
    with pytest.raises(TypeError):
        last_completed_session("2026-11-13")
