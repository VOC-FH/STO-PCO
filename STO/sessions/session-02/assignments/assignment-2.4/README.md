# Assignment 2.4 · Verify a serial data stream

**Deadline.** Fri, 8 Jan 2027, 23:59 (Europe/Vienna).

**Goal.** Use observed sentence timing and counter evidence to explain what correct UART reception proves. Use the one-board loopback if your GPS cannot send NMEA.

## Wrong receive baud by pair number

| Remainder of P ÷ 4 | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| Wrong `RX_BAUD` (Bd) | 4800 | 19200 | 38400 | 57600 |

## Record the two UART rates

**Goal.** Keep enough complete sentences to calculate checksum statistics and show the effect of mismatched receive timing.

1. Open the [Exercise 2.4 UART wiring slide](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=loopback) for the GPS and loopback routes.
2. Unplug USB.
3. Prepare the rails as in [Session 1 bench setup](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-01/session-01.pdf#nameddest=s01-bench) if needed.

   → Expect: The RC522 can stay connected to those rails if it is already fitted.
4. Fit the antenna to the GT-U7 on the GPS route.
5. Connect GT-U7 VCC to the 3V3 positive rail with M–F.

   ✗ If not: Use the [lettered loopback wiring](https://cdn.jsdelivr.net/gh/VOC-FH/STO-PCO@main/STO/sessions/session-02/session-02.pdf#nameddest=loopback) if the GPS cannot send NMEA. Use actions e–g for wiring instead of steps 4–7. Set the starter options below.

6. Connect GT-U7 GND to the negative rail with M–F.
7. Connect GT-U7 TXD to GPIO26 with F–F.

   → Expect: TXD is a 3.3 V logic signal (checked by the instructor).

8. Open [e07-uart](../../exercises/e07-uart/) in your IDE.
9. Set `LOOPBACK = false` for GPS or `LOOPBACK = true` for loopback.
10. Set `RX_BAUD = 9600`.
11. Set `SHOW_POSITION = false`.
12. Save the source.
13. Plug in USB.
14. Click Build in [VS Code](../../../session-01/setup.md#use-the-vs-code-buttons) or Verify in [Arduino IDE](../../../session-01/setup.md#use-arduino-ide).
15. Click Upload in your IDE.
16. Open Monitor or Serial Monitor.
17. Press RST to start the capture with the source and baud banner.
18. Calculate `N = 20 + 5P`.
19. Record at least N complete sentence outcomes.

    → Expect: Count both `CHECKSUM_OK` and `CHECKSUM_FAIL` outcomes as complete sentences.

20. Save the [original correct-baud log](../../../session-01/setup.md#save-output-you-can-evaluate).
21. Take the `chars` count from one checksum-valid sentence.

    → Expect: `chars` includes the dollar sign, checksum and both line endings (CR and LF).

22. Calculate the bit time at 9600 Bd.
23. Calculate the sentence's wire time as `chars × 10 × bit time`.
24. Tally OK and FAIL among the first N complete sentences.
25. Calculate the fraction of these N sentences with matching checksums.
26. Record the cumulative `junk` value on the Nth checksum-result line.

    → Expect: This is the number of bytes outside checksum-valid sentences since RST, through that result.

27. Set `RX_BAUD` to the wrong rate from the table.
28. Save the source.
29. Close any open serial monitor.
30. Click Build or Verify.
31. Click Upload.
32. Open Monitor or Serial Monitor.
33. Press RST with capture running.
34. Record at least ten seconds of status lines.

    → Expect: `ok` stops rising, `junk` rises. The `fail` count can stay at zero.

    ✗ If not: Check `bytes` for traffic. The receiver can discard malformed UART frames before the parser.

35. Save the original wrong-baud log.
36. Check both UART captures for `position=OFF` and absence of coordinates.
37. Record the source, baud and the changes in `ok`, `fail` and `junk` in your results.

38. Submit under `STO/sessions/session-02/assignments/assignment-2.4/p<PP>/` using the [shared submission steps](../README.md#save-and-submit-in-your-fork).

## Evidence files

| Name | Contents |
| --- | --- |
| `s02-t04-p<PP>-uart-good.log` | 9600 Bd, source, sentence lengths and checksum outcomes |
| `s02-t04-p<PP>-uart-wrong.log` | Assigned wrong rate with `ok`, `fail` and `junk` counters |
| `s02-t04-p<PP>-results.md` | Both rates, source, bit time, sentence time, checksum tally and junk count |
| `s02-t04-p<PP>-setup.jpg` or `.png` | Setup and pair number |

Use the [shared photo rule](../README.md#save-and-submit-in-your-fork) for your photo.

## Done when

- [ ] Both original UART logs show their receive rate and source.
- [ ] Your calculation uses an observed sentence length including CR and LF.
- [ ] Your results give OK, FAIL, the fraction with valid checksums and the junk count at the Nth complete sentence.
- [ ] The wrong-rate log shows `ok` stops rising and `junk` rises, or documents that the receiver reports no bytes.
- [ ] Both UART evidence logs show `position=OFF` and contain no coordinates.
- [ ] The setup photo, logs and results are in the pair folder.
