# LilyGO T-PicoC3

![GitHub Release](https://img.shields.io/github/v/release/kreier/t-picoc3)
![GitHub License](https://img.shields.io/github/license/kreier/t-picoc3)

Toolset of CircuitPython scripts, pinmaps, and documentation for the LilyGO T-PicoC3 (RP2040 + ESP32-C3 + 1.14" ST7789V LCD).

## Getting Started

1. **Install CircuitPython** on the RP2040 side: hold **BOOT/BOOTSEL** while connecting USB until the `RPI-RP2` drive appears, then copy the generic Raspberry Pi Pico `.uf2` firmware onto it.
2. **Copy scripts** from [`circuitpython/`](circuitpython/) to your `CIRCUITPY` drive:
   - `circuitpython/code.py` — ESP32-C3 Wi-Fi AT command test (`GP8`/`GP9` UART, `GP11` RTS)
   - `circuitpython/apps/display_test.py` — ST7789V 1.14" LCD example (`GP0`–`GP5`, `GP22` power)
   - `circuitpython/apps/battery_voltage.py` — reads battery voltage via the 1M:1M divider on `GP26`
   - `circuitpython/apps/pinmap.py` — prints available `board` pin aliases
   - `circuitpython/apps/benchmark_primes.py` — simple RP2040 prime-number benchmark
3. **Install dependencies** from the [Adafruit CircuitPython Library Bundle](https://circuitpython.org/libraries):
   - `adafruit_espatcontrol` (required by `code.py`)
   - `adafruit_st7789` (required by `display_test.py`)
4. **Configure Wi-Fi credentials**: copy `circuitpython/settings.toml.example` to `settings.toml` on your `CIRCUITPY` drive and fill in your Wi-Fi SSID, password, and Web Workflow API password.

## Information

Manufacturer:

- https://www.lilygo.cc/products/lilygo%C2%AE-t-picoc3-esp32-c3-rp2040-1-14-inch-lcd-st7789v
- https://github.com/Xinyuan-LilyGO/T-PicoC3
- [Schematic (T-PicoC3.pdf)](https://github.com/Xinyuan-LilyGO/T-PicoC3/blob/main/Schematic/T-PicoC3.pdf)

More details are in [`pinmap/README.md`](pinmap/README.md) (Markdown pinout table), [`wifi/README.md`](wifi/README.md) (RP2040 ↔ ESP32-C3 connection), and [`add_support_for_circuitpython/README.md`](add_support_for_circuitpython/README.md) (firmware notes).

## Pinmap and Serial Connection (RP2040 – ESP32-C3)

![Pinmap T-PicoC3](docs/pinmap.png)

### UART on RP2040:
![UART RP2040](docs/uart_rp2040.png)

### UART on ESP32-C3:
![UART ESP32-C3](docs/uart_esp32c3.png)
![UART ESP32-C3](docs/uart_esp32c3_2.png)

## CircuitPython Firmware

The generic RP2040 firmware works, but needs a dedicated driver (e.g., `adafruit_st7789`) for the display and explicit UART pin assignment (`GP8` TX, `GP9` RX, `GP10` CTS, `GP11` RTS) for the ESP32-C3. There is currently no official dedicated T-PicoC3 board build on `circuitpython.org`.
