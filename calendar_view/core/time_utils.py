import logging
import re
from datetime import time, date, timedelta, datetime
from typing import Tuple, Optional

from calendar_view.config import i18n
from calendar_view.core.utils import StringUtils

logger = logging.getLogger(__name__)

MAX_DAYS_RANGE_ALLOWED = 15
ZERO_TIME = time(0, 0)
TIME_REGEX = re.compile(r'^([0-9]{1,2})(:([0-9]{2}))?$')


class LocalizedWeekdayParser:
    warning_logged: bool = False

    @staticmethod
    def _localized_weekday_dict(lang: str) -> dict[str, int]:
        """
        Returns a mapping of lowercase localised weekday abbreviations to weekday indices [0..6]
        for the given language.
        """
        pass

    @staticmethod
    def _try_convert_weekday_to_date(value: str, lang: str) -> Optional[date]:
        pass

    @staticmethod
    def _fallback_parse_localized_weekday(value: str) -> Optional[date]:
        pass

    @staticmethod
    def convert_weekday_to_date(value: str, lang: Optional[str]) -> Optional[date]:
        """
        If 'value' matches a weekday language-specific token,
        return the corresponding current week date, else None.

        The fallback logic if the language is not configured. This may happen when the event is create
        as a separate object outside the calendar object and the weekday names are used.
        For example,
        ```
        config = CalendarConfig(..)
        events = [
          Event(day='Tu', start='11:00', end='12:30', title='Test title'),
          ..
        ]
        calendar = Calendar.build(config)
        calendar.add_events(events)
        calendar.save("yoga_class.png")
        ```
        """
        pass

    @staticmethod
    def is_weekday_token(value: str, lang: str) -> bool:
        pass


def parse_time(value: str) -> Optional[time]:
    """
    Parses time value. Can be used format: 'hh:mm' or 'hh'
    """
    pass


def is_valid_time(value: str) -> bool:
    pass


def parse_time_interval(interval: str) -> Optional[Tuple[time, time]]:
    """
    Important: If both start and end date is 00:00 or 24:00, the interval will be the full day 924 hours)
    """
    pass


def week_day_for_date(d, weekday: int) -> date:
    pass


def current_week_day(weekday: int) -> date:
    pass


def parse_date(value: str, lang: Optional[str]) -> Optional[date]:
    """
    Allowed formats:
    'YYYY-mm-dd'
    'YYYY.mm.dd'
    'dd.mm.YYYY'
    'dd.mm.YY'
    'dd.mm' - current year

    Both '-', '.' and '/' can be used as delimiter.

    Allowed year range: [1900, 2100]
    Specification: ISO 8601
    """
    pass


def _parse_date(parsed: list) -> date:
    pass


def parse_date_interval(dates: str, lang: str) -> Optional[Tuple[date, date]]:
    pass


def date_range(start_date: date, end_date: date):
    """
    Iterate through dates.
    """
    pass


def get_week_borders(any_time: datetime) -> Tuple[date, date]:
    """
    Returns the start end the end of the week.
    """
    pass
