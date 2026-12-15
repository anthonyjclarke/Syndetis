# My WT32-ETH01 board and how to flash it

This is the board I tested with the Syndetis rotary encoder build (`wt32-eth01-encoder`) and an HW-040 module. It's sold as a WT32-ETH01, although mine is a clone marked `ESP32-ETH01 V1.4` on the underside. It has no USB socket and no BOOT or RESET buttons, so getting the first firmware onto it takes a USB-UART adapter and a jumper wire. I wrote this page so I don't have to work the pin labels out again next time.

---

## The board

![Top of the ESP32-ETH01 V1.4 board, showing the ESP32 module, LAN8720 PHY and RJ45 socket](images/wt32-eth01-top.jpg)

The component side carries the ESP32 module on the left, the LAN8720 Ethernet PHY and its 50 MHz oscillator in the middle, and the RJ45 socket on the right. The three small LEDs near the lower header are marked `RXD`, `TXD` and `POWER`. The jack on my board is a HULYN `HRK1-1B72F09-39A1BB-1R`.

![Underside of the ESP32-ETH01 V1.4 board, showing the pin labels](images/wt32-eth01-bottom.jpg)

The pin labels are only printed on the underside, which is awkward once the board is sitting in a breadboard. The second photo is the board flipped top to bottom, so the antenna is still on the left but the two header rows have swapped places.

---

## Pin labels and what Syndetis uses

![ESP32-ETH01 V1.4 physical pinout for the tested rotary encoder build](images/wt32-eth01-pinout.png)

The diagram shows the board component side up, rotated clockwise from the top photo so the antenna is at the top and the RJ45 socket at the bottom. Each header has 13 pins. The callouts show my encoder connections, and the same three GPIOs take the original buttons instead, as listed below.

The catch is that three of the pins Syndetis needs aren't labelled with GPIO numbers. `CFG` is GPIO32, `485_EN` is GPIO33 and `RXD` is GPIO5. `RXD` is not the same pin as `RX0`: `RX0` and `TX0` are the programming UART, whilst `RXD` and `TXD` are GPIO5 and GPIO17.

| Board label | GPIO   | Syndetis use                             |
|:------------|:-------|:-----------------------------------------|
| `CFG`       | GPIO32 | OLED SDA                                 |
| `485_EN`    | GPIO33 | OLED SCL                                 |
| `IO36`      | GPIO36 | UP button, or encoder DT                 |
| `IO39`      | GPIO39 | DOWN button, or encoder CLK              |
| `RXD`       | GPIO5  | OK button, or encoder SW (push switch)   |
| `3V3`       | –      | OLED VCC, button pull-ups or encoder `+` |
| `5V`        | –      | Power in from the power bank             |
| `GND`       | –      | OLED GND, input returns, power return    |
| `TX0`       | GPIO1  | Flashing and serial monitor              |
| `RX0`       | GPIO3  | Flashing and serial monitor              |
| `IO0`       | GPIO0  | Held to GND to flash, Ethernet clock in  |
| `EN`        | –      | Reset when tapped to GND                 |

The firmware side of this mapping lives in [`main/board.h`](../main/board.h). The three input pins go either to the original UP, DOWN and OK buttons, each with a 10 kΩ pull-up to 3V3, or to a rotary encoder module, which is what I fitted. The firmware is built for one or the other with `BOARD_INPUT` in `board.h`; the README covers that under [Buttons or a rotary encoder](../README.md#buttons-or-a-rotary-encoder). The full wiring for my OLED and encoder is in [Wiring it as a working unit](../README.md#wiring-it-as-a-working-unit), and the [original three-button wiring](../README.md#wiring-and-assembly-current-prototype) is further up the README.

`IO0` does two jobs. At reset it selects the bootloader, and in normal running it's the input for the PHY's 50 MHz clock (`BOARD_ETH_CLOCK_INPUT` in `board.h`). Leave nothing connected to it once the board is flashed.

---

## Connecting it for the first flash

![USB-UART flashing connections for the ESP32-ETH01 V1.4 tested with the rotary encoder build](images/wt32-eth01-flashing.png)

The adapter must use 3.3V logic on TX and RX. It takes four connections to the adapter, plus the `IO0` to `GND` jumper. USB goes to the adapter, because the board has no socket of its own.

| USB-UART adapter | Board pin | Notes                                    |
|:-----------------|:----------|:-----------------------------------------|
| TX               | `RX0`     | Crossed over                             |
| RX               | `TX0`     | Crossed over                             |
| GND              | `GND`     | Any of the board's GND pins              |
| 5V               | `5V`      | Or power the board from the power bank   |
| –                | `IO0`     | Jumper to the `GND` pin beside it        |

`IO0` and a `GND` pin sit next to each other on the right-hand header in the diagram, so a single short jumper between them does the job. I power the board through its `5V` pin, either from the adapter's 5V output or from the power bank with the grounds joined. I wouldn't rely on an adapter's 3.3V pin to run the ESP32 and the Ethernet PHY together.

---

## Flashing with PlatformIO

1. With the board unpowered, fit the `IO0` to `GND` jumper and wire up the adapter as above.
2. Power the board. If it was already powered, tap `EN` to `GND` for a moment to reset it. It's now waiting in the ROM bootloader.
3. Check the adapter has shown up, then upload:

   ```bash
   pio device list
   ```

   ```bash
   pio run -t upload
   ```

4. When the upload finishes, remove the `IO0` jumper.
5. Tap `EN` to `GND` again, or cycle the power. The board boots into Syndetis and the OLED shows the splash screen followed by the main menu.

The upload from PlatformIO writes the bootloader, the partition table and the application, so it's a complete install on a blank board. If the upload fails to connect, the board almost certainly isn't in the bootloader: check the jumper and reset it again. Swapped TX and RX is the other usual cause.

The same wiring minus the jumper gives a serial console at 115200 baud:

```bash
pio device monitor
```

Once Syndetis is running, later updates can go over Wi-Fi or Ethernet from **Settings → Firmware Update**, so the adapter only comes back out for recovery. With the device in that mode and the computer on its hotspot, `pio run -t ota` uploads the build without opening a browser; the steps are in the [README](../README.md#uploading-from-platformio). PlatformIO builds are development builds, as explained in the README. For release images and the saved recovery sets, follow [`RESTORE_USB.md`](../RESTORE_USB.md) instead.
