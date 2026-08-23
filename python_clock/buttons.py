"""Đọc joystick và ba phím của LCD HAT với edge/debounce đơn giản."""

import time
from typing import Dict


class Buttons:
    def __init__(self, lcd_device, debounce_seconds: float = 0.08):
        self.device = lcd_device
        self.debounce_seconds = debounce_seconds
        self._last_state: Dict[str, bool] = {}
        self._last_event: Dict[str, float] = {}
        self._pins = {
            "up": lcd_device.GPIO_KEY_UP_PIN,
            "down": lcd_device.GPIO_KEY_DOWN_PIN,
            "left": lcd_device.GPIO_KEY_LEFT_PIN,
            "right": lcd_device.GPIO_KEY_RIGHT_PIN,
            "enter": lcd_device.GPIO_KEY_PRESS_PIN,
            "key1": lcd_device.GPIO_KEY1_PIN,
            "key2": lcd_device.GPIO_KEY2_PIN,
            "key3": lcd_device.GPIO_KEY3_PIN,
        }

    def pressed(self) -> set[str]:
        """Trả về các phím vừa nhấn; gpiozero đã đảo logic active-low."""
        now = time.monotonic()
        events: set[str] = set()

        for name, pin in self._pins.items():
            is_down = self.device.digital_read(pin) != 0
            was_down = self._last_state.get(name, False)
            last_event = self._last_event.get(name, 0.0)

            if is_down and not was_down and now - last_event >= self.debounce_seconds:
                events.add(name)
                self._last_event[name] = now
            self._last_state[name] = is_down

        return events
