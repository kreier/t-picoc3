# Add CircuitPython Support for LilyGO T-PicoC3

Steps to follow:

## Upload generic firmware

The generic Raspberry Pi Pico CircuitPython firmware works out of the box. Hold the **BOOT/BOOTSEL** button while powering on or resetting the board, and the **`RPI-RP2`** drive will appear. Drop the `.uf2` firmware file onto this drive to install CircuitPython.

## Get the display and Wi-Fi to work

There is currently no dedicated official T-PicoC3 build on `circuitpython.org`. On the generic RP2040 firmware, you can drive the ST7789 display manually (e.g., with `adafruit_st7789`) using pins `GP0`–`GP5` (`RST`, `DC`, `SCLK`, `MOSI`, `BL`, `CS`), and talk to the ESP32-C3 Wi-Fi module over UART using `GP8` (`TX`), `GP9` (`RX`), `GP10` (`CTS`), and `GP11` (`RTS`). An independent CircuitPython board definition for the T-PicoC3 would still be beneficial.

