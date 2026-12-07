# -*- coding: utf-8 -*-
"""Timezone helpers for update_change work_start."""

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from datetime import datetime

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    from backports.zoneinfo import ZoneInfo  # type: ignore


_FMT = "%Y-%m-%d %H:%M:%S"
_TZ = "Pacific/Auckland"


def sn_now(_value=None, tz=_TZ, fmt=_FMT):
    """Current wall-clock time in the given timezone."""
    return datetime.now(ZoneInfo(tz)).strftime(fmt)


class FilterModule(object):
    def filters(self):
        return {
            "sn_now": sn_now,
        }
