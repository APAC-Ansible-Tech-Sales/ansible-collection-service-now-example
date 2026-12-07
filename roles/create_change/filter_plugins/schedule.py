# -*- coding: utf-8 -*-
"""Schedule helpers for ServiceNow change windows."""

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    from backports.zoneinfo import ZoneInfo  # type: ignore


_FMT = "%Y-%m-%d %H:%M:%S"
_TZ = "Pacific/Auckland"


def _parse_utc(value, fmt=_FMT):
    return datetime.strptime(value, fmt).replace(tzinfo=timezone.utc)


def _parse_local(value, tz_name=_TZ, fmt=_FMT):
    return datetime.strptime(value, fmt).replace(tzinfo=ZoneInfo(tz_name))


def sn_as_utc(local_value, tz=_TZ, fmt=_FMT):
    """Treat a naive timestamp as local wall time and emit UTC."""
    return _parse_local(local_value, tz, fmt).astimezone(timezone.utc).strftime(fmt)


def sn_as_local(utc_value, tz=_TZ, fmt=_FMT):
    """Render a UTC timestamp in the local timezone with zone abbrev."""
    return _parse_utc(utc_value, fmt).astimezone(ZoneInfo(tz)).strftime("%Y-%m-%d %H:%M:%S %Z")


def sn_add_minutes(utc_value, minutes, fmt=_FMT):
    """Advance a UTC timestamp by N minutes."""
    return (_parse_utc(utc_value, fmt) + timedelta(minutes=int(minutes))).strftime(fmt)


def sn_within_window(utc_value, start_time, end_time, days, tz=_TZ, fmt=_FMT):
    """
    True when utc_value lands on an allowed ISO weekday (1=Mon..7=Sun)
    and within [start_time, end_time] in the given timezone.
    """
    local = _parse_utc(utc_value, fmt).astimezone(ZoneInfo(tz))
    weekday = str(local.isoweekday())
    clock = local.strftime("%H:%M:%S")
    allowed = set(str(days).split())
    return weekday in allowed and start_time <= clock <= end_time


class FilterModule(object):
    def filters(self):
        return {
            "sn_as_utc": sn_as_utc,
            "sn_as_local": sn_as_local,
            "sn_add_minutes": sn_add_minutes,
            "sn_within_window": sn_within_window,
        }
