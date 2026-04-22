import logging
from datetime import time

from calendar_view.core.config import CalendarConfig
from calendar_view.core.event import Event


logger = logging.getLogger(__name__)


class InputData(object):
    def __init__(self, config: CalendarConfig, events: list):
        self.config = config
        self.events = events


def validate_config(config: CalendarConfig):
    pass


def validate_event(event: Event, config: CalendarConfig):
    pass


def validate_events(events: list, config: CalendarConfig):
    pass


def validate_data(data: InputData):
    pass
