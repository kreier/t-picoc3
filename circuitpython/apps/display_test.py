"""ST7789V 1.14" LCD display example for the LilyGO T-PicoC3 running CircuitPython.

Requires `adafruit_st7789` in CIRCUITPY/lib (from the Adafruit CircuitPython Library Bundle).
Uses the standard T-PicoC3 display pinout (SPI0):
    GP0  -> RST
    GP1  -> DC
    GP2  -> SCLK
    GP3  -> MOSI
    GP4  -> BL (backlight)
    GP5  -> CS
    GP22 -> TFT_POWER (display power enable)
"""
import time
import board
import busio
import digitalio
import displayio
try:
    from fourwire import FourWire
except ImportError:
    from displayio import FourWire
from adafruit_st7789 import ST7789

# Release any resources currently in use for displays
displayio.release_displays()

# Enable TFT power rail if available
tft_power = digitalio.DigitalInOut(board.GP22)
tft_power.direction = digitalio.Direction.OUTPUT
tft_power.value = True

# Configure SPI0 and display bus
spi = busio.SPI(clock=board.GP2, MOSI=board.GP3)
display_bus = FourWire(
    spi,
    command=board.GP1,
    chip_select=board.GP5,
    reset=board.GP0,
)

# 1.14" ST7789V LCD (135x240 native, rotated to landscape 240x135)
display = ST7789(
    display_bus,
    width=240,
    height=135,
    rowstart=40,
    colstart=53,
    rotation=270,
    backlight_pin=board.GP4,
)

# Build a simple solid color + inner rectangle splash screen
splash = displayio.Group()
display.root_group = splash

color_bitmap = displayio.Bitmap(display.width, display.height, 1)
color_palette = displayio.Palette(1)
color_palette[0] = 0x004488  # Deep blue background
bg_sprite = displayio.TileGrid(color_bitmap, pixel_shader=color_palette, x=0, y=0)
splash.append(bg_sprite)

border = 8
inner_bitmap = displayio.Bitmap(
    display.width - 2 * border,
    display.height - 2 * border,
    1,
)
inner_palette = displayio.Palette(1)
inner_palette[0] = 0x22AAFF  # Cyan-blue inner panel
inner_sprite = displayio.TileGrid(
    inner_bitmap,
    pixel_shader=inner_palette,
    x=border,
    y=border,
)
splash.append(inner_sprite)

print("ST7789 display initialized (240x135). Cycling colors...")
colors = [0x22AAFF, 0x22CC66, 0xFFAA22, 0xEE4444]
idx = 0
while True:
    inner_palette[0] = colors[idx % len(colors)]
    idx += 1
    time.sleep(2)
