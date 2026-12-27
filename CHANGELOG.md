# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-27

### Added
- `circuitpython/apps/display_test.py`: ST7789V 1.14" LCD example using `adafruit_st7789` on `GP0`–`GP5` (and `GP22` TFT power), compatible with both `fourwire.FourWire` and `displayio.FourWire`.
- `pinmap/README.md`: Markdown pinout table converted from `pinmap/pinmaps.xlsx` for direct viewing on GitHub.
- `.github/workflows/ci.yml`: GitHub Actions CI workflow running `python -m py_compile` on all CircuitPython scripts.
- Release badge in `README.md` and documentation for `display_test.py`, `adafruit_st7789`, and `pinmap/README.md`.

## [0.1.0] - 2026-12-27

### Added
- `circuitpython/apps/benchmark_primes.py`: separated RP2040 prime-number benchmark from the battery monitor script.
- `circuitpython/settings.toml.example`: template for CircuitPython Wi-Fi and Web Workflow credentials.
- `CHANGELOG.md`: initial changelog for release tracking.
- Getting Started instructions and library requirements in `README.md`.

### Fixed
- `circuitpython/code.py`: load Wi-Fi credentials from `settings.toml` via `os.getenv()` instead of an undefined `secrets` dict, explicitly set `baudrate=115200` on UART, clarify `GP10` (`CTS`) / `GP11` (`RTS`) pin mapping, and use `soft_reset()` when no dedicated `reset_pin` is configured.
- `circuitpython/apps/battery_voltage.py`: removed embedded prime benchmark, added `board.GP26` fallback when `board.VOLTAGE_MONITOR` is unavailable, and clarified the 1M:1M divider formula (`3.3 * 2 / 65535`).
- `wifi/README.md`: fixed RP2040 datasheet link (previously pointed to ESP32-C3 datasheet) and corrected typos (`built in`, `10 kΩ`, `team uses`, `CYW43439`).
- `add_support_for_circuitpython/README.md`: corrected RP2040 bootloader instructions (`BOOT/BOOTSEL` button and `RPI-RP2` drive).
- `docs/README.md`: replaced duplicated README text with an index of diagram assets.
- `.gitignore`: added `circuitpython/settings.toml` to prevent committing local credentials.

### Removed
- `circuitpython/settings.toml`: replaced by `circuitpython/settings.toml.example`.
