"""Trạng thái và phần vẽ màn hình đồng hồ bằng Pillow."""

from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import config


def _font(preferred: Path, fallback: Path, size: int):
    for path in (preferred, fallback):
        if path.is_file():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


class ClockScreen:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.use_24_hour = config.USE_24_HOUR
        self.time_font = _font(config.TIME_FONT, config.SYSTEM_TIME_FONT, config.TIME_FONT_SIZE)
        self.date_font = _font(config.TEXT_FONT, config.SYSTEM_TEXT_FONT, config.DATE_FONT_SIZE)
        self.hint_font = _font(config.TEXT_FONT, config.SYSTEM_TEXT_FONT, config.HINT_FONT_SIZE)

    def toggle_hour_format(self) -> None:
        self.use_24_hour = not self.use_24_hour

    def _center_x(self, draw: ImageDraw.ImageDraw, text: str, font) -> int:
        box = draw.textbbox((0, 0), text, font=font)
        return (self.width - (box[2] - box[0])) // 2

    def render(self, now: datetime | None = None) -> Image.Image:
        now = now or datetime.now()
        image = Image.new("RGB", (self.width, self.height), config.BACKGROUND_COLOR)
        draw = ImageDraw.Draw(image)

        time_format = "%H:%M:%S" if self.use_24_hour else "%I:%M:%S"
        time_text = now.strftime(time_format)
        date_text = now.strftime("%a, %d %b %Y")
        hint_text = f"{'24H' if self.use_24_hour else '12H'}  •  KEY2"

        draw.text(
            (self._center_x(draw, time_text, self.time_font), 72),
            time_text,
            font=self.time_font,
            fill=config.TIME_COLOR,
        )
        draw.text(
            (self._center_x(draw, date_text, self.date_font), 136),
            date_text,
            font=self.date_font,
            fill=config.DATE_COLOR,
        )
        draw.text(
            (self._center_x(draw, hint_text, self.hint_font), 198),
            hint_text,
            font=self.hint_font,
            fill=config.ACCENT_COLOR,
        )
        return image
