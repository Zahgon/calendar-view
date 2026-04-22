from datetime import date, timedelta
from typing import Tuple

from PIL import Image, ImageDraw

from calendar_view.config import i18n, style
from calendar_view.core.config import CalendarConfig
from calendar_view.core.utils import FontUtils


class CalendarGrid(object):
    def __init__(self, config: CalendarConfig):
        self.config = config
        self._grid_image: Image = None
        self._grid_draw: ImageDraw = None

    def get_image(self) -> Image:
        pass

    def get_size(self) -> Tuple[float, float]:
        pass

    def draw_grid(self):
        pass

    def destroy(self):
        pass

    def _get_day_title(self, day: date) -> str:
        pass

    @staticmethod
    def __get_event_x(day_number: int):
        pass
