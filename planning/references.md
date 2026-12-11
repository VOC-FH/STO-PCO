# References and provenance

Planning date: 28 November 2026.

## Supplied slide sets

These existing documents informed the course context and project ideas. They are
not copied into this repository and are not required to read its plans. Paths are
local source locations, not portable repository dependencies.

| Source | Local path | Use in this plan |
| --- | --- | --- |
| Pervasive Computing: The Internet of Things and Sensors for Controlling Invasive Species, Volker Christian | `/home/voc/projects/snodec/talks/PCO.pdf` | IoT systems, ESP32, MQTT, LoRaWAN/TTN, sensors, SNode.C, TLS, HTTP, MQTTSuite, and environmental/energy project context |
| International Minor: Global Acting in IT, The Hagenberg Module - Connecting Ideas to the Physical World, Volker Christian | `/home/voc/Documents/Hagenberg/IntMinor/2026/Slides/IntMinor-2026.pdf` | Environmental-monitoring progression, green-energy concepts, shared interfaces, complete-system energy responsibility, and project work |

The course owner states that the water-hyacinth project was completed within nine
PCO sessions of four 45-minute units. This is the planning scope benchmark, not a
new measurement of how that earlier project was implemented.

## Primary technical documentation

- [Espressif ADC documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/index.html): analog acquisition and calibration context.
- [Espressif ADC calibration](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/adc/adc_calibration.html): distinguish conversion/calibration from raw ADC resolution.
- [Espressif sleep modes](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/system/sleep_modes.html): sleep/wakeup behaviour; validate against the selected chip and board.
- [MQTT overview](https://mqtt.org/): publish/subscribe context and links to standards.
- [MQTT specifications](https://mqtt.org/mqtt-specification/): check semantics against the version actually used in teaching.
- [The Things Network: LoRaWAN architecture](https://www.thethingsnetwork.org/docs/lorawan/architecture/): distinguish device, gateway, network, and application responsibilities.
- [The Things Network: device classes](https://www.thethingsnetwork.org/docs/lorawan/classes/): Class A reception opportunities and downlink implications.
- [Texas Instruments: Debounce a Switch](https://www.ti.com/lit/ab/scea094/scea094.pdf): RC filtering, switch-dependent selection, and Schmitt-trigger conditioning.
- [Texas Instruments: Understanding Schmitt Triggers](https://www.ti.com/lit/an/scea046b/scea046b.pdf): hysteresis and interpretation of slow/noisy signals.
- [OpenStax: Kirchhoff's Rules](https://openstax.org/books/university-physics-volume-2/pages/10-3-kirchhoffs-rules): voltage rises/drops for an explicitly chosen loop traversal.
- [CircuitikZ: labels, voltages, and currents](https://rmano.github.io/circuitikz/node-Labels-voltages-currents.html): component and reference-arrow conventions; the locally installed package source confirms the global European option.

- Browser event framing and reconnect behaviour. [WHATWG server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- Host, client and server responsibilities. [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)

These pages informed the planning discussion. Before implementing starter material,
select the exact hardware/software versions and consult their matching documentation.
The plan does not assert compatibility of an unselected ESP32 variant, sensor,
client library, database integration, or firmware/toolchain combination.

## Course-owner constraints

- STO: six sessions over seven appointments. Session 1 has four units and a three-unit continuation. Sessions 2–6 have three units each.
- PCO: nine sessions, four units each.
- Unit duration: 45 minutes.
- STO includes independent short ESP32/network experiments, electronic sensor
  interfaces including I2C, and a brief elementary electronics recap.
- PCO combines the independently learned concepts into a complete meaningful system.
- Electronics includes Ohm's law, Kirchhoff's laws, and capacitor charging/discharging
  curves with elementary mathematics and a deliberately short theoretical recap.


## Session 2 interface and sensor references

- [Espressif ESP32 ADC guide](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html)
  supports the effective ADC range used for the lab policy. The
  [Arduino-ESP32 ADC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html)
  gives the broader input range near full scale.
- [Session 2 instructor references](../authoring/session-02/instructor-guide.md#primary-references)
  list the sensor, bus and GPS source documents alongside the bench checks.

- [Original ESP32 datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf)
  §§4.8–4.9 lists controllers, UART rate and ADC characteristics. The
  [ESP32 Technical Reference Manual](https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf)
  chapters 19–21 describe UART framing, external-memory SPI, general-purpose SPI and I2C.
- [NXP UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)
  §3 and Table 11 define I2C electrical behavior, addressing, ACK/NACK and
  Standard/Fast limits. The [ESP-IDF I2C guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/i2c.html)
  states the original ESP32 controller count and SCL limit.
- [ESP-IDF SPI Master guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html)
  qualifies the 80 MHz controller limit by routing and timing. The
  [NXP MFRC522 datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)
  and [MFRC522 1.4.12](https://raw.githubusercontent.com/miguelbalboa/rfid/1.4.12/src/MFRC522.h)
  distinguish target maximum and example clock. The
  [SD Association simplified specifications](https://www.sdcard.org/downloads/pls/)
  describe SD card SPI mode.
- [Arduino-ESP32 Wire](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/i2c.html),
  [SPI](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/spi.html) and
  [HardwareSerial](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/serial.html)
  document the API behavior, including the usual UART0 console mapping.
- [ROHM BH1750FVI](https://s3.amazonaws.com/snapeda/datasheet/BH1750FVI_ROHM_Semiconductor.pdf)
  and [Solomon Systech SSD1306](https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf)
  establish the 7-bit addresses and ADDR/SA0 choices for the bus diagram.
- [u-blox 6 receiver protocol](https://content.u-blox.com/sites/default/files/products/documents/u-blox6_ReceiverDescrProtSpec_%28GPS.G6-SW-10018%29_Public.pdf)
  documents the 9600 Bd default and NMEA framing and checksum.
- [Senba GL5516 data sheet](https://www.marutsu.co.jp/contents/shop/marutsu/datasheet/GL5516.pdf)
  specifies the light-dependent resistance used in the ADC example.
- [Analog Devices AN-1478](https://www.analog.com/en/resources/app-notes/an-1478.html)
  relates SPI reach to propagation and timing. For I2C reach, use the
  electrical and timing limits in UM10204 rather than a universal length.

### Session 2 capability values and bus selection

- The ESP32 datasheet Table 4-3 specifies 200 ksample/s for the RTC
  controller and 2 Msample/s for the digital controller. The digital
  driver can transfer conversions through DMA. The Arduino single-read
  API gives one conversion per call with no fixed call rate. The
  course sample period is 20 ms, giving 50 sample instants/s.
  [Espressif datasheet](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=43),
  [ESP-IDF ADC guide](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html),
  [Arduino ADC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html),
  [Pinned ADC implementation](https://raw.githubusercontent.com/espressif/arduino-esp32/2.0.11/cores/esp32/esp32-hal-adc.c),
  [ADC starter](../authoring/session-02/firmware/e05-adc/src/main.cpp).
- The original ESP32 provides two independent 8-bit DAC channels with fixed
  outputs. The ideal transfer is code × Vref / 255 for codes 0–255. The
  course models Vref with the measured supply. The pinned Arduino core
  writes one 8-bit code at a time. ESP-IDF gives 7–11 µs as the usual
  duration of its one-shot call on classic ESP32, without specifying
  loaded settling or DAC drive current. The DAC section of the datasheet
  gives no guaranteed output resistance. ESP32-S2 also has two 8-bit
  DAC channels. The ESP32-S31 has a DAC of its own outside the course
  hardware.
  [ESP32 datasheet §4.9.2](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=44),
  [ESP-IDF DAC guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/dac.html#overview),
  [Arduino-ESP32 dacWrite](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/dac.html#dacwrite),
  [Arduino-ESP32 2.0.11 implementation](https://raw.githubusercontent.com/espressif/arduino-esp32/2.0.11/cores/esp32/esp32-hal-dac.c),
  [ESP32-S2 DAC guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s2/api-reference/peripherals/dac.html),
  [ESP32-S31 datasheet](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf#page=81).
- I2C Standard and Fast mode run at up to 100 and 400 kbit/s.
  The lab uses a 100 kHz SCL bit clock. Sections 3.1.6 and 3.1.10
  cover ACK/NACK, the address match and the released SDA line without
  an acknowledgement.
  [NXP UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf),
  [I2C starter](../authoring/session-02/firmware/e06-i2c/src/main.cpp).
- SPI can run in the tens of MHz subject to device and wiring timing.
  ESP32 can use up to 80 MHz with dedicated pins and suitable timing.
  The RC522 is specified up to 10 Mbit/s and its library selects 4 MHz.
  Chip select gates the peripheral and leaves deselected targets off
  the reply line.
  [Espressif SPI Master guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html),
  [Analog Devices SPI reference](https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html),
  [NXP MFRC522 datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf),
  [MFRC522 1.4.12 clock setting](https://raw.githubusercontent.com/miguelbalboa/rfid/1.4.12/src/MFRC522.h).
- In the wrong-CS example the SPI starter enables a pull-down on MISO.
  An undriven line held LOW produces all zero bits. A HIGH bias
  produces all ones. VersionReg gives a defined value for comparison.
  [Espressif GPIO pulls](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html),
  [SPI starter](../authoring/session-02/firmware/e07-spi/src/main.cpp),
  [NXP MFRC522 VersionReg](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf#page=66).
- The original ESP32 UART hardware supports up to 5 MBd. Arduino lists
  9600 and 115200 Bd as common examples. Session 2 uses those rates for
  GPS and console respectively.
  [Espressif datasheet §4.8.3](https://documentation.espressif.com/esp32_datasheet_en.pdf#page=37),
  [Arduino HardwareSerial API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/serial.html#begin),
  [UART starter](../authoring/session-02/firmware/e07-uart/src/main.cpp).
