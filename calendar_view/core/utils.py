from typing import Union, List, Tuple

from PIL import ImageFont, ImageDraw, Image


class StringUtils:
    @staticmethod
    def is_blank(value: str) -> bool:
        pass

    @staticmethod
    def is_not_blank(value: str) -> bool:
        pass

    @staticmethod
    def strip_lines(input_lines: List[str], strip_lines: bool) -> List[str]:
        pass

    @staticmethod
    def count_max_text_width(text: Union[str, List[str]], left_strip_lines: bool = False) -> int:
        pass

    @staticmethod
    def strip(text: str, left_strip: bool, right_strip: bool) -> str:
        pass


class FontUtils:
    @staticmethod
    def get_text_size(font: ImageFont, text: str) -> Tuple[int, int]:
        pass

    @staticmethod
    def get_multiline_text_size(font: ImageFont, text: str) -> Tuple[int, int]:
        pass
