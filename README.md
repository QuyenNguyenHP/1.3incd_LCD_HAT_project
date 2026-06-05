# 1.3" LCD HAT + Raspberry Pi 5

This README explains how to set up the Waveshare 1.3inch LCD HAT with a Raspberry Pi 5 and run the display demo.

## Overview

The Waveshare 1.3inch LCD HAT uses an SPI interface and the ST7789 controller. This guide covers:

- enabling SPI on the Pi
- installing Python dependencies
- downloading Waveshare demo code
- running the LCD display demo

> Note: For desktop framebuffer output with `fbcp`, a 32-bit Raspberry Pi OS is recommended. The Python demo works best for showing the display directly.

## Hardware

Required:

- Raspberry Pi 5
- Waveshare 1.3inch LCD HAT
- microSD card with Raspberry Pi OS installed
- power supply for Raspberry Pi
- keyboard, mouse, and display for initial setup or SSH access

### HAT connection

If the LCD HAT is mounted directly on the Pi header, no extra wiring is needed.

If you use wires instead, connect the LCD HAT pins to Raspberry Pi GPIO as follows:

- `SCLK` → `GPIO11` (BCM 11)
- `MOSI` → `GPIO10` (BCM 10)
- `CS` → `GPIO8` (BCM 8 / CE0)
- `DC` → `GPIO25` (BCM 25)
- `RST` → `GPIO27` (BCM 27)
- `BL` → `GPIO24` (BCM 24)

The onboard buttons and joystick are:

- `KEY1` → `GPIO21`
- `KEY2` → `GPIO20`
- `KEY3` → `GPIO16`
- `Joystick UP` → `GPIO6`
- `Joystick DOWN` → `GPIO19`
- `Joystick LEFT` → `GPIO5`
- `Joystick RIGHT` → `GPIO26`
- `Joystick PRESS` → `GPIO13`

These are only needed if you want to run button/joystick demos.

## Step 1: Enable SPI

1. Open a terminal on the Raspberry Pi.
2. Run:

```bash
sudo raspi-config
```

3. Select `Interfacing Options` → `SPI` → `Yes`.
4. Reboot:

```bash
sudo reboot
```

5. After reboot, verify SPI exists:

```bash
ls /dev/spidev* 
```

You should see devices such as `/dev/spidev0.0`.

## Step 2: Install required packages

Open a terminal and run:

```bash
sudo apt update
sudo apt install -y python3-pip python3-pil python3-numpy python3-spidev p7zip-full
```

If your system uses `apt-get`, replace `apt` with `apt-get`.

## Step 2.1: Automated setup script

You can use the provided `setup.sh` script to install dependencies and download the demo automatically.

```bash
cd ~/1.3inch\ LCD\ HAT
sudo bash setup.sh
```

If you have already downloaded the demo archive or source folder locally, you can place it next to `setup.sh` or set one of these environment variables before running the script:

```bash
export LOCAL_ARCHIVE=/path/to/1.3inch_LCD_HAT_code.7z
export LOCAL_SOURCE_DIR=/path/to/1.3inch_LCD_HAT_code
sudo bash setup.sh
```

If your local files are on a Windows host under WSL, the script also checks `/mnt/c/Users/DAIKAI VR/Desktop/1.3inch_LCD_HAT_code.7z` and `/mnt/c/Users/DAIKAI VR/Desktop/1.3inch_LCD_HAT_code`.

After running the script, enable SPI with `sudo raspi-config` and reboot.

## Step 3: Download example code

Download the official Waveshare demo package and extract it:

```bash
cd ~
wget https://files.waveshare.com/upload/b/bd/1.3inch_LCD_HAT_code.7z
7z x 1.3inch_LCD_HAT_code.7z -r -o./1.3inch_LCD_HAT_code
sudo chmod 777 -R ./1.3inch_LCD_HAT_code
cd ./1.3inch_LCD_HAT_code
```

## Step 4: Run the Python demo

Run the built-in Python demo to display on the LCD:

```bash
cd python
sudo python3 main.py
```

If you want to test the buttons or joystick demo:

```bash
sudo python3 key_demo.py
```

## Optional: Run the C demo

If you want to build the C demo instead:

```bash
cd ~/1.3inch_LCD_HAT_code/c
make clean
make
sudo ./main
```

## Optional: Use the LCD as a display framebuffer

The Waveshare HAT page includes an `fbcp` driver for mirroring the Pi desktop. This is more advanced and may require:

- disabling the `vc4-fkms-v3d` driver in `/boot/config.txt`
- using a 32-bit Raspberry Pi OS image
- compiling the Waveshare `fbcp` source

If you only want the LCD to show demonstration graphics, the Python demo is the easiest and most reliable option.

## Tips for Raspberry Pi 5

- Raspberry Pi 5 GPIO and SPI use the same BCM numbers as the Pi 4.
- If you are running Raspberry Pi OS 64-bit, prefer the Python driver demo.
- If you need full desktop output on the 1.3" LCD, use a supported 32-bit OS and the Waveshare `fbcp` instructions from the official page.

## Useful links

- Waveshare 1.3inch LCD HAT Wiki: https://www.waveshare.com/wiki/1.3inch_LCD_HAT
- Official demo download: https://files.waveshare.com/upload/b/bd/1.3inch_LCD_HAT_code.7z
- ST7789 controller datasheet: https://files.waveshare.com/upload/a/ae/ST7789_Datasheet.pdf
