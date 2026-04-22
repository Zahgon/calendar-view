from typing import Union

from calendar_view.config import style
from calendar_view.core.config import CalendarConfig
from calendar_view.core.time_utils import *


class EventStyle(object):
    """
    Defined the style of the painted event.
    """
    def __init__(self, event_border: Tuple[int, int, int, int] = None, event_fill: Tuple[int, int, int, int] = None) -> None:
        """
        :param event_border: the color of the border as a tuple (r, g, b, a)
            Example: (120, 180, 120, 240) - green
        :param event_fill: the color of the background as a tuple (r, g, b, a)
            Example: (196, 234, 188, 180) - light green
        """
        self.event_border = event_border if event_border else style.event_border_default
        self.event_fill = event_fill if event_fill else style.event_fill_default

    def __repr__(self) -> str:
        return f'EventStyle[event_border: {self.event_border}, event_fill: {self.event_fill}]'

    def __eq__(self, other) -> bool:
        return isinstance(other, EventStyle) \
               and self.event_border == other.event_border \
               and self.event_fill == other.event_fill


class EventStyles(object):
    """
    Predefined colors
    """
    GREEN = EventStyle(event_border=(120, 180, 120, 240), event_fill=(196, 234, 188, 180))
    RED = EventStyle(event_border=(220, 50, 50, 240), event_fill=(220, 50, 50, 180))
    BLUE = EventStyle(event_border=(100, 100, 220, 240), event_fill=(150, 150, 234, 180))
    GRAY = EventStyle(event_border=(110, 110, 110, 240), event_fill=(200, 200, 200, 190))


class Event(object):
    def __init__(self, title: str = None, notes: str = None, day_of_week: int = None,
                 day: Union[date, datetime, str] = None, start: Union[datetime, time, str] = None,
                 end: Union[datetime, time, str] = None, style: EventStyle = None) -> None:
        if day_of_week and not (0 <= day_of_week <= 6):
            raise ValueError("'day_of_week' has to be in the interval [0, 6]. Current value is: {}".format(day_of_week))
        if not start:
            raise ValueError("'start' argument is required")
        if not end:
            raise ValueError("'end' argument is required")

        self.title: Optional[str] = title
        self.notes: Optional[str] = notes
        self.style: EventStyle = style if style else EventStyle()

        # parse date of the event
        self.__start_date: date = self.__parse_start_date(day_of_week, day, start)
        self.__end_date: date = self.__parse_end_date(day_of_week, day, end)
        if self.__end_date is None:
            self.__end_date: date = self.__start_date
        self.__day_of_week: Optional[int] = None
        if day_of_week is not None:
            self.__day_of_week = day_of_week

        # parse the time of the start and end of the event
        self.__start_time: time = Event.__parse_time(start)
        self.__end_time: time = Event.__parse_time(end)

        self.cascade_total: int = 1
        self.cascade_index: int = 1
        self.cascade_group: int = 0
        # run additional validation
        self.__validate()

    @staticmethod
    def __parse_start_date(day_of_week: Optional[int],
                           day: Union[date, datetime, str],
                           start: Optional[Union[datetime, time, str]]) -> Optional[date]:
        pass

    @staticmethod
    def __parse_end_date(day_of_week: Optional[int],
                         day: Optional[Union[date, datetime, str]],
                         end: Optional[Union[datetime, time, str]]) -> Optional[date]:
        pass

    @staticmethod
    def __parse_date(day_of_week: Optional[int],
                     day: Optional[Union[date, datetime, str]],
                     time_entry: Optional[Union[datetime, time, str]]) -> Optional[date]:
        pass

    @staticmethod
    def __parse_time(time_entry: Union[datetime, time, str]) -> Optional[time]:
        pass

    def __validate(self):
        pass

    def get_start_date(self, config: CalendarConfig) -> date:
        pass

    def get_end_date(self, config: CalendarConfig) -> date:
        pass

    def __get_date_by_day_of_week(self, config: CalendarConfig) -> date:
        """
        Returns the date of the event in the configured interval.
        """
        pass

    def get_duration_seconds(self, config: CalendarConfig) -> float:
        pass

    @property
    def start_time(self) -> time:
        pass

    @property
    def end_time(self) -> time:
        pass

    def __repr__(self) -> str:
        return f'Event[title: {self.title}, notes: {self.notes}, style: {self.style}, ' \
               f'day_of_week: {self.__day_of_week}, start_date: {self.__start_date}, end_date: {self.__end_date}, ' \
               f'start_time: {self.start_time}, end_time: {self.end_time},' \
               f'cascade_group: {self.cascade_group}, cascade_total: {self.cascade_total}, ' \
               f'cascade_index: {self.cascade_index}]'

    def __eq__(self, other) -> bool:
        return isinstance(other, Event) \
               and self.title == other.title \
               and self.notes == other.notes \
               and self.style == other.style \
               and self.__day_of_week == other.__day_of_week \
               and self.__start_date == other.__start_date \
               and self.__end_date == other.__end_date \
               and self.start_time == other.start_time \
               and self.end_time == other.end_time \
               and self.cascade_group == other.cascade_group \
               and self.cascade_total == other.cascade_total \
               and self.cascade_index == other.cascade_index
