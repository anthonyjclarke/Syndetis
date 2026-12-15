# Changelog

## [0.7.1] 15-12-2026

### Added

- A rotary encoder as an optional input in place of the three push buttons, chosen at build time with `BOARD_INPUT` in `main/board.h`. `INPUT_BUTTONS` is the default and builds the original UP / DOWN / OK firmware unchanged. `INPUT_ENCODER` builds for an HW-040 (KY-040) module: turning moves through menus, pressing the knob is OK and holding it for 500 ms is back. CLK is on GPIO39, DT on GPIO36 and SW on GPIO5, the same three pins the buttons use. The module supplies the pull-ups on CLK and DT, and the firmware enables the internal pull-up on GPIO5 for the encoder build only.
- `main/encoder.c` and `main/encoder_logic.c`, which implement the existing `buttons.h` interface for the encoder. `buttons.c` and `button_logic.c` are the original files, apart from a build guard in `buttons.c`. The UI and main loop are untouched.
- `tests/encoder_test.c`, host tests for the encoder decoder, queueing and acceleration, run by `scripts/run_tests.py` alongside the original button tests.
- `docs/images/wiring_simple_encoder.png`, the encoder wiring adapted from the original project's `wiring_simple.png` to match its illustration style. The README uses this image as its encoder wiring overview.
- `docs/WT32-ETH01.md` with photos of my `ESP32-ETH01 V1.4` board, a pinout diagram mapping the printed labels to the GPIOs Syndetis uses, and the USB-UART wiring and PlatformIO steps for the first flash. The README hardware section links to it.
- README section "What's different in this fork" listing the changes from theo79/Syndetis, with my board, the first-flash procedure and the wiring for a working unit against the labels printed on the board.
- `scripts/build_docs_html.py`, which builds `docs/Syndetis-documentation.html`: every Markdown document in the repository as one self-contained page, with a sidebar, embedded images and working links between documents.
- `platformio.ini` so the project opens, builds and flashes from VSCode with PlatformIO. The sources stay in `main/` and the `idf.py` build is unchanged.
- `scripts/pio_ota.py` and a `pio run -t ota` target, which uploads the built firmware through the device's own Firmware Update page over its hotspot or Ethernet. The firmware side is unchanged.

### Changed

- The README presents the original three-button hardware, build and update instructions first, followed by "My alternative version" with my board, the rotary encoder wiring and controls, and the PlatformIO notes. `docs/WT32-ETH01.md` describes both input options. The original three-button wiring and `docs/images/wiring_simple.png` stay as the reference for that build.
- The pinout, USB-UART flashing and encoder wiring illustrations now share the original wiring overview's style and show my `ESP32-ETH01 V1.4` board. The encoder image drops the generic board's USB socket, and the pinout highlights the encoder connections.
- The rotary encoder is decoded in a GPIO interrupt with a quadrature state table, because the 10 ms main loop poll is too slow to follow it. On the HW-040, DT drops first on a clockwise turn, and I confirmed the direction on my own unit. In the numeric editors clockwise increases the value and a quick turn steps it five at a time, which stands in for the buttons' hold-to-repeat. `ENCODER_REVERSE`, `ENCODER_FAST_MS` and `ENCODER_FAST_STEPS` in `main/board.h` tune it.
- The Device Info page lists the button pins or the encoder pins, whichever the firmware was built for.
- `platformio.ini` has two environments, `wt32-eth01` for buttons and `wt32-eth01-encoder` for the encoder. `default_envs` is `wt32-eth01-encoder` in this fork, to match my unit.
- `CMakeLists.txt` skips the pinned SDK commit check when PlatformIO sets `SYNDETIS_PLATFORMIO`, and warns that the result is a development build. PlatformIO's packaged ESP-IDF is v6.1.1 with no Git metadata, so the check could never pass there.
- `.gitignore` covers `.pio/`, `.vscode/` and the generated `sdkconfig.wt32-eth01*` files.

## v0.7.0 — November 27, 2026

- Added OLED-initiated PROFINET DCP Identify All discovery on the local Ethernet segment. Discovery works without an IPv4 address on the tester's wired interface. Passive LLDP/CDP remains available under Switch Info.
- Added PROFINET scan progress, station inventory, advertised properties, potential duplicate indicators, and historical results after link loss. The Wi-Fi dashboard shows discovery results and counters.
- Added PROFINET scan state and counters to JSON diagnostic reports. The per-device inventory requires the existing network identifier opt-in.
- Recorded the project owner's Siemens SIMATIC S7-1200 field acceptance and packaged the tested OTA image.

[Release manifest](docs/v0.7.0-release.md) · [Field acceptance](docs/v0.7.0-field-acceptance.md)

## v0.6.0 — November 26, 2026

- Added browser JSON diagnostic reports with optional network identifiers and snapshot freshness information.
- Added the OLED Diagnostic Report screen to guide users to the dashboard.

[v0.6.0 release](https://github.com/theo79/Syndetis/releases/tag/v0.6.0)
