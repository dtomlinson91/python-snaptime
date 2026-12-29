"""Module to handle the snaptime cases."""

import pendulum

from python_snaptime.models import Action, Snaptime, Unit, Weekday


def _localize(local: pendulum.DateTime, dtm: pendulum.DateTime, fold: int) -> pendulum.DateTime:
    parts = (local.year, local.month, local.day, local.hour, local.minute, local.second, local.microsecond)
    result = dtm.create(*parts, tz=dtm.tz, fold=fold)
    if result.naive() != local:
        # pendulum moves a local time that does not exist forward with fold=1 and back with fold=0
        result = dtm.create(*parts, tz=dtm.tz, fold=1)
    return result


def _handle_snap_cases(
    snap: Snaptime, dtm: pendulum.DateTime, week_start: Weekday = Weekday.MONDAY
) -> pendulum.DateTime:
    if snap.time_int is not None and snap.unit not in (Unit.SECOND, Unit.MINUTE, Unit.HOUR):
        msg = "Time integer is allowed for SNAP action only with seconds, minutes or hours."
        raise ValueError(msg)
    multiple = 1 if snap.time_int is None else snap.time_int
    local = dtm.naive()
    if snap.unit == Unit.SECOND:
        local = local.start_of("second")
        local = local.set(second=local.second - local.second % multiple)
    elif snap.unit == Unit.MINUTE:
        local = local.start_of("minute")
        local = local.set(minute=local.minute - local.minute % multiple)
    elif snap.unit == Unit.HOUR:
        local = local.start_of("hour")
        local = local.set(hour=local.hour - local.hour % multiple)
    elif snap.unit == Unit.DAY:
        local = local.start_of("day")
    elif snap.unit == Unit.WEEK:
        first_day = week_start if snap.weekday is None else snap.weekday
        local = local.subtract(days=(local.weekday() - first_day) % 7).start_of("day")
    elif snap.unit == Unit.MONTH:
        local = local.start_of("month")
    elif snap.unit == Unit.QUARTER:
        month = (((local.month - 1) // 3) * 3) + 1
        local = local.set(month=month, day=1, hour=0, minute=0, second=0, microsecond=0)
    elif snap.unit == Unit.YEAR:
        local = local.start_of("year")
    # a period longer than an hour can contain its first local time twice, and starts at the earlier one
    is_within_hour = snap.unit in (Unit.SECOND, Unit.MINUTE) or (snap.unit == Unit.HOUR and multiple == 1)
    return _localize(local, dtm, fold=dtm.fold if is_within_hour else 0)


def _handle_addition_cases(snap: Snaptime, dtm: pendulum.DateTime) -> pendulum.DateTime:
    if snap.time_int is None:
        msg = "Time integer is required for ADD action."
        raise ValueError(msg)
    if snap.unit == Unit.MICROSECOND:
        dtm = dtm.add(microseconds=snap.time_int)
    elif snap.unit == Unit.MILLISECOND:
        dtm = dtm.add(microseconds=snap.time_int * 1000)
    elif snap.unit == Unit.SECOND:
        dtm = dtm.add(seconds=snap.time_int)
    elif snap.unit == Unit.MINUTE:
        dtm = dtm.add(minutes=snap.time_int)
    elif snap.unit == Unit.HOUR:
        dtm = dtm.add(hours=snap.time_int)
    elif snap.unit == Unit.DAY:
        dtm = dtm.add(days=snap.time_int)
    elif snap.unit == Unit.WEEK:
        dtm = dtm.add(weeks=snap.time_int)
    elif snap.unit == Unit.MONTH:
        dtm = dtm.add(months=snap.time_int)
    elif snap.unit == Unit.QUARTER:
        dtm = dtm.add(months=snap.time_int * 3)
    elif snap.unit == Unit.YEAR:
        dtm = dtm.add(years=snap.time_int)
    return dtm


def _handle_subtraction_cases(snap: Snaptime, dtm: pendulum.DateTime) -> pendulum.DateTime:
    if snap.time_int is None:
        msg = "Time integer is required for SUB action."
        raise ValueError(msg)
    if snap.unit == Unit.MICROSECOND:
        dtm = dtm.subtract(microseconds=snap.time_int)
    elif snap.unit == Unit.MILLISECOND:
        dtm = dtm.subtract(microseconds=snap.time_int * 1000)
    elif snap.unit == Unit.SECOND:
        dtm = dtm.subtract(seconds=snap.time_int)
    elif snap.unit == Unit.MINUTE:
        dtm = dtm.subtract(minutes=snap.time_int)
    elif snap.unit == Unit.HOUR:
        dtm = dtm.subtract(hours=snap.time_int)
    elif snap.unit == Unit.DAY:
        dtm = dtm.subtract(days=snap.time_int)
    elif snap.unit == Unit.WEEK:
        dtm = dtm.subtract(weeks=snap.time_int)
    elif snap.unit == Unit.MONTH:
        dtm = dtm.subtract(months=snap.time_int)
    elif snap.unit == Unit.QUARTER:
        dtm = dtm.subtract(months=snap.time_int * 3)
    elif snap.unit == Unit.YEAR:
        dtm = dtm.subtract(years=snap.time_int)
    return dtm


def _handle_delta_cases(snap: Snaptime, dtm: pendulum.DateTime) -> pendulum.DateTime:
    if snap.action == Action.ADD:
        dtm = _handle_addition_cases(snap, dtm)
    elif snap.action == Action.SUB:
        dtm = _handle_subtraction_cases(snap, dtm)
    return dtm


def handle_timesnapping(
    snap: Snaptime, dtm: pendulum.DateTime, *, week_start: Weekday = Weekday.MONDAY
) -> pendulum.DateTime:
    """Handle different time snapping cases using the snaptime action.

    Args:
        snap (Snaptime): An instance of `Snaptime` containing the time snapping to be performed.
        dtm (pendulum.DateTime): The datetime object to apply to the time snapping.
        week_start (Weekday): The first day of the week for `@w`. The default is Monday.

    Returns:
        pendulum.DateTime: The resulting datetime object after applying the time snapping.
    """
    if snap.action == Action.SNAP:
        dtm = _handle_snap_cases(snap, dtm, week_start)
    if snap.action in (Action.ADD, Action.SUB):
        dtm = _handle_delta_cases(snap, dtm)
    return dtm
