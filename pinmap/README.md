# LilyGO T-PicoC3 Pinout

Summary converted from [`pinmaps.xlsx`](pinmaps.xlsx) for quick viewing on GitHub.

## Onboard Peripherals (RP2040)

### 1.14" ST7789V LCD Display (`SPI0`)

| Function | RP2040 Pin | Notes |
| --- | --- | --- |
| `RST` | `GP0` | Display reset |
| `DC` | `GP1` | Data / Command |
| `SCLK` | `GP2` | SPI0 clock |
| `MOSI` | `GP3` | SPI0 TX / data |
| `BL` | `GP4` | Backlight control |
| `CS` | `GP5` | Chip select |
| `TFT_POWER` | `GP22` | Display power enable |

### ESP32-C3 Wi-Fi Module (`UART` / `SPI1`)

| Function | RP2040 Pin | ESP32-C3 Pin |
| --- | --- | --- |
| `TX` | `GP8` | `MTCK` (pin 12) |
| `RX` | `GP9` | `MTDO` (pin 13) |
| `CTS` | `GP10` | `MTMS` (pin 9) |
| `RTS` | `GP11` | `MTDI` (pin 10) |

### Other Onboard Pins

| Function | RP2040 Pin | Notes |
| --- | --- | --- |
| Left button | `GP6` | User button L |
| Right button | `GP7` | User button R |
| Red LED | `GP25` | Onboard LED |
| `BAT_ADC` | `GP26` | 1M:1M voltage divider |

## Header Pin Comparison (Left / Right)

| Left (`pico-c3`) | Function / Note | Right (`pico-c3`) | Function / Note |
| --- | --- | --- | --- |
| `IO9` | ESP32-C3 boot strap | `3V3` | Power |
| `IO8` | ESP32-C3 boot strap | `GP12` | `UART0_TX` |
| `ESP32` | — | `GP13` | `UART0_RX` |
| `RST` | — | `GP14` | — |
| `GND` | Ground | `GP15` | — |
| `GND` | Ground | `GP16` | `UART0_TX` |
| `GP29` | — | `GP17` | `UART0_RX` |
| `GP28` | `UART0_TX` | `GP18` | `I2C1_SDA` |
| `GP27` | `UART0_RX` | `GP19` | `I2C1_SCL` |
| `GND` | Ground | `GP20` | — |
| `3V3` | Power | `GND` | Ground |
| `GP24` | `I2C0_SDA` | `5V` | Power |
| `GP23` | — | | |
| `GP21` | `I2C0_SCL` | | |

## References

- [T-PicoC3 schematic](https://github.com/Xinyuan-LilyGO/T-PicoC3/blob/main/Schematic/T-PicoC3.pdf)
- [RP2040 datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)
- [ESP32-C3 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf)
- Original spreadsheets: [`pinmaps.xlsx`](pinmaps.xlsx) and [`pinmap esp32 in circuitpython.xlsx`](<pinmap esp32 in circuitpython.xlsx>)
