import logging
import textwrap
from collections import defaultdict
from datetime import date, time, datetime, timedelta
from typing import List, Tuple, Optional

from PIL import Image, ImageDraw
from PIL.ImageFont import FreeTypeFont

from calendar_view.config import i18n, style
from calendar_view.core import data, time_utils
from calendar_view.core.config import CalendarConfig, VerticalAlign
from calendar_view.core.event import Event
from calendar_view.core.round_rectangle import draw_rounded_rectangle
from calendar_view.core.utils import StringUtils, FontUtils


logger = logging.getLogger(__name__)

class MultilineTextMetadata(object):
    """
    The required information to draw the text (title or notes) for the event.
    """
    def __init__(self, text: Optional[str] = None, size: Tuple[int, int] = (0, 0)):
        self.text: Optional[str] = text
        self.size: Tuple[int, int] = size
        self.visible: bool = text is not None and size[0] > 0 and size[1] > 0
        # self.trimmed: bool = False

    def __repr__(self) -> str:
        return f'MultilineTextMetadata[visible: {self.visible}, size: {self.size}, text: {self.text}]'


class CalendarEvents(object):
    def __init__(self, config: CalendarConfig):
        self.config = config
        self.event_image: Image = None
        self.event_draw: ImageDraw = None
        self.full_image: Image = None
        self.events: List[Event] = []

    def draw_grid(self, size: Tuple[float, float]):
        pass

    def add_event(self, event: Event) -> None:
        """
        Skip the empty events with a duration of fewer than 0 seconds.
        Splits events, if needed, to the separate days. The event in the result list has to be for 1 day only.
        Cut the event's time out of the visible time range.
        Validate events.
        """
        pass

    def __do_add_event(self, event: Event) -> None:
        pass

    def group_cascade_events(self) -> None:
        pass

    def _draw_event(self, event: Event) -> None:
        """
        The events have already been split to the separate days. The event is for 1 day only.
        """
        pass

    def destroy(self):
        pass

    def draw_events(self) -> Image:
        pass

    def draw_legend(self) -> Image:
        pass

    def _get_event_legend_text(self, event: Event) -> str:
        pass

    def _get_day_title(self, day: date) -> str:
        pass

    def __get_event_y(self, start: time, end: time):
        pass

    @staticmethod
    def __get_event_x(day_number: int):
        pass


class EventDrawHelper:
    @staticmethod
    def count_cell_inner_size(x: Tuple[float, float], y: Tuple[float, float]) -> Tuple[int, int]:
        pass

    @staticmethod
    def count_final_text_height(title: MultilineTextMetadata, notes: MultilineTextMetadata) -> int:
        """
        Count the final height for the blocks title and notes in hte calendar event
        """
        pass

    @staticmethod
    def build_title_metadata(title: Optional[str], cell_inner_size: Tuple[int, int]) -> MultilineTextMetadata:
        """
        Try to fit the title in the event inner cell. Split the text into the multiple lines if required.
        """
        pass

    @staticmethod
    def build_notes_metadata(notes: Optional[str], notes_inner_size: Tuple[int, int]) -> MultilineTextMetadata:
        """
        Try to fit notes in the event inner cell. Split the text into the multiple lines if required.
        """
        pass

    @staticmethod
    def calculate_text_y_position_offset(vertical_align: VerticalAlign, box_height: int, text_height: int,
                                         total_text_height: int) -> int:
        """
        Calculates the offset of the text block.
        :param vertical_align: the alignment of the text block
        :param box_height: the height of the inner event cell
        :param text_height: the height of the title or notes multiline text block
        :param total_text_height: the height of the title+notes text blocks
        """
        pass

    @staticmethod
    def __build_text_metadata(text: Optional[str], box_size: Tuple[int, int], font: FreeTypeFont, strip_lines: bool) \
            -> MultilineTextMetadata:
        """
        Try to fit text in the given box. Split the text into the multiple lines if required.
        """
        pass
        # textwrap.shorten(title, width=20, placeholder=' ...')

    @staticmethod
    def __fits_the_borders(size: Tuple[int, int], border: Tuple[int, int]) -> bool:
        pass

    @staticmethod
    def __fits_the_width(size: Tuple[int, int], border: Tuple[int, int]) -> bool:
        pass
