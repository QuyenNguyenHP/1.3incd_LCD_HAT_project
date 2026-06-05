#!/bin/bash
set -e

# Automated setup for Waveshare 1.3inch LCD HAT on Raspberry Pi

echo "Updating package list..."
sudo apt update

echo "Installing required packages..."
sudo apt install -y python3-pip python3-pil python3-numpy python3-spidev p7zip-full

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="$SCRIPT_DIR/1.3inch_LCD_HAT_code"

echo "Copying demo code to home directory..."
cd ~
rm -rf ./1.3inch_LCD_HAT_code
cp -r "$SOURCE_DIR" ./1.3inch_LCD_HAT_code

echo "Setting permissions..."
sudo chmod 777 -R ./1.3inch_LCD_HAT_code

cat <<'EOF'
Setup is complete.
Next steps:
  1. Enable SPI: sudo raspi-config -> Interfacing Options -> SPI -> Yes
  2. Reboot: sudo reboot
  3. Run demo: cd ~/1.3inch_LCD_HAT_code/python && sudo python3 main.py
EOF

