# Reproduce the Week 4 evaluation

All electrical results are simulations. Physical test outcomes remain open in [the register](Week-4-Test-Register.csv). Use a working copy for repeat runs so the archived logs are retained.

## Power experiment

1. Use LTspice 26.2.1 with Analog Devices' LTC3113.sub in the simulator library. Open W4A.cir through W4D.cir and the two long decks. Run the transient analysis at 27 °C. See [the device data sheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3113f.pdf).
2. Plot V(main) at TP6 and V(bus) at TP20. Inspect -I(Vusb). Vusb is a 4.75 V source with an ideal limited path and 0.10 Ω resistance. The circuit is precharged, so it does not establish cold-start behaviour or model the full TPS2121 and USB interface.
3. Compare the error log measurements with [transfer-summary.csv](transfer-summary.csv). Low/high are TP6 extrema and raw_min is the bus minimum. End readings cover the last 0.2 ms. Current is in amperes and voltage in volts. Earlybus and midbus are the 3.8–4 and 5.8–6 ms bus means. The first crossing is in seconds from simulation start. W4Clong's crossing measurement has no result because TP6 never fell below 4.75 V during that run.
4. W4D reproduces ReducedLoad from [the prior Revision E results](Rev-E-baseline.csv). W4A imposes 0.875 A. W4B increases load. W4C combines 200 µs interruption, 492 µF and 130 mΩ as a sensitivity case. Compare [the sampled trace](TP6-plot.csv) to the full-resolution measurements. Values after the bus drops below 1.8 V are outside the stated regulator operating range.
5. The saved Revision E cases and the new ideal-limit scenarios are separate experiments. No circuit change has been released on the strength of these runs.

## Measurement and reliability

- Run J4.cir and compare [the source sweep](J4.csv). Rs is the modelled pH source resistance. The 0.001 Ω case approximates zero. The limit is 2% of nominal pin voltage plus 10 mV.
- F01 and F02 are the inherited Revision D passive-network tests. They exclude the MCU and the ADC disconnect switch. The F02 edge starts at 200 µs.
- Run `python check_frames.py` with Python 3 in this directory. Compare D01-recheck.csv with [the expected results](D01-challenge.csv). Seven synthetic one-day streams test the rule. This is not an endurance run on hardware.
- The KiCad record and BOM are snapshots. SHA256SUMS.txt lists evidence files. The project and report live at the repository root under KiCad and reports. Simulation logs omit local machine paths.
