#!/usr/bin/env python3
"""Điểm khởi chạy ứng dụng đồng hồ Pillow."""

import argparse
import signal
import sys
import time

import config
from buttons import Buttons
from clock import ClockScreen
from display import LCDDisplay


running = True


def stop(_signal_number=None, _frame=None) -> None:
    global running
    running = False


def parse_args():
    parser = argparse.ArgumentParser(description="Đồng hồ Pillow cho Waveshare 1.3-inch LCD HAT")
    parser.add_argument("--once", action="store_true", help="Vẽ một khung hình rồi thoát")
    parser.add_argument("--no-buttons", action="store_true", help="Không đọc joystick/phím")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)

    display = None
    try:
        display = LCDDisplay(config.DRIVER_DIR, config.BACKLIGHT_PERCENT)
        screen = ClockScreen(display.width, display.height)
        buttons = None if args.no_buttons else Buttons(
            display.device, config.BUTTON_DEBOUNCE_SECONDS
        )
        last_second = None

        while running:
            current_second = int(time.time())
            events = buttons.pressed() if buttons else set()
            if "key2" in events:
                screen.toggle_hour_format()
                last_second = None

            if current_second != last_second:
                display.show(screen.render())
                last_second = current_second
                if args.once:
                    break

            time.sleep(config.REFRESH_INTERVAL)
        return 0
    except Exception as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 1
    finally:
        if display is not None:
            display.close()


if __name__ == "__main__":
    raise SystemExit(main())
