# Assignment 2.3 · Prove that the badge reader answered

**Deadline.** Fri, 8 Jan 2027, 23:59 (Europe/Vienna).

**Goal.** Capture VersionReg and one course tag UID, then explain how SPI and I2C select a device.

1. Open the [Exercise 2.3 reader wiring slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=spi-wiring).
2. Unplug USB.
3. Wire the RC522 at 3.3 V using the reader wiring slide.
4. Plug in USB.
5. Open [e07-spi](../../exercises/e07-spi/) in your IDE.
6. Check that `CS_PIN = 5` in [the starter source](../../exercises/e07-spi/).
7. Close any open serial monitor.
8. Click Build in [VS Code](../../../session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](../../../session-01/setup.md#use-arduino-ide).
9. Click Upload in your IDE.
10. Open Monitor or Serial Monitor.
11. Press RST with capture running.

    → Expect: `VersionReg=0x91` or `0x92` for NXP versions 1 and 2.

    ✗ If not: Check the module version with the instructor. For `0x00` or `0xFF`, check 3V3 and CS before presenting the tag.

12. Present the course tag or fob.

    → Expect: One line starts with `UID=`.

13. Save the [original SPI log](../../../session-01/setup.md#save-output-you-can-evaluate) with VersionReg and UID.
14. Write two sentences explaining why SPI needs CS and I2C selects by address.
15. Submit under `STO/sessions/session-02/assignments/assignment-2.3/p<PP>/` using the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## Evidence files

| Name | Contents |
| --- | --- |
| `s02-t03-p<PP>-spi.log` | VersionReg and one course tag UID |
| `s02-t03-p<PP>-results.md` | Your two-sentence explanation |
| `s02-t03-p<PP>-setup.jpg` or `.png` | Setup and pair number |

Use the [shared photo rule](../README.md#save-and-submit-in-your-fork) for your photo.

## Done when

- [ ] The original SPI log contains VersionReg and one course tag UID.
- [ ] Two sentences explain SPI selection and I2C addressing.
- [ ] The setup photo, log and explanation are in the pair folder.
