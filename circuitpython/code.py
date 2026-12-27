# First Wi-Fi test with LilyGO T-PicoC3 running CircuitPython
# Requires adafruit_espatcontrol in CIRCUITPY/lib and Wi-Fi credentials in settings.toml
print("Let's connect to Wi-Fi")

import os
import time
import board
import busio
import digitalio
from adafruit_espatcontrol import adafruit_espatcontrol

ssid = os.getenv("CIRCUITPY_WIFI_SSID")
password = os.getenv("CIRCUITPY_WIFI_PASSWORD")
if not ssid or password is None:
    raise RuntimeError(
        "Set CIRCUITPY_WIFI_SSID and CIRCUITPY_WIFI_PASSWORD in settings.toml"
    )
secrets = {"ssid": ssid, "password": password}

# T-PicoC3 UART connection between RP2040 and ESP32-C3:
# From https://github.com/Xinyuan-LilyGO/T-PicoC3/blob/main/example/Micropython/esp32c3_port/esp_at_port.py
# UART(bus_num, baudrate=115200, tx=Pin(8), rx=Pin(9), cts=Pin(10), rts=Pin(11), txbuf=1024, rxbuf=1024)
TX = board.GP8
RX = board.GP9
# GP10 is CTS and GP11 is RTS on the T-PicoC3 (RST is not wired to GP10).
# Assign resetpin to a DigitalInOut object if you have wired ESP32-C3 RST to an RP2040 GPIO.
resetpin = None
rtspin = digitalio.DigitalInOut(board.GP11)
uart = busio.UART(TX, RX, baudrate=115200, timeout=0.1)
debugflag = False

print("ESP AT commands")
esp = adafruit_espatcontrol.ESP_ATcontrol(
    uart, 115200, reset_pin=resetpin, rts_pin=rtspin, debug=debugflag
)


def reset_esp():
    if resetpin is not None:
        esp.hard_reset()
    else:
        esp.soft_reset()


print("Resetting ESP module")
reset_esp()

first_pass = True
while True:
    try:
        if first_pass:
            # Some ESP modules do not return OK on AP Scan.
            # See https://github.com/adafruit/Adafruit_CircuitPython_ESP_ATcontrol/issues/48
            # Comment out the next 3 lines if you get a No OK response to AT+CWLAP
            print("Scanning for APs")
            for ap in esp.scan_APs():
                print(ap)
            print("Checking connection...")
            print("Connecting...")
            esp.connect(secrets)
            print("Connected to AT software version", esp.version)
            print("IP address", esp.local_ip)
            first_pass = False
        print("Pinging 8.8.8.8...", end="")
        print(esp.ping("8.8.8.8"))
        time.sleep(10)
    except (ValueError, RuntimeError, adafruit_espatcontrol.OKError) as e:
        print("Failed to get data, retrying\n", e)
        print("Resetting ESP module")
        reset_esp()
        continue
