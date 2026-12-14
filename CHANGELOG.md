# Changelog

## [Unreleased] 15-12-2026

### Added

- `docs/WT32-ETH01.md` with photos of my `ESP32-ETH01 V1.4` board, a pinout diagram mapping the printed labels to the GPIOs Syndetis uses, and the USB-UART wiring and PlatformIO steps for the first flash. The README hardware section links to it.
- README section "What's different in this fork" listing the changes from theo79/Syndetis, with my board, the first-flash procedure and the wiring for a working unit against the labels printed on the board.
- `scripts/build_docs_html.py`, which builds `docs/Syndetis-documentation.html`: every Markdown document in the repository as one self-contained page, with a sidebar, embedded images and working links between documents.
- `platformio.ini` so the project opens, builds and flashes from VSCode with PlatformIO. The sources stay in `main/` and the `idf.py` build is unchanged.

### Changed

- `CMakeLists.txt` skips the pinned SDK commit check when PlatformIO sets `SYNDETIS_PLATFORMIO`, and warns that the result is a development build. PlatformIO's packaged ESP-IDF is v6.1.1 with no Git metadata, so the check could never pass there.
- `.gitignore` covers `.pio/`, `.vscode/` and the generated `sdkconfig.wt32-eth01`.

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
