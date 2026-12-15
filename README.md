# Syndetis

**An open-source, portable Ethernet diagnostic tool built for troubleshooting in the field.**

Syndetis is a small ESP32-based project designed for network technicians, industrial automation engineers, and anyone troubleshooting wired network connections. It combines a wired network interface, a 128×64 OLED display, three buttons, and a local web dashboard in a prototype powered by a USB power bank.

The idea is simple: connect to a network port, check what is happening, and get useful information without having to reach for a laptop every time.

**Current stable firmware:** [v0.7.0](https://github.com/theo79/Syndetis/releases/tag/v0.7.0) &nbsp; | &nbsp; **Previous stable firmware:** [v0.6.0](https://github.com/theo79/Syndetis/releases/tag/v0.6.0) &nbsp; | &nbsp; **Platform:** WT32-ETH01 / ESP-IDF v6.1

Syndetis pairs passive **LLDP/CDP** neighbor discovery with user-initiated **PROFINET DCP** discovery on the wired link. The PROFINET scan runs at Layer 2 with wired IPv4 off.

## Industrial Field Testing

| PROFINET discovery | Mobile dashboard status |
| :---: | :---: |
| <img src="docs/images/v070-profinet-discovery.png" alt="Syndetis v0.7.0 PROFINET discovery during field testing" width="320"> | <img src="docs/images/v070-dashboard-status.png" alt="Syndetis v0.7.0 mobile dashboard link status" width="320"> |

| Passive LLDP discovery | Diagnostic report download |
| :---: | :---: |
| <img src="docs/images/v070-lldp-discovery.png" alt="Syndetis v0.7.0 passive LLDP discovery during field testing" width="320"> | <img src="docs/images/v070-diagnostic-report.png" alt="Syndetis v0.7.0 JSON diagnostic report download" width="320"> |

Actual Syndetis v0.7.0 field testing on a Siemens SIMATIC S7-1200 PLC. Sensitive network identifiers have been redacted for privacy.

See the [November 27, 2026 field acceptance record](docs/v0.7.0-field-acceptance.md).

---

## Hardware & Interface Preview

| Field Hardware (Link & IP) | Main Menu |
| :---: | :---: |
| <img src="docs/images/hardware-link.jpg" alt="Syndetis Link and IP status on OLED" width="380"> | <img src="docs/images/hardware-menu.jpg" alt="Syndetis OLED main menu" width="300"> |
| *Physical link up, 100 Mbps full-duplex readout* | *OLED navigation with UP / DOWN / OK buttons* |

| Switch Discovery (CDP) | Local Wi-Fi Web Dashboard |
| :---: | :---: |
| <img src="docs/images/hardware-cdp.jpg" alt="Syndetis CDP neighbor info on OLED" width="300"> | <img src="docs/images/web-dashboard.jpg" alt="Syndetis mobile web dashboard at 192.168.4.1" width="240"> |
| *Passive CDP/LLDP neighbor switch & MAC discovery* | *Live status view on mobile via `192.168.4.1`* |

---

## What it can do

### Ethernet and switch information

- Detect Ethernet link status, negotiated speed (10/100 Mbps), and duplex.
- Passively discover neighboring equipment through **LLDP** and **CDP**.
- Display advertised switch/device identity, port, and VLAN information when available.
- Listen for neighbor advertisements without starting an IPv4 test.
- Discover responding **PROFINET** stations with an OLED-initiated **DCP Identify All** scan while wired IPv4 is off.

### Network diagnostics

- Request an IPv4 configuration using **DHCP** and display the IP address, subnet mask, gateway, and DNS servers.
- Configure a temporary **manual IPv4 address**, including ARP conflict detection.
- Ping the gateway or a custom IPv4 address, showing replies, packet loss, and response times.
- Stop, release, and repeat network tests without rebooting the device.

### Local interface and web access

- Navigate the device using a **128×64 OLED** and **UP / DOWN / OK** buttons.
- Enable a local Wi-Fi access point and view Ethernet status, LLDP/CDP neighbors, PROFINET results and counters, and DHCP results in a browser.
- Start or stop a DHCP test through the web dashboard.
- Export a JSON diagnostic report, with network identifiers omitted by default.
- Update the firmware over Ethernet or Wi-Fi, with a USB-UART recovery path.

Syndetis is intended for **quick, targeted diagnostics**, not continuous monitoring or comprehensive network scanning. The current hardware supports 10/100 Mbps only; it does not measure cable length, certify cabling, or provide Gigabit Ethernet link negotiation. Advertised VLAN information is not a complete VLAN inventory. Passive discovery depends on neighboring equipment sending LLDP/CDP advertisements.

## Using Syndetis

1. Connect the Ethernet cable to the port you want to inspect.
2. Open **Link & IP** to check the physical connection, speed, and duplex.
3. Open **Switch Info** to see any LLDP/CDP neighbors detected on the link.
4. Use **Network Tests** when you need DHCP, manual IPv4 configuration, or ping diagnostics.
5. Release any active test configuration before moving to another port.

By default, Syndetis does not start an IPv4 diagnostic session until you explicitly request one. Not receiving a ping response does not, by itself, prove that a device is offline. Use active tests only on networks you are authorized to troubleshoot.

### Navigation

Use UP and DOWN to move through menus, press OK to select, and hold OK for approximately 500 ms to go back. Numeric editors support button repeat.

Main menu order in v0.7.0 is **Link & IP**, **Switch Info**, **PROFINET**, **Network Tests**, **Device Info**, **Web Access**, **About**, **Settings**, **Diagnostic Report**.

### PROFINET discovery

1. Connect to an authorized diagnostic port with an Ethernet link. The tester's wired interface can stay without an IPv4 address.
2. On the OLED, select **PROFINET → Start discovery**. The tester sends one DCP Identify All request and listens for five seconds. Hold OK to cancel.
3. Open **View results** to scroll the last inventory. Select a station to see its advertised details. Unnamed stations appear by MAC address. A three-second cooldown follows each scan.

The inventory shows the source MAC and, when advertised, the station name, device type, IPv4 address, subnet mask, gateway, vendor and device IDs, role flags, and IP status. It flags potential duplicates within the sample and marks results historical after link loss. The dashboard displays the same discovery results and counters. Starting a scan requires the physical buttons.

The Layer 2 query reads advertised information. Boot, link changes, opening the menu, and dashboard polling leave DCP transmission off. Results depend on which devices reply and how the connected segment forwards Layer 2 traffic. See the [PROFINET implementation and discovery scope](docs/PROFINET.md).

### Web dashboard

From the device's main menu, select **Web Access → Enable**. Connect to the Wi-Fi network shown on the OLED using the displayed password, then open:

**http://192.168.4.1/**

The dashboard shows live Ethernet information, IP/DHCP state, discovered switch information, and PROFINET results. Browser dashboard access is through the device's Wi-Fi hotspot, not its wired Ethernet address.

The prototype dashboard has no separate login once hotspot access is enabled. Use it on trusted networks and disable Web Access when you're finished.

### Diagnostic reports

1. On the OLED main menu, choose **Web Access → Enable** and wait for Web Access to start.
2. Open **Web Access → Connection details** for the hotspot name and password. Join that Wi-Fi network and open <http://192.168.4.1/> in your browser.
3. In the dashboard's **Diagnostic report** section, wait for the first status update, then select **Download diagnostic report** to save `syndetis-diagnostic-report.json`.

The report includes firmware version and uptime, Ethernet initialization and link status, negotiated speed and duplex, wired addressing mode and state, DHCP status and timing, and LLDP/CDP discovery status, counters, neighbor protocol, TTL, age, and expiry. It includes Ethernet and DHCP error details when available. Ping statistics and device wall-clock timestamps are unavailable in the report.

Network identifiers are omitted by default. Select **Include network identifiers** to include available MAC and IP addresses, subnet, gateway and DNS settings, switch, chassis, port and VLAN details, and the PROFINET device inventory. The default PROFINET section contains scan state, count, age, validity, completion, error and drop counters, and aggregate conflict flags. These optional identifiers can reveal network topology when you share the file. Review reports before sharing them.

The report uses the last valid dashboard snapshot and records browser UTC receipt and export times, snapshot age, and whether the data is stale. A failed status poll or a snapshot older than four seconds marks the data stale. You can still download it after disconnecting if the dashboard tab stays open and has received a valid update. Reloading or closing the page discards the cached snapshot.

The OLED **Diagnostic Report** item follows **Settings** in the main menu. It shows the dashboard URL when Web Access is on, asks you to enable Web Access when it is off, and shows **Check Web Access** during startup, shutdown, or an error. Short or held OK returns to the main menu with the item selected. Wi-Fi activation stays in Web Access, and the download happens in the browser.

JSON reports can be opened in a text editor, such as VS Code, or processed with standard JSON tools. On Linux, `python3 -m json.tool syndetis-diagnostic-report.json` prints the report in a readable format.

---

## Hardware – build your own Syndetis

### Bill of materials (current prototype)

| Qty       | Part                          | Specification                               |
| --------- | ----------------------------- | ------------------------------------------- |
| 1         | WT32-ETH01                    | ESP32, 4 MB flash, LAN8720, 10/100 Mbps     |
| 1         | OLED display                  | SH1106, 128×64, I²C, 3.3V                   |
| 3         | Momentary push buttons        | Normally open; UP, DOWN, OK                 |
| 3         | Resistors                     | 10 kΩ, one external pull-up per button      |
| 1         | Power source                  | Regulated 5V USB power bank and leads       |
| 1         | USB-UART adapter              | 3.3V logic; initial flashing and recovery   |
| As needed | Wiring and assembly materials | Jumper wires, breadboard or prototype board |
| 1         | Ethernet patch cable          | For field testing                           |

The USB-UART adapter is a programming accessory and does not need to remain attached during normal use. No custom PCB, enclosure, integrated battery charger, or SD card is required for the current prototype. Component prices vary by supplier and region; this is a parts list rather than a fixed-price kit.

Current GPIO assignments:

| Connection     | GPIO                    |
| -------------- | ----------------------- |
| OLED SDA / SCL | GPIO32 / GPIO33         |
| UP / DOWN / OK | GPIO36 / GPIO39 / GPIO5 |

The OLED address is detected at `0x3C` or `0x3D`; automatic probing expects exactly one responding address. The authoritative pin mapping and board settings are in [`main/board.h`](main/board.h).

### Wiring and assembly (current prototype)

The original design uses a WT32-ETH01, an SH1106 128×64 I²C OLED, three active-low navigation buttons and three external 10 kΩ pull-up resistors. It is powered from a **regulated 5V USB power bank output connected to the board's 5V and GND pins**.

![Original Syndetis three-button wiring overview, retained as a reference](docs/images/wiring_simple.png)

[Open the full-size wiring overview](docs/images/wiring_simple.png)

**OLED connections**

| OLED pin | WT32-ETH01 connection |
| -------- | --------------------- |
| VCC      | 3.3V                  |
| GND      | GND                   |
| SDA      | GPIO32                |
| SCL      | GPIO33                |

**Button connections (active-low)**

Use the following circuit independently for each of the three buttons:

```text
3.3V ──[10 kΩ]──┬── GPIO input
                │
             [BUTTON]
                │
               GND
```

The GPIO connects to the junction between the pull-up resistor and the normally open momentary push button. The resistor connects to the WT32-ETH01's 3.3V rail, not to 5V.

- **Released:** the pull-up holds the GPIO HIGH (3.3V).
- **Pressed:** the button connects the GPIO to GND, making it LOW (0V).
- Use one separate 10 kΩ resistor per GPIO; all three circuits share the board's 3.3V rail and GND.

| Button | GPIO   | External resistor               | Switch connection          |
| ------ | ------ | ------------------------------- | -------------------------- |
| UP     | GPIO36 | 10 kΩ from GPIO36 to board 3.3V | GPIO36 to GND when pressed |
| DOWN   | GPIO39 | 10 kΩ from GPIO39 to board 3.3V | GPIO39 to GND when pressed |
| OK     | GPIO5  | 10 kΩ from GPIO5 to board 3.3V  | GPIO5 to GND when pressed  |

Each GPIO input should be held HIGH through its own **10 kΩ pull-up to the WT32-ETH01's 3.3V rail** and pulled LOW by its button when pressed. The three buttons share a common GND return. **Do not connect 3.3V directly to GND when a button is pressed.** GPIO36 and GPIO39 require external pull-ups; the firmware also disables internal pulls for all three buttons.

**Power connections**

| Power-bank output | WT32-ETH01 connection |
| ----------------- | --------------------- |
| Regulated +5V     | 5V pin                |
| 0V / negative     | GND pin               |

**Important:** Check the actual WT32-ETH01 module pin labels before making connections; the diagram is a simplified overview, not a pin-position-accurate schematic. Use only a suitable regulated 5V power source on the 5V input, and verify polarity and common ground before powering on. Never apply 5V to a GPIO or the 3.3V rail. GPIO5 is a boot-strapping pin on the ESP32; avoid holding OK during reset or power-up. The present prototype uses a power bank; it has no integrated battery charging circuit.

This is still prototype hardware; a custom PCB and enclosure are potential future improvements.

### First installation and smoke test

1. With power disconnected, assemble the OLED and three buttons using the wiring tables above.
2. Obtain the [current firmware release](https://github.com/theo79/Syndetis/releases/tag/v0.7.0) or build the firmware from source as described below.
3. Use a 3.3V-logic USB-UART adapter and follow [`RESTORE_USB.md`](RESTORE_USB.md) and the release documentation for initial flashing. A raw OTA application image alone is not a complete blank-device installation.
4. After flashing, boot normally with the programming strap released. Check that the OLED displays the main menu and that all three buttons respond.
5. Connect to a known working Ethernet port. Check **Link & IP**, then **Switch Info** if the connected equipment advertises LLDP/CDP.
6. On an authorized test network, run DHCP and ping as appropriate, then release the active IPv4 configuration.
7. Enable Web Access, open the dashboard, download a diagnostic report, and disable Web Access when finished.

---

## Building from source

The firmware is written in C and targets **ESP32** using **ESP-IDF v6.1**, pinned to SDK commit:

`fff9895c82d744c7237be8847347bdd1b07c6643`

Install and activate the appropriate ESP-IDF environment, then run from the repository root:

```bash
idf.py -B build-final build
python3 scripts/verify_build.py build-final
```

The application image is generated at `build-final/Syndetis.bin`.

Linux setup and dependencies are described in [`LINUX_SETUP.md`](LINUX_SETUP.md). On Windows, use an ESP-IDF terminal and the available Python command (`python` or `py -3` instead of `python3`, if needed).

For initial flashing, partition-layout changes, or USB recovery, follow [`RESTORE_USB.md`](RESTORE_USB.md) and the release documentation rather than flashing an old factory image over the current OTA layout.

### Tests

The project contains C host tests, Python verification, Node.js checks, and browser-based tests for the dashboard and updater. With the required toolchain and dependencies installed:

```bash
npm ci --ignore-scripts
npx playwright install chromium
python3 scripts/run_tests.py
python3 scripts/run_ota_crypto_tests.py --idf-path "$IDF_PATH"
python3 tests/ota_identity_test.py --idf-path "$IDF_PATH"
```

See the [v0.7.0 release manifest](docs/v0.7.0-release.md) for build and image verification and the [v0.5.2 release manifest](docs/RELEASE_MANIFEST.md) for historical results.

---

## Firmware updates

On the device, open **Settings → Firmware Update** and use one of the following addresses while update mode is active:

| Connection                          | Update page                      |
| ----------------------------------- | -------------------------------- |
| Device Wi-Fi hotspot                | `http://192.168.4.1:8080/update` |
| Ethernet (after IPv4 is configured) | `http://<device-ip>:8080/update` |

Upload a trusted, **strictly newer** Syndetis application `.bin` image. The firmware uses two OTA application slots, image validation, and trial-boot rollback.

Download `Syndetis-v0.7.0.bin` and its SHA-256 checksum file from the [current stable release](https://github.com/theo79/Syndetis/releases/tag/v0.7.0).

**Important:** Updates use HTTP without transport encryption or cryptographic authentication of the firmware author. Only use trusted images, a controlled local connection, and stable power during an update. USB recovery details are in [`RESTORE_USB.md`](RESTORE_USB.md).

---

## My alternative version

This is my rotary encoder version of [theo79/Syndetis](https://github.com/theo79/Syndetis). An HW-040 encoder module takes the place of the three navigation buttons and their external resistors, and I've tested it on the `ESP32-ETH01 V1.4` board shown below. The original version and its hardware instructions are above.

### What's different in this fork

Most of this README is still the original project's documentation. My changes are about building the firmware with PlatformIO, getting it onto my own hardware, and one addition to the firmware itself: a rotary encoder can be fitted instead of the three buttons. The original three-button implementation is still there. An unmodified `idf.py` build selects it, and this fork's PlatformIO default selects my encoder build.

| Area             | Original project               | This fork                                   |
| ---------------- | ------------------------------ | ------------------------------------------- |
| Build            | `idf.py` with ESP-IDF v6.1     | Adds `platformio.ini`; `idf.py` still works |
| SDK commit check | Enforced in `CMakeLists.txt`   | Skipped for PlatformIO builds, with warning |
| Board            | WT32-ETH01                     | `ESP32-ETH01 V1.4` clone, same pinout       |
| Flashing         | `esptool` via `RESTORE_USB.md` | `pio run -t upload` over USB-UART           |
| Board docs       | Simplified wiring overview     | Photos, pinout and flashing diagrams        |
| Input            | UP / DOWN / OK buttons         | Buttons, or a rotary encoder as an option   |
| Updates          | Browser upload page            | Adds `pio run -t ota` to the same page      |
| Firmware         | v0.7.0                         | v0.7.1, encoder option added                |

PlatformIO bundles ESP-IDF v6.1.1 instead of the pinned v6.1 commit, so anything I build this way is a development build. The details are in [Editing and building in VSCode with PlatformIO](#editing-and-building-in-vscode-with-platformio).

### Buttons or a rotary encoder

The original design uses three push buttons, each with its own 10 kΩ pull-up. I built mine with an HW-040 rotary encoder module instead (the same thing as a KY-040), because it's one part, it needs no resistors and a knob suits scrolling through menus. Both are supported from the same source, and the choice is one line in [`main/board.h`](main/board.h):

```c
#define BOARD_INPUT INPUT_BUTTONS   // or INPUT_ENCODER
```

`INPUT_BUTTONS` is the default, so an `idf.py` build with nothing changed gives the original three-button firmware. The two options use the same three GPIOs and the menus don't know the difference: the encoder code produces the same UP, DOWN, OK and BACK events the buttons do.

| `BOARD_INPUT`   | GPIO36     | GPIO39      | GPIO5      | Source files                   |
| --------------- | ---------- | ----------- | ---------- | ------------------------------ |
| `INPUT_BUTTONS` | UP button  | DOWN button | OK button  | `buttons.c`, `button_logic.c`  |
| `INPUT_ENCODER` | Encoder DT | Encoder CLK | Encoder SW | `encoder.c`, `encoder_logic.c` |

With PlatformIO there's no need to edit `board.h`, because each option has its own environment:

| Environment          | Input hardware     | Build command                   |
| -------------------- | ------------------ | ------------------------------- |
| `wt32-eth01`         | Three push buttons | `pio run -e wt32-eth01`         |
| `wt32-eth01-encoder` | Rotary encoder     | `pio run -e wt32-eth01-encoder` |

A plain `pio run` builds whatever `default_envs` names in `platformio.ini`. In this fork that's `wt32-eth01-encoder`, because that's what my unit has. Change it if yours has buttons.

The [original button wiring](#wiring-and-assembly-current-prototype) is above; my encoder wiring follows in [Wiring it as a working unit](#wiring-it-as-a-working-unit). The firmware's **Device Info** page lists the input pins for whichever option was built, which is a quick way to check what's on a board.

### Parts for my alternative build

| Qty       | Part                          | Specification                               |
| --------- | ----------------------------- | ------------------------------------------- |
| 1         | ESP32-ETH01 V1.4              | Tested WT32-ETH01 clone; no USB socket      |
| 1         | OLED display                  | SH1106, 128×64, I²C, 3.3V                   |
| 1         | Rotary encoder module         | HW-040 / KY-040 with push switch            |
| 1         | Power source                  | Regulated 5V USB power bank and leads       |
| 1         | USB-UART adapter              | 3.3V logic; initial flashing and recovery   |
| As needed | Wiring and assembly materials | Jumper wires, breadboard or prototype board |
| 1         | Ethernet patch cable          | For field testing                           |

The module supplies the CLK and DT pull-ups, so this build needs no separate buttons or resistors.

### Navigation with the rotary encoder

On a unit built with the rotary encoder, turning takes the place of UP and DOWN: clockwise moves down the list and anticlockwise moves up. Press the knob to select, and hold it for approximately 500 ms to go back. In the numeric editors clockwise increases the value, and turning quickly steps it five at a time, which stands in for button repeat.

### The board I'm using

| Top | Underside, with the pin labels |
| :---: | :---: |
| <img src="docs/images/wt32-eth01-top.jpg" alt="Top of the ESP32-ETH01 V1.4 board" width="380"> | <img src="docs/images/wt32-eth01-bottom.jpg" alt="Underside of the ESP32-ETH01 V1.4 board showing the pin labels" width="380"> |

My board is sold as a WT32-ETH01 but is marked `ESP32-ETH01 V1.4` on the underside. It has an ESP32 module, a LAN8720 Ethernet PHY with a 50 MHz oscillator, and an RJ45 socket. There's no USB socket and there are no BOOT or RESET buttons, so the first firmware goes on through a USB-UART adapter.

The pin labels are only printed on the underside, and three of the pins Syndetis needs aren't labelled with GPIO numbers. GPIO32 is printed as `CFG`, GPIO33 as `485_EN` and GPIO5 as `RXD`. `RXD` is not the same pin as `RX0`: `RX0` and `TX0` are the programming UART.

![ESP32-ETH01 V1.4 pinout for the tested rotary encoder build](docs/images/wt32-eth01-pinout.png)

The pinout shows the board component side up, with the antenna at the top and the RJ45 socket at the bottom. Each header has 13 pins.

### Flashing it for the first time

![USB-UART flashing connections for the ESP32-ETH01 V1.4 tested with the rotary encoder build](docs/images/wt32-eth01-flashing.png)

The adapter must use 3.3V logic on TX and RX. USB goes to the adapter, because the board has no socket of its own.

| USB-UART adapter | Board pin | Notes                                  |
| ---------------- | --------- | -------------------------------------- |
| TX               | `RX0`     | Crossed over                           |
| RX               | `TX0`     | Crossed over                           |
| GND              | `GND`     | Any of the board's GND pins            |
| 5V               | `5V`      | Or power the board from the power bank |
| –                | `IO0`     | Jumper to the `GND` pin beside it      |

1. With the board unpowered, fit the `IO0` to `GND` jumper and wire up the adapter.
2. Power the board. If it was already powered, tap `EN` to `GND` for a moment to reset it into the ROM bootloader.
3. Upload from the repository root:

    ```bash
    pio run -e wt32-eth01-encoder -t upload
    ```

4. Remove the `IO0` jumper. `IO0` is also the input for the PHY's 50 MHz clock, so Ethernet won't work with anything left connected to it.
5. Tap `EN` to `GND` again, or cycle the power, and the board boots into Syndetis.

If the upload can't connect, the board almost certainly isn't in the bootloader, so check the jumper and reset it again. Swapped TX and RX is the other usual cause. The same wiring without the jumper gives a serial console at 115200 baud with `pio device monitor`.

### Wiring it as a working unit

Once it's flashed, the adapter comes off and the board needs an OLED, an input device and 5V power. My unit has the rotary encoder, so that's what this table shows, written against the labels actually printed on my board. For the three-button build, `IO36`, `IO39` and `RXD` go to the UP, DOWN and OK buttons instead, as described in [Wiring and assembly](#wiring-and-assembly-current-prototype) above.

![Tested rotary encoder build with the ESP32-ETH01 V1.4 board, SH1106 OLED and 5V power bank](docs/images/wiring_simple_encoder.png)

[Open the full-size encoder wiring overview](docs/images/wiring_simple_encoder.png)

This is the original overview adapted for my `ESP32-ETH01 V1.4` board, which has no USB socket. It shows what connects to what, so use the [board pinout](docs/WT32-ETH01.md#pin-labels-and-what-syndetis-uses) to find the physical pins.

| Part           | Connects to board pin | GPIO   | Notes                            |
| -------------- | --------------------- | ------ | -------------------------------- |
| OLED VCC       | `3V3`                 | –      | 3.3V, not 5V                     |
| OLED GND       | `GND`                 | –      |                                  |
| OLED SDA       | `CFG`                 | GPIO32 |                                  |
| OLED SCL       | `485_EN`              | GPIO33 |                                  |
| Encoder CLK    | `IO39`                | GPIO39 | Module has its own 10 kΩ pull-up |
| Encoder DT     | `IO36`                | GPIO36 | Module has its own 10 kΩ pull-up |
| Encoder SW     | `RXD`                 | GPIO5  | Firmware enables the pull-up     |
| Encoder +      | `3V3`                 | –      | 3.3V, not 5V                     |
| Encoder GND    | `GND`                 | –      |                                  |
| Power bank +5V | `5V`                  | –      | Regulated 5V only                |
| Power bank 0V  | `GND`                 | –      |                                  |

The module's header is marked `CLK`, `DT`, `SW`, `+` and `GND`. It takes five wires and no extra resistors.

All three signals are active-low. CLK and DT idle HIGH through the module's own 10 kΩ pull-ups and pulse LOW one after the other as the knob turns, and the order tells the firmware which way it went. GPIO36 and GPIO39 are input-only pins with no internal pull-ups, so those two resistors on the module are doing real work. **Connect `+` to the 3.3V rail, not to 5V**, otherwise the pull-ups put 5V on the GPIOs.

The SW pull-up position is left empty on most of these modules, so the firmware enables the ESP32's internal pull-up on GPIO5. A bare encoder without the carrier board needs a 10 kΩ resistor from each of CLK and DT to 3.3V.

If the menu moves the wrong way for your module, swap the CLK and DT wires or set `ENCODER_REVERSE` to 1 in [`main/board.h`](main/board.h).

**Power and reset**

Use a regulated 5V power bank on the board's `5V` and `GND` pins. OLED VCC and encoder `+` use `3V3`. GPIO5 is a boot-strapping pin, so avoid pressing the encoder knob during reset or power-up. Check physical positions against the pinout before powering on. This prototype has no integrated battery charging circuit.

There's a longer write-up of the board in [docs/WT32-ETH01.md](docs/WT32-ETH01.md).

### Encoder installation and smoke test

1. With power disconnected, wire the OLED, encoder and power bank using the table above.
2. Build and upload the `wt32-eth01-encoder` environment using the USB-UART procedure above.
3. Remove the `IO0` jumper and reset without pressing the encoder knob. Check that the OLED displays the main menu.
4. Turn the knob in both directions, press to select and hold for approximately 500 ms to go back. Check numeric editing and faster turns.
5. Complete the Ethernet, DHCP/ping and web dashboard checks in the [original smoke test](#first-installation-and-smoke-test).

### Editing and building in VSCode with PlatformIO

I do my day-to-day editing in VSCode with PlatformIO, so the repository also carries a `platformio.ini`. It wraps the same ESP-IDF project without moving anything: the sources stay in `main/`, and `idf.py` builds work exactly as before. There are two environments, `wt32-eth01` for the three-button build and `wt32-eth01-encoder` for the rotary encoder, and `default_envs` in `platformio.ini` decides which one a plain build uses (see [Buttons or a rotary encoder](#buttons-or-a-rotary-encoder)). Open the folder in VSCode with the PlatformIO extension installed and they're picked up automatically, or build from a terminal:

```bash
pio run
```

To flash a board over USB-UART, wire it up as shown in [Flashing it for the first time](#flashing-it-for-the-first-time) and run `pio run -t upload`.

The output lands in `.pio/build/<environment>/`. The first build downloads the pioarduino `espressif32` platform (release `61.04.00`) and the `espressif/lan87xx` component, so it takes a while.

One difference matters. That platform bundles ESP-IDF v6.1.1 as a packaged copy, so the pinned SDK commit check in `CMakeLists.txt` is skipped for PlatformIO builds and CMake prints a warning saying so. Treat PlatformIO builds as development builds. Release images should still come from `idf.py` against the pinned commit, followed by `scripts/verify_build.py`.

### Uploading from PlatformIO

For my own builds I skip the browser and upload from the command line. `scripts/pio_ota.py` adds an `ota` target that sends the built image to the same update page.

1. Raise `PROJECT_VER` in `CMakeLists.txt`. The device refuses anything that isn't a higher `x.y.z` than the version it's running.
2. On the device, open **Settings → Firmware Update**. The Wi-Fi hotspot is off until you do this. The OLED then shows the `Syndetis-XXXX` network name and its password, and the device accepts an upload for about three minutes.
3. Join that hotspot from the computer. No Ethernet cable is needed.
4. Build and upload:

    ```bash
    pio run -e wt32-eth01-encoder -t ota
    ```

The device verifies the image, reboots into it, and rolls back by itself if the new firmware doesn't come up properly. To update over Ethernet instead, set `custom_ota_host` in `platformio.ini` to the device's address, or set `SYNDETIS_OTA_HOST` for a single run.

Use `pio run -e wt32-eth01 -t ota` to upload the original three-button build instead. All of this only works once the board is running Syndetis with working buttons or encoder, because step 2 needs the menu. A blank board, or one with no working input, still has to be flashed through the USB-UART adapter as described in [docs/WT32-ETH01.md](docs/WT32-ETH01.md).

---

## Project status

**v0.7.0** is the current stable firmware following the project owner's November 27, 2026 field acceptance on a Siemens SIMATIC S7-1200 test setup. **v0.6.0**, the previous stable release, introduced browser JSON diagnostic reports and the OLED Diagnostic Report screen.

- [Current stable release – v0.7.0](https://github.com/theo79/Syndetis/releases/tag/v0.7.0)
- [Changelog](CHANGELOG.md)
- [v0.7.0 release manifest](docs/v0.7.0-release.md)
- [v0.7.0 field acceptance](docs/v0.7.0-field-acceptance.md)
- [Historical v0.5.2 release manifest](docs/RELEASE_MANIFEST.md)
- [Historical v0.5.2 field acceptance results](docs/FINAL_FIELD_ACCEPTANCE.md)
- [Reliability report](docs/FINAL_RELIABILITY_REPORT.md)

## Syndetis V2 – future direction

The goal remains the same: **quick, easy, informative Ethernet diagnostics**. The next hardware generation should keep everyday field tasks simple, even if more advanced features become available.

| Area | Direction |
| --- | --- |
| Interface | Small OLED + browser dashboard, or screenless device + browser dashboard |
| Portable power | Integrated battery and charging |
| Ethernet | Researching 10/100/1000 Mbps link negotiation, including modular Ethernet hardware alongside an ESP32-based controller |
| Data logging | Optional local storage or SD card logging under consideration |
| Cable diagnostics | Exploring VCT/TDR capabilities where supported by the selected hardware |
| Mechanical design | More compact, field-friendly assembly and enclosure |

Both interface concepts use the browser dashboard. No dedicated native mobile application is planned.

V2 is in the research and design stage. No hardware platform, final feature set, price, or release date has been selected. Gigabit link negotiation is a research goal, not a promise of gigabit throughput. Affordability, component availability, power consumption, and ease of replication will guide hardware selection. The current WT32-ETH01 version remains usable independently of this roadmap.

## Feedback and contributions

This remains a personal project and a work in progress. Contributions and suggestions grounded in real troubleshooting needs are welcome. If you build Syndetis or use it in the field, feedback about your hardware, use case, and practical limitations is especially helpful.

For questions, feedback, or collaboration regarding Syndetis:

**Email:** projects.theo79@gmail.com

You can also open a [GitHub Issue](https://github.com/theo79/Syndetis/issues) for bug reports, feature requests, or technical discussions. Remove sensitive network information before posting diagnostic reports publicly.

## License

Syndetis source code is released under the **MIT License**. See [LICENSE](LICENSE).
