# Python Clock — Waveshare 1.3-inch LCD HAT

Đồng hồ Python + Pillow cho Raspberry Pi 5 và màn hình Waveshare ST7789
240×240. Project không dùng shell script, CMake hoặc LVGL.

## Cấu trúc project

```text
.
├── python_clock/
│   ├── main.py             # điểm khởi chạy
│   ├── clock.py            # vẽ đồng hồ bằng Pillow
│   ├── display.py          # kết nối ứng dụng với ST7789
│   ├── buttons.py          # đọc joystick và KEY1/2/3
│   ├── config.py           # màu, font, độ sáng, cấu hình
│   ├── clock.service       # mẫu systemd service
│   └── assets/
│       ├── fonts/
│       └── images/
├── 1.3inch_LCD_HAT_code/python/
│   ├── ST7789.py           # driver LCD Waveshare
│   └── config.py           # driver SPI/GPIO Waveshare
├── .gitignore
└── README.md
```

## 1. Gắn phần cứng

Gắn LCD HAT trực tiếp vào header GPIO của Raspberry Pi khi Pi đang tắt nguồn.

Các chân HAT sử dụng:

- SPI: SCLK GPIO11, MOSI GPIO10, CS GPIO8
- LCD: DC GPIO25, RST GPIO27, BL GPIO24
- KEY1/2/3: GPIO21, GPIO20, GPIO16
- Joystick: UP GPIO6, DOWN GPIO19, LEFT GPIO5, RIGHT GPIO26, PRESS GPIO13

## 2. Bật SPI

Mở cấu hình Raspberry Pi:

```bash
sudo raspi-config
```

Chọn `Interface Options` → `SPI` → `Enable`, sau đó khởi động lại:

```bash
sudo reboot
```

Sau khi đăng nhập lại, kiểm tra thiết bị SPI:

```bash
ls -l /dev/spidev*
```

Thông thường sẽ thấy `/dev/spidev0.0` và `/dev/spidev0.1`.

## 3. Vào thư mục project

```bash
cd /home/dq/1.3incd_LCD_HAT_project
```

Dấu `_` không cần thêm ký tự `\` phía trước.

## 4. Cài dependency

```bash
sudo apt update
sudo apt install -y \
    python3 \
    python3-pil \
    python3-numpy \
    python3-spidev \
    python3-gpiozero \
    fonts-dejavu-core
```

Kiểm tra các thư viện:

```bash
python3 -c "import PIL, numpy, spidev, gpiozero; print('Dependencies OK')"
```

## 5. Kiểm tra source Python

```bash
python3 -m compileall -q python_clock
python3 python_clock/main.py --help
```

Thư mục `__pycache__` có thể được tạo ra bởi bước kiểm tra và đã được Git bỏ
qua. Nó có thể xóa an toàn nếu cần.

## 6. Chạy thử đồng hồ

Driver cần truy cập SPI và GPIO, vì vậy chạy bằng `sudo`:

```bash
sudo python3 python_clock/main.py
```

- `KEY2`: chuyển giữa 12 giờ và 24 giờ.
- `Ctrl+C`: dừng ứng dụng và tắt đèn nền.

Để chỉ hiển thị một khung hình rồi thoát:

```bash
sudo python3 python_clock/main.py --once
```

Để chạy mà không đọc các nút:

```bash
sudo python3 python_clock/main.py --no-buttons
```

## 7. Tùy chỉnh giao diện

Mở file:

```bash
nano python_clock/config.py
```

Các cấu hình thường dùng:

```python
BACKGROUND_COLOR = "#080B12"
TIME_COLOR = "#F8FAFC"
DATE_COLOR = "#8FA3BF"
ACCENT_COLOR = "#38BDF8"

TIME_FONT_SIZE = 48
DATE_FONT_SIZE = 18
BACKLIGHT_PERCENT = 70
USE_24_HOUR = True
```

Phần vị trí và cách vẽ chữ nằm trong `python_clock/clock.py`.

Font `.ttf` tùy chỉnh đặt tại:

```text
python_clock/assets/fonts/
```

Ảnh và icon đặt tại:

```text
python_clock/assets/images/
```

## 8. Cho ứng dụng tự chạy khi khởi động

Đứng tại thư mục project:

```bash
cd /home/dq/1.3incd_LCD_HAT_project
```

Tạo service thực tế từ file mẫu:

```bash
sed "s|__PROJECT_DIR__|$PWD|g" python_clock/clock.service \
    | sudo tee /etc/systemd/system/python-clock.service >/dev/null
```

Nạp và khởi động service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now python-clock.service
```

Kiểm tra trạng thái:

```bash
sudo systemctl status python-clock.service
```

Xem log gần nhất:

```bash
sudo journalctl -u python-clock.service -n 50 --no-pager
```

Theo dõi log trực tiếp:

```bash
sudo journalctl -u python-clock.service -f
```

## 9. Áp dụng code mới sau khi chỉnh sửa

Kiểm tra cú pháp rồi restart service:

```bash
python3 -m compileall -q python_clock
sudo systemctl restart python-clock.service
sudo systemctl status python-clock.service
```

Không cần cài lại dependency hoặc tạo lại service khi chỉ sửa code Python.

## 10. Dừng hoặc gỡ service

Dừng tạm thời:

```bash
sudo systemctl stop python-clock.service
```

Không cho tự chạy khi boot:

```bash
sudo systemctl disable --now python-clock.service
```

Gỡ hoàn toàn service:

```bash
sudo systemctl disable --now python-clock.service
sudo unlink /etc/systemd/system/python-clock.service
sudo systemctl daemon-reload
```

## 11. Xử lý lỗi thường gặp

### Không có `/dev/spidev0.0`

SPI chưa được bật hoặc Pi chưa reboot. Chạy lại `sudo raspi-config`.

### `No module named PIL`

```bash
sudo apt install python3-pil
```

### `No module named spidev`

```bash
sudo apt install python3-spidev
```

### `No module named gpiozero`

```bash
sudo apt install python3-gpiozero
```

### Service không chạy

```bash
sudo systemctl status python-clock.service
sudo journalctl -u python-clock.service -n 100 --no-pager
```

### Màn hình vẫn đen

Kiểm tra HAT đã gắn chắc, SPI đã bật và thử chạy foreground để thấy lỗi trực
tiếp:

```bash
cd /home/dq/1.3incd_LCD_HAT_project
sudo python3 python_clock/main.py
```
