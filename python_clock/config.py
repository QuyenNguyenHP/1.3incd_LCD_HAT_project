"""Cấu hình giao diện và phần cứng của ứng dụng đồng hồ."""

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = Path(__file__).resolve().parent / "assets"
DRIVER_DIR = PROJECT_DIR / "1.3inch_LCD_HAT_code" / "python"

SCREEN_WIDTH = 240
SCREEN_HEIGHT = 240
BACKGROUND_COLOR = "#080B12"
TIME_COLOR = "#F8FAFC"
DATE_COLOR = "#8FA3BF"
ACCENT_COLOR = "#38BDF8"

TIME_FONT_SIZE = 48
DATE_FONT_SIZE = 18
HINT_FONT_SIZE = 14
BACKLIGHT_PERCENT = 70
USE_24_HOUR = True

# Có thể chép font .ttf riêng vào python_clock/assets/fonts/.
TIME_FONT = ASSETS_DIR / "fonts" / "DejaVuSans-Bold.ttf"
TEXT_FONT = ASSETS_DIR / "fonts" / "DejaVuSans.ttf"
SYSTEM_TIME_FONT = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
SYSTEM_TEXT_FONT = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")

REFRESH_INTERVAL = 0.10
BUTTON_DEBOUNCE_SECONDS = 0.08
