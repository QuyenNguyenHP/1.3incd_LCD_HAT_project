#!/usr/bin/env python3
"""
Display name continuously on Waveshare 1.3inch LCD HAT
Run with: sudo python3 display_name.py
"""

import sys
import os
import time
from PIL import Image, ImageDraw, ImageFont

# Change to demo code directory
script_dir = os.path.dirname(os.path.abspath(__file__))
demo_code_dir = os.path.join(script_dir, "1.3inch_LCD_HAT_code", "python")
if not os.path.exists(demo_code_dir):
    print(f"Error: Demo code not found at {demo_code_dir}")
    sys.exit(1)

os.chdir(demo_code_dir)
sys.path.insert(0, demo_code_dir)

# Import config and LCD library
try:
    import config
    import ST7789
    print("LCD library imported successfully")
except ImportError as e:
    print(f"Error: Could not import LCD library: {e}")
    print("Make sure the Waveshare demo code is in ~/1.3inch_LCD_HAT_code/")
    sys.exit(1)

# Initialize display
try:
    lcd = ST7789.ST7789()
    lcd.Init()
    lcd.bl_DutyCycle(100)
    print("LCD initialized successfully")
except Exception as e:
    print(f"Error initializing LCD: {e}")
    sys.exit(1)

# Create image buffer
image = Image.new("RGB", (lcd.width, lcd.height), color="black")
draw = ImageDraw.Draw(image)

# Try to load a nice font, fall back to default
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
except:
    font = ImageFont.load_default()

# Display name
name = "nguyen duy quyen"
print(f"Displaying: {name}")

# Measure text size
bbox = draw.textbbox((0, 0), name, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]
y = (lcd.height - text_height) // 2

scroll_x = lcd.width          # start off-screen right
scroll_speed = 3              # pixels per frame

try:
    while True:
        draw.rectangle((0, 0, lcd.width, lcd.height), fill="black")
        draw.text((scroll_x, y), name, font=font, fill="white")
        lcd.ShowImage(image)

        scroll_x -= scroll_speed
        if scroll_x < -text_width:
            scroll_x = lcd.width   # reset to right edge

        time.sleep(0.02)           # ~50 fps

except KeyboardInterrupt:
    print("\nShutting down...")
    image = Image.new("RGB", (lcd.width, lcd.height), color="black")
    lcd.ShowImage(image)
    lcd.bl_DutyCycle(0)
    lcd.module_exit()
    print("Done!")

