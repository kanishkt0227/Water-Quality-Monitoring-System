# Portable multi-parameter water quality monitoring system | Revision D

Open Water Quality Monitoring System.kicad_pro in KiCad 10. The root schematic links six primary pages including the overview and two nested pages. Supervision is inside the power sheet and Isolation is inside the controller. The analog switch disconnects the ADC while the DevKit is unpowered. It provides no galvanic probe isolation.

## Assembly and firmware

Use BOM.csv and Review-D/By-reference.csv. Fit 110 board items, leave R23 open and fabricate 19 copper test pads. The 3-pin JST XH lead on J5 must be made to suit this carrier. J5.1 is GND, J5.2 is 3V3 and J5.3 is the 0 to 2.3 V output of SEN0244. J4 and J6 use GND, VSENS and AO. Check all wiring by function. JP2 pins 1-2 feed J4/J6 from the main rail. JP2 pins 2-3 select external regulated J9. Do not use both shunts. TP15 senses VSENS. TP12 always measures the divided main rail. Never change shunts live.

Use U7 DevKitM-1 with GPIO0 pH, 1 TDS, 3 turbidity, 4 rail voltage, 5 powered 1-Wire, 6 SCL, 7 SDA and 10 buzzer. Start I2C at 100 kHz. Check the DFR0486 power cable. Carrier J7 pins 1/2/3/4 go to module 2/1/3/4 respectively. The ADC ratios are 1.332, 1.000, 2.300 and 2.500. Use calibrated high attenuation. Reject invalid or stale sensor data. Check readings on both sources and with the probes immersed individually and together.

## Power and open checks

For run, fit JP1 and disconnect the DevKit USB. For programming, turn off all supplies and external signals including J9, open JP1 and use DevKit USB alone. U11 does not protect against a wrong module, intermediate rail sequencing or an external 5 V signal. Check JP1 open for injection. A 3.3 V TDS supply requires confirming voltage at the module under load.

Use an isolated regulated centre-positive 19 or 19.5 V source with a matching plug. J1 requires a 1.5 A or 3 A Type-C advertisement. The USB branch excludes default-current sources by design. Budget below 0.7 A during startup and below 0.9 A during fallback including J3. Shed extra loads before transfer. The 2 A target applies only to the DC total, with no more than 1.5 A through U8. C15 is 100 nF. Fit C27 at 220 uF. R38 is 2.2 ohms, 5 W. Verify its pulse and thermal limits including mounting clearance. TPS3701 supervision is a static threshold improvement. Qualify power-up and turn-off delay under overvoltage before relying on it. Do not connect mains.

The ERC exclusions are unchanged. All hardware tests in Bench-tests.csv are pending. This is a schematic prototype, with no completed PCB layout. Use the Revision D simulation package for reruns. Superseded Review-C results apply only to the backup.
