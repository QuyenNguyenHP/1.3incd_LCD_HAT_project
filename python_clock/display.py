"""Lớp bao đơn giản cho driver ST7789 của Waveshare."""

import importlib
import sys
from pathlib import Path
from types import ModuleType

from PIL import Image


def _load_waveshare_driver(driver_dir: Path) -> ModuleType:
    """Nạp driver có `import config` mà không đụng app config.py."""
    driver_path = str(driver_dir)
    app_config = sys.modules.pop("config", None)
    old_st7789 = sys.modules.pop("ST7789", None)
    sys.path.insert(0, driver_path)
    try:
        importlib.invalidate_caches()
        importlib.import_module("config")
        return importlib.import_module("ST7789")
    finally:
        sys.path.remove(driver_path)
        if app_config is not None:
            sys.modules["config"] = app_config
        else:
            sys.modules.pop("config", None)
        if old_st7789 is not None:
            sys.modules["ST7789"] = old_st7789
        else:
            sys.modules.pop("ST7789", None)


class LCDDisplay:
    def __init__(self, driver_dir: Path, backlight_percent: int = 70):
        if not driver_dir.is_dir():
            raise FileNotFoundError(f"Không tìm thấy driver Waveshare: {driver_dir}")

        st7789 = _load_waveshare_driver(driver_dir)
        self.device = st7789.ST7789()
        self.device.Init()
        self.device.bl_DutyCycle(max(0, min(100, backlight_percent)))
        self.width = self.device.width
        self.height = self.device.height

    def show(self, image: Image.Image) -> None:
        if image.size != (self.width, self.height):
            raise ValueError(f"Ảnh phải có kích thước {self.width}x{self.height}")
        self.device.ShowImage(image.convert("RGB"))

    def clear(self, color: str = "black") -> None:
        self.show(Image.new("RGB", (self.width, self.height), color))

    def close(self) -> None:
        self.clear("black")
        self.device.bl_DutyCycle(0)
        self.device.module_exit()
