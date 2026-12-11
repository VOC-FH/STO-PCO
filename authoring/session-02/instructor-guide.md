# Session 2 · Prepare the fixtures and rehearse

Meet Tuesday, 15 December 2026, 13:00–15:25. Use the [clock plan](../../planning/special-topics.md#sto-session-02) and
[parts list](../../planning/parts-session-02.md). Keep a clear, powered-off
breadboard with common rails ready before the practical blocks. Pairs take
the kit home. Work is due Fri 8 Jan 2027, 23:59 (Europe/Vienna).

## Core routes and timing

Allow about one minute per simple action and two minutes for the whole
close-monitor, build, upload and monitor cycle. Count each actual wire action
once. Allow 30 seconds each for single-line setting edits and saves in Exercises 2.2 and 2.4. A group that completes the core early chooses a ☀ trial.

| Exercise | Simple actions | IDE cycles | Estimated | Slot |
| --- | ---: | ---: | ---: | ---: |
| 2.1 · Wire the LDR, check voltage and calibrate at the default window | 24 | 2 | 28 min | 30 min |
| 2.2 · Read lux, provoke NACK and restore the address | 15–17 + 4 quick edits/saves | 3 | 23–25 min | 25 min |
| 2.3 · Read VersionReg and a course tag UID | 12 | 1 | 14 min | 15 min |
| 2.4 · Compare UART rates and restore reception | 7 + 4 quick edits/saves (GPS), 5 + 6 (loopback) | 3 | 14–15 min | 15 min |

Exercise 2.2 starts from e06-i2c and works with the BH1750 alone in room light. An existing
LDR divider adds its index without another build or wiring action. The
resistance measurement, three-level comparison and open-SDA test are optional in class.
Exercise 2.3 ends with the RC522 selected and the UID visible. Leave it
connected for Exercise 2.4. UART uses GPIO26 for RX and GPIO25 for the optional
loopback TX, separate from the reader's GPIO5/18/19/23/27. Both modules use
the same 3V3 and GND rails. The GPS and lettered loopback routes share one
numbered sequence. A pair joining at UART can start with the prepared rails
and either source. Keep both projects available locally before class. First-time toolchain
downloads, port recovery, switching after a failed fixture and the live
checks are outside these nominal timings.

## Toolchains

PlatformIO uses espressif32 6.4.0 with Arduino-ESP32 2.0.11. Arduino IDE uses
esp32 by Espressif Systems 2.0.11 with ESP32 Dev Module. The SPI starter uses
MFRC522 1.4.12 in both. Wire, SPI and HardwareSerial come with the core.
The monitor uses 115200 baud. GPS and loopback transmit at 9600 Bd, 8N1.

## ADC range

Espressif specifies 150–2450 mV as the effective measurement range at 12 dB
attenuation on the ESP32, with reduced accuracy above it before saturation
near 3.1 V, so this course uses 200–2400 mV. The pinned core calls this
attenuation setting ADC_11db. The illustrative 5516 curve uses a nominal
8 kΩ at 10 lx and an exponent of 0.5. Measure the actual kit rather than
using the model points as calibration anchors.

## DAC output, LED load and ADC self-test

The classic ESP32 has two 8-bit DAC outputs on GPIO25 and GPIO26. The ideal
voltage is code × Vref / 255. VDD3P3_RTC is the reference and the measured
board supply is the lab approximation. The pinned Arduino-ESP32 2.0.11
core writes one code per `dacWrite(pin, value)` call. Espressif documents
7–11 µs as the usual duration of its ESP-IDF one-shot call on the classic
ESP32. That figure is for the IDF API, not a loaded-output settling spec
or a guaranteed Arduino update rate. The classic ESP32 and ESP32-S2 have
two 8-bit DACs; S3 and C-series have no built-in DAC. Newer ESP32-S31 devices
also have DAC hardware, outside the course core and hardware.
[ESP32 datasheet §4.9.2](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=44),
[ESP-IDF classic DAC guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/dac.html#overview),
[Arduino-ESP32 dacWrite](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/dac.html#dacwrite),
[pinned implementation](https://raw.githubusercontent.com/espressif/arduino-esp32/2.0.11/cores/esp32/esp32-hal-dac.c),
[ESP32-S31 datasheet](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf#page=81).

The ESP32 datasheet describes the resistor string and buffer. Its DAC
section gives neither a guaranteed DAC drive current nor a specified
output resistance. The digital GPIO drive table does not rate this
analogue output. Use a high-impedance control input for an actual LED
driver. Use the fixed 1 kΩ resistor with the kit's red LED for the class
trial and the home assignment. At 3.30 V the eight assigned codes 220–248
model 2.847–3.209 V before load. With a 2.0 V forward-drop estimate, the
ideal 1 kΩ branch would take about 0.85–1.21 mA before DAC droop.
These are model currents. Compute the measured current from the resistor
drop and quote the output resistance as an estimate at that code and
load. Use the same board, supply, meter and code for both readings.

Rehearse the fixed-code run and the two-second sweep with the issued red
LED, including codes 220 and 248. Check visible glow and repeatable sag.
If the drop cannot be resolved, demonstrate recording the meter's
resolution and the raw readings. Check 330 Ω separately before suggesting
it in class. Omit that option if the loaded voltage, sensitivity or
repeatability deteriorates. The home task always uses 1 kΩ.

For the ADC self-test, isolate the LDR tap from GPIO34 and bridge GPIO25
to GPIO34. Use measured supply in `SUPPLY_MV`. Check the 20 ms delay, the
transition from 255 to 0 and the discrepancies at both ends. Confirm
range flags outside 200–2400 mV. With the optional meter route, verify
that a three-second interval lets the meter settle at code 128. Restore
`DAC_MODE = DacMode::OFF`, `DAC_HOLD_CODE = -1`, `REPORT_MS = 200`, `WINDOW = 1`
and the divider. The self-test remains an optional diagnostic.

## Bench rehearsal

1. Check kit counts and fit the module headers before class.
2. Check three trimmer positions against the meter on GPIO34.
3. Check covered and lamp readings with a 5516 and the fixed 10 kΩ resistor.
4. Repeat with the 5506 and 5528 alternatives using the same resistor.
   Prefer ordered 5516s when available. Choose lamp distance and partial
   covering to keep both calibration points in the 200–2400 mV exercise range.
5. Check the tap fault. Open the link between the LDR and ADC rows while
   leaving the 10 kΩ and 100 nF at GPIO34. The resistor should pull the node
   low and the log should show INVALID_RANGE.
6. Verify GY-302 markings, headers, ADDR low and address 0x23. With USB out
   and the module isolated, measure SDA–VCC and SCL–VCC in resistance mode.
   About 4.7–10 kΩ on both means pull-ups are populated on that rail. An
   open reading on a module with a regulator may hide pull-ups on its
   output rail. Identify that rail before adding anything. Fit two 4.7 kΩ
   to 3V3 only when the module lacks pull-ups. Mark each kit that needs
   the external pair so students can wire it during the core.
7. Rehearse NACK at 0x5C and BUS_ERROR with SDA removed. Verify 0 lx can
   be reported with OK. The ESP32 enables internal pull-ups, so its idle
   line voltage cannot establish whether the module has pull-ups.
8. Check the RC522 at 3.3 V only. Identify its SDA marking as SPI CS.
   Read VersionReg and verify the actual course tag UID. The NXP values are
   0x91 and 0x92. Record the module's value if it differs.
9. Check cold boot and upload with RC522 wired. GPIO5 is a reset strap for
   SDIO slave timing and has a default pull-up. A normal RC522 CS input
   should leave the strap high. Verify the actual breakout does not pull
   it low at reset. GPIO0/GPIO2 boot and GPIO12 flash-supply straps are unused
   by this circuit. Hold the wired CS high in the wrong-CS experiment.
10. Verify the issued GT-U7 carrier operates from the 3V3 positive
    breadboard rail with its antenna fitted. Connect VCC to that rail and
    GND to the negative rail with two M–F leads. Before attaching TXD to
    GPIO26 with F–F, confirm it is a 3.3 V logic signal. Use loopback for
    a carrier that fails those checks. The module datasheet does not
    establish the input supply rating of every breakout variant. With both
    breakouts attached, measure each module’s supply and confirm both share
    the 3V3 and GND rails. Rehearse Exercise 2.3's wrong-CS trial before
    the UART fixture is added. Then leave the reader wired and verify GPS
    or loopback reception after uploading e07-uart.
11. Confirm the GT-U7 emits indoor NMEA with no fix. Try bad baud, restored
    baud and open TXD. At wrong baud look for ok to stop rising and junk
    to increase. Record when the UART hardware rejects all bytes.
    Rehearse the same trials with the GPIO25 to GPIO26 loopback. Leave
    the GPS receiver's RXD unconnected. The Nth checksum-result line carries
    the exact cumulative junk count for Assignment 2.4. The one-second status
    counters are useful during the wrong-baud trial.
12. Test the optional local position display on checksum-valid RMC records.
    Use SHOW_POSITION=false for every submitted log. Use only the course
    badge or fob for UID evidence.
13. Prepare the shared two-channel scope with 10× probes, short grounds,
    common ESP32 ground, I2C 30–70% rise cursors, SPI CS falling-edge trigger
    and UART start-bit falling-edge trigger. For the SPI demo, use CH1
    on GPIO5 (CS) and CH2 on GPIO18 (SCK), with a falling-edge trigger on
    CH1. Check that the VersionReg read clocks bytes while CS is LOW.
    Rehearse switching modes.
14. Time both partners' live checks. Record actual fixture results and any
    pacing change separately from the deck's calculated expectations.

Hardware checks above are rehearsal items.

## Optional instructor bus demonstrations

Use a separate prepared station or clear it between demos. The extra modules,
jumpers and pull-ups are instructor stock. The pair kit and assignments stay
on the single-module paths. Rehearse both demonstrations before offering them.

| Demo | Extra parts beyond a one-module fixture | Setup and expected result |
| --- | --- | --- |
| Two I2C addresses | One GY-302, five M–F leads and two 4.7 kΩ resistors if the fixture has no fitted pair | With USB out, connect the second breakout to the same 3V3, ground, SDA and SCL nodes. Tie its ADDR to its specified logic supply for HIGH and the first ADDR to ground for LOW. Use one effective pull-up pair, checking the module rails and equivalent resistance first. Open the unmodified e06-i2c monitor and press RST. Expect ACK 0x23 and ACK 0x5C in one scan. The selected measurement address still controls which lux reading is reported. |
| Two SPI selects | One RC522, a fan-out breadboard with 22 M–F leads for the complete two-reader fixture, and two 10 kΩ pull-ups for select lines | With USB out, share 3V3 and ground. Use a separate breadboard strip for each shared SCK, MOSI, MISO and RST signal and each CS. Keep reader A's CS at GPIO5 and wire B's CS to GPIO32. Bias each CS HIGH at 3V3 with its own 10 kΩ resistor, including while the controller boots. Recheck the GPIO5 strap and both modules' deselected MISO. Use the e07-spi constant CS_PIN = 5 for A and CS_PIN = 32 for B, leaving WIRED_CS = 5 so A is held HIGH in the second run. Upload between runs and present the tag at the newly selected reader. Verify a plausible VersionReg and UID on each run. Restore the starter setting after the demo. |

The pin table lists GPIO33 as the example select for CS C. The two-reader demo uses GPIO5 and GPIO32 for CS A and CS B.

For the I2C selection example, assume a ready target and unique addresses.
The 7-bit general-call address 0x00 is an exception. More than one target can
acknowledge it if they implement general-call support.
[NXP UM10204 §3.1.13](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=16).

A module that drives MISO while deselected corrupts the other target's reply.
Test every two-reader selection case. First check each breakout alone.
Then try A selected with B idle, B selected with A idle and both idle.
Verify MISO releases in the idle case, including on boards with buffers or
level shifters. Scope both selects at startup and during reads to check that
the both-LOW case never occurs. Daisy-chain SPI exists and is outside this
demo's scope.
[Analog Devices SPI reference](https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html).

The wrong-CS starter biases MISO LOW, so a released line should sample as
0x00. With HIGH bias it would sample as 0xFF. Floating MISO has no defined
readback. Neither idle byte is an SPI acknowledgement or proof of the cause.
A plausible VersionReg distinguishes a selected reader in the demo.
[ESP-IDF GPIO pulls](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html),
[wrong-CS starter](firmware/e07-spi/src/main.cpp),
[NXP MFRC522 VersionReg](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf#page=66).
The demonstrations use expected results.

## Interface profile fact checks

| Profile | Specification or course setting | Primary evidence |
| --- | --- | --- |
| ADC | The original ESP32 has two SAR ADCs with up to 12-bit conversion. The Arduino default spans 0–4095. The legacy driver makes ADC2 reads unavailable while Wi-Fi runs. | [ESP32 Datasheet §4.9.1](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=43), [ESP-IDF v4.4 ADC guide](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html), [Arduino ADC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html) |
| ADC | Nominal 12 dB (attenuation setting 3, called ADC_11db in the pinned core) has a calibrated effective range of 150–2450 mV. Above it the specified accuracy deteriorates. The Arduino table's 3100 mV is the wider input range, and 200–2400 mV is the course window. The specified hardware sampling maxima are 200 ksample/s for the RTC controller and 2 Msample/s for the digital controller, which supports DMA. Arduino analogRead is a single conversion per call with no fixed API rate. The example schedules 50 sample instants/s, with separate raw and calibrated conversions at each nominal 20 ms tick. | [ESP32 Datasheet Tables 4-3 and 4-4](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=43), [Arduino ADC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html), [Arduino-ESP32 2.0.11 ADC implementation](https://raw.githubusercontent.com/espressif/arduino-esp32/2.0.11/cores/esp32/esp32-hal-adc.c), [ESP-IDF digital ADC and DMA](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html), [ADC example source](firmware/e05-adc/src/main.cpp) |
| I2C | Open-drain SDA and SCL share pull-ups. The 7-bit address and R/W bit precede ACK/NACK, which occupies the ninth clock. It acknowledges a transfer without checking the payload contents. Standard/Fast maxima are 100/400 kbit/s with nominal bus load limits of 400 pF per line, subject to Table 11 conditions and meeting timing. ESP32 has two controllers and specifies up to 400 kHz SCL in controller mode. Session 2 sets SCL to 100 kHz. This is the bit clock, not the net data payload rate. | [NXP UM10204 §3 and Table 11](https://www.nxp.com/docs/en/user-guide/UM10204.pdf), [ESP-IDF I2C guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/i2c.html), [Arduino Wire API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/i2c.html), [I2C example source](firmware/e06-i2c/src/main.cpp) |
| I2C devices | BH1750 uses 0x23 when ADDR is LOW and 0x5C when HIGH. SSD1306 at 0x3C uses SA0 LOW. SA0 HIGH selects 0x3D. All are 7-bit addresses. | [ROHM BH1750 §I²C Bus Access](https://s3.amazonaws.com/snapeda/datasheet/BH1750FVI_ROHM_Semiconductor.pdf#page=10), [Solomon Systech SSD1306 §8.1.5.1](https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf#page=19) |
| SPI | Modes 0–3 are the clock idle/edge combinations. ESP32 SPI2 and SPI3 are general purpose. SPI0 and SPI1 share the external-memory bus. Tens of MHz are possible with a suitable target and board. Up to 80 MHz is an ESP32 controller limit with suitable timing and dedicated I/O. The reader library uses mode 0 at 4 MHz. The MFRC522 itself specifies up to 10 Mbit/s for SPI. | [ESP32 TRM ch. 20](https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf#page=352), [ESP-IDF SPI Master guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html), [Analog Devices SPI timing application note](https://www.analog.com/en/resources/app-notes/an-1478.html), [Arduino SPI API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/spi.html), [MFRC522 1.4.12 clock setting](https://raw.githubusercontent.com/miguelbalboa/rfid/1.4.12/src/MFRC522.h), [NXP MFRC522 §8.1.2](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf#page=10) |
| UART | The ESP32 has three UART controllers and a programmable hardware limit of 5 MBd. Arduino normally uses UART0 as Serial for the board's USB-to-UART console. Arduino lists 9600 and 115200 Bd among common settings. They are the course GPS and console rates respectively. The 8N1 frame carries one start and one stop bit around eight data bits. NMEA checksum is a sentence-layer check, separate from framing and optional parity. | [ESP32 Datasheet §4.8.3](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=37), [ESP32 TRM ch. 19](https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf#page=311), [Arduino HardwareSerial API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/serial.html), [u-blox 6 protocol and defaults](https://content.u-blox.com/sites/default/files/products/documents/u-blox6_ReceiverDescrProtSpec_%28GPS.G6-SW-10018%29_Public.pdf), [UART example source](firmware/e07-uart/src/main.cpp) |

The Distance row describes local logic-level wiring. A maximum cable length
does not follow from these controller figures. I2C depends on capacitance and
rise time, SPI depends on routing and component timing, and UART reach depends
on its physical layer. A logic-level UART link and a transceiver-based link
have different electrical limits. Use the stated hardware limits as upper
bounds under the specified conditions.

## Primary references

- [Espressif ESP32 ADC guide](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html)
- [Espressif Arduino-ESP32 ADC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html)
- [Espressif ADC calibrated range and boot straps](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html)
- [Senba GL5516 characteristics and test conditions](https://www.marutsu.co.jp/contents/shop/marutsu/datasheet/GL5516.pdf)
- [ROHM BH1750FVI technical note](https://s3.amazonaws.com/snapeda/datasheet/BH1750FVI_ROHM_Semiconductor.pdf)
- [NXP I2C specification](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)
- [NXP MFRC522 datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)
- [MFRC522 1.4.12](https://github.com/miguelbalboa/rfid/tree/1.4.12)
- [Goouuu Tech GT-U7 module sheet](https://images-na.ssl-images-amazon.com/images/I/91tuvtrO2jL.pdf)
- [u-blox 6 protocol specification, NMEA RMC](https://content.u-blox.com/sites/default/files/products/documents/u-blox6_ReceiverDescrProtSpec_%28GPS.G6-SW-10018%29_Public.pdf#page=75)
