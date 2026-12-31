# Portable water quality monitor

An ESP32-C3 reads pH, total dissolved solids (TDS), turbidity and temperature. The design study covers sensor loading, filter response and switching from a DC adapter to USB-C backup. The figures below describe circuit models and simulation results. Field accuracy requires calibrated probes and physical tests.

[KiCad project](KiCad/) · [Parts list](KiCad/BOM.csv) · [Assembly notes](KiCad/Assembly-notes.md) · [pH comparison circuit](verification/ph.cir)

## Why the pH input impedance matters

![Calculated step response and LTspice settling reference for the pH channel](verification/ph.svg)

With a 3 V source and a 3.32 kΩ / 10 kΩ divider, the nominal ADC input is 2.252 V. Adding 1 kΩ in series lowers it to 2.095 V. That **157 mV** loss is about 14 times the largest shift from the ±1% divider sweep (11.3 mV).

A proposed unity-gain buffer with 1 MΩ input and 10 Ω output resistance would give 2.248 V, leaving **3.9 mV** of calculated error relative to the nominal divider. This estimate assumes ideal gain and neglects offset, bandwidth and rail limits. It describes a design option outside the original 22 cases.

### Reproduce the comparison

1. Open [ph.cir](verification/ph.cir) in LTspice and run the transient analysis. Plot V(nominal), V(loaded) and V(buffered). The step starts at 1 ms. The three measurements sample the outputs at 6 ms.
2. Compare against the [analytical samples](verification/ph-model.csv). Each curve uses an ideal step, a 100 nF capacitor and the parallel resistance of the two divider arms. The netlist approximates the step with a 100 ns rise.
3. For the buffer calculation use `3 × (1000 / 1001) × (10 / 13.33)` volts. The buffered and nominal traces almost coincide. The marker shows the original LTspice 99% settling interval, aligned to the new step time.

## Revision D verification

The original study extracted **195 measurements across 22 LTspice cases**. The input tests used a 1 µs edge. Settling times exclude probe chemistry.

| Filter | Simulated time to 99% | Nominal final voltage |
| --- | ---: | ---: |
| TDS | 0.461 ms | 2.300 V |
| pH | 1.148 ms | 2.252 V |
| Turbidity | 2.603 ms | 1.956 V |

During a changeover to a 4.75 V USB-C source with reduced capacitance, the revised supply raised the simulated minimum from 4.272 V to 4.508 V. That leaves only **8 mV** above the 4.50 V target. Supply transients and the pH module’s loaded output are priorities for bench verification.

Kanishk Tripathi
