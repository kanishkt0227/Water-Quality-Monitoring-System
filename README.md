# Portable water quality monitor

**Revision E · Week 4 evaluation · Production release on hold**

The ESP32-C3 design reads pH, estimated TDS, turbidity and temperature. It includes an OLED, an alarm, a 19/19.5 V adapter input and USB-C backup. This is a schematic and simulation study. PCB layout, physical validation and production qualification are pending. These measurements cannot certify drinking water.

## Start here

- [Week 4 product evaluation and production readiness assessment](reports/Week-4-Evaluation.pdf) · [Word DOC](reports/Week-4-Evaluation.doc) · [DOCX](reports/Week-4-Evaluation.docx)
- [Nine-sheet schematic PDF](Water-Quality-Schematics-Rev-E.pdf) · [KiCad 10 project](KiCad/) · [BOM](KiCad/BOM.csv) · [wiring and restrictions](KiCad/Assembly-notes.md)
- [42-test register](verification/week4/Week-4-Test-Register.csv) · [LTspice reproduction guide and evidence](verification/week4/) · [electrical checks](verification/rev-e/)

Download the complete KiCad folder and open **Water Quality Monitoring System.kicad_pro**. Keep the local library tables and WQ.pretty directory together. The earlier [Revision D schematic](Water-Quality-Schematics-Rev-D.pdf) is retained for comparison.

## What changed in Revision E

U6 selects the source at TP20. U12 regulates the main supply at TP6. The saved eight voltage checks were inside 4.75–5.25 V, but the five recorded peak currents all exceeded the project's 0.90 A fallback budget. The archived reduced-load run reached 1.039 A. Do not attach J3 loads during fallback qualification.

In Week 4, a deliberately current-limited simulation held the load above 4.75 V through 4 ms but crossed below that threshold at **6.189 ms**. The 0.875 A limit is an experimental assumption, not a component setting. A separate pH sweep exceeded the nominal error allowance at 350 Ω source resistance. See [long-run data](verification/week4/transfer-summary.csv) and [pH sweep](verification/week4/J4.csv). All 42 physical tests remain open.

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
