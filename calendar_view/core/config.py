import logging
from datetime import date, timedelta
from typing import Tuple, List, Literal

from calendar_view.core import time_utils
from calendar_view.core.utils import StringUtils

VerticalAlign = Literal['top', 'center', 'bottom']

logger = logging.getLogger(__name__)


class CalendarConfig(object):
    """
    Mode will override some parameters.
    Available modes:
    'auto' - modes 'week' + 'day_hours'
    'week' - show current week
    'day_hours' - show hours range '8:00 - 22:00'
    'working_hours' - show hours range '8:00 - 19:00'
    """
    DEFAULT_DAYS: int = 7

    def __init__(self,
                 lang: str = 'en',
                 title: str = '',
                 dates: str = None,
                 days: int = None,
                 hours: str = None,
                 mode: str = None,
                 show_date: bool = True,
                 show_year: bool = False,
                 legend: bool = None,
                 title_vertical_align: VerticalAlign = 'center'):
        self.lang = lang
        self.title = title
        self.dates = dates
        self.days = days if days else CalendarConfig.DEFAULT_DAYS
        self._default_days: bool = True if days is None else False
        self.hours = hours
        self.mode = mode
        self.show_date = show_date
        self.show_year = show_year
        self.legend = legend
        self.title_vertical_align = title_vertical_align
        self._configure_mode()

    def _configure_mode(self):
        pass

    def validate(self):
        pass

    def get_date_range(self) -> Tuple[date, date]:
        """
        Returns tuple of start and end day for visualisation. For example, 'date(2019, 05, 17), date(2019, 05, 20)'
        """
        pass

    def get_hours_range(self) -> Tuple[int, int]:
        """
        Returns tuple of start and end hour for visualisation. For example, '10, 18'
        """
        pass
