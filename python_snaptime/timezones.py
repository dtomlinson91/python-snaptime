"""Module for using any `tzinfo` with pendulum."""

from __future__ import annotations

from datetime import datetime, timedelta, tzinfo
from typing import TypeVar, cast

import pendulum

_DateTimeT = TypeVar("_DateTimeT", bound=datetime)


class _TzinfoAdapter(pendulum.FixedTimezone):
    """A pendulum timezone that gets each UTC offset from another `tzinfo`."""

    def __init__(self, tz: tzinfo) -> None:
        super().__init__(0)
        self._tz = tz

    def _attach(self, dt: datetime) -> datetime:
        # pendulum.DateTime.replace() does not accept every tzinfo
        return datetime(
            dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second, dt.microsecond, tzinfo=self._tz, fold=dt.fold
        )

    def utcoffset(self, dt: datetime | None) -> timedelta:
        offset = None if dt is None else self._attach(dt).utcoffset()
        return timedelta(0) if offset is None else offset

    def fromutc(self, dt: datetime) -> datetime:
        return self._tz.fromutc(self._attach(dt)).replace(tzinfo=self)

    def convert(self, dt: _DateTimeT, *args: bool, **kwargs: bool) -> _DateTimeT:
        # FixedTimezone.convert() does not move a local time that the clocks skip
        return pendulum.Timezone.convert(cast("pendulum.Timezone", self), dt, *args, **kwargs)


def to_pendulum(dtm: datetime) -> pendulum.DateTime:
    """Convert a datetime to a pendulum.DateTime that follows the clock changes of its `tzinfo`.

    Args:
        dtm (datetime): The datetime to convert, with any `tzinfo` or with none.

    Returns:
        pendulum.DateTime: The same local time. A datetime without a UTC offset gets the timezone UTC.
    """
    tz = dtm.tzinfo
    if tz is None or dtm.utcoffset() is None or isinstance(tz, (pendulum.Timezone, pendulum.FixedTimezone)):
        return pendulum.instance(dtm)
    # a pytz timezone has one fixed utc offset until its localize() or normalize() runs
    if hasattr(tz, "localize") and getattr(tz, "zone", None) is not None:
        return pendulum.instance(dtm)
    return pendulum.instance(dtm.replace(tzinfo=_TzinfoAdapter(tz)))
