"""Read battery voltage on the LilyGO T-PicoC3 via the 1M:1M voltage divider on GP26."""
import time
import analogio
import board

# Use board.VOLTAGE_MONITOR if defined by the firmware; otherwise fall back to GP26.
bat_pin = getattr(board, "VOLTAGE_MONITOR", board.GP26)
bat = analogio.AnalogIn(bat_pin)


def batteryvoltage(samples=100):
    battery = 0
    for _ in range(samples):
        battery += bat.value
    # 16-bit ADC range (0..65535), 3.3 V reference, multiplied by 2 for the 1M:1M divider.
    return (battery / samples) * 3.3 * 2 / 65535


while True:
    print(f"{batteryvoltage():.3f} V")
    time.sleep(1)
