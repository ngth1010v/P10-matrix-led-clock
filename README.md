<div align="center">

# ⏰ ESP32 P10 Schedule Clock

**LED matrix clock on ESP32 + 2 P10 panels, with NTP time sync and Wi-Fi web configuration.**

[![PlatformIO](https://img.shields.io/badge/PlatformIO-esp32dev-F5822A?logo=platformio&logoColor=white)](https://platformio.org/)
[![ESP32](https://img.shields.io/badge/MCU-ESP32-E7352C?logo=espressif&logoColor=white)](https://www.espressif.com/en/products/socs/esp32)
[![Arduino](https://img.shields.io/badge/Framework-Arduino-00979D?logo=arduino&logoColor=white)](https://www.arduino.cc/)
[![C++](https://img.shields.io/badge/Language-C%2B%2B-00599C?logo=cplusplus&logoColor=white)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<table>
  <tr>
    <td align="center"><img src="docs/images/product_normal_mode.jpg" alt="Normal mode" width="400"><br><sub><b>Normal mode</b></sub></td>
    <td align="center"><img src="docs/images/product_sleep_mode.jpg" alt="Sleep mode" width="400"><br><sub><b>Sleep mode</b></sub></td>
  </tr>
</table>

</div>

## ✨ Features

- 🕒 Time, weekday and date on a **64 × 16 px** display
- 🌐 Automatic **NTP** sync, keeps time locally when offline
- 📶 **Web configuration** via the ESP32's own Wi-Fi Access Point
- 💾 Settings persist across power loss
- 🌙 Scheduled **sleep mode** (supports windows past midnight)
- 🎞️ Animated transitions
- 🛠️ **Custom P10 driver** — framebuffer + double buffering, no P10 library

## 🔌 Hardware

ESP32 dev board · 2 × P10 red (32 × 16, 1/4 scan, HUB12) · 5 V – 2 A supply · 1 push button

| P10 | `OE` | `A` | `B` | `CLK` | `LAT` | `DATA` | Button |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **ESP32** | 22 | 19 | 21 | 18 | 5 | 23 | 17 |

## 🧩 Modules

| Module | Role |
|---|---|
| `main.cpp` | Orchestrates display mode and content |
| `timer/` | Wi-Fi connection, NTP sync, local timekeeping |
| `config/` | Access Point, web UI, config button |
| `storer/` | Persistent configuration |
| `display/` | P10 driver, font renderer, animator |

## 🚀 Build & Flash

```bash
pio run                     # build
pio run --target upload     # flash
```

## 📶 Configuration

Press the config button → connect to the ESP32's Wi-Fi → open `http://192.168.4.1` → set Wi-Fi, timezone, offset and sleep schedule → **Commit**.

## 📄 Report

Full project report (Vietnamese): [`docs/report.tex`](docs/report.tex) · [`docs/report.docx`](docs/report.docx)

## 📜 License

Released under the [MIT License](LICENSE).
