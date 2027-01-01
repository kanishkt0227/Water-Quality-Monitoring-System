# Portable multi-parameter water quality monitoring system | Revision E

Open Water Quality Monitoring System.kicad_pro in KiCad 10. The root schematic links six primary pages including the overview and three nested pages. Regulation and Supervision are inside the power sheet and Isolation is inside the controller. The analog switch disconnects the ADC while the DevKit is unpowered. It provides no galvanic probe isolation.

## Assembly and firmware

Use BOM.csv. Fit 124 board items, leave R23 open and fabricate 20 copper test pads. The 3-pin JST XH lead on J5 must be made to suit this carrier. J5.1 is GND, J5.2 is 3V3 and J5.3 is the 0 to 2.3 V output of SEN0244. J4 and J6 use GND, VSENS and AO. Check all wiring by function. JP2 pins 1-2 feed J4/J6 from the main rail. JP2 pins 2-3 select external regulated J9. Do not use both shunts. TP15 senses VSENS. TP12 always measures the divided main rail. Never change shunts live.

Use U7 DevKitM-1 with GPIO0 pH, 1 TDS, 3 turbidity, 4 rail voltage, 5 powered 1-Wire, 6 SCL, 7 SDA and 10 buzzer. Start I2C at 100 kHz. Check the DFR0486 power cable. Carrier J7 pins 1/2/3/4 go to module 2/1/3/4 respectively. The ADC ratios are 1.332, 1.000, 2.300 and 2.500. Use calibrated high attenuation. Reject invalid or stale sensor data. Check readings on both sources and with the probes immersed individually and together.

## Power and open checks

For run, fit JP1 and disconnect the DevKit USB. For programming, turn off all supplies and external signals including J9, open JP1 and use DevKit USB alone. U11 does not protect against a wrong module, intermediate rail sequencing or an external 5 V signal. Check JP1 open for injection. A 3.3 V TDS supply requires confirming voltage at the module under load.

Use an isolated regulated centre-positive 19 or 19.5 V source with a matching plug. J1 requires a 1.5 A or 3 A Type-C advertisement. The USB branch excludes default-current sources by design. Budget below 0.7 A during startup and below 0.9 A during fallback including J3. Shed extra loads before transfer. The 2 A target applies only to the DC total, with no more than 1.5 A through U8. C15 is 100 nF. Fit C27 at 820 uF (10 mm body, 5 mm pitch). R38 is 2.2 ohms, 5 W. Verify its pulse and thermal limits including mounting clearance. TPS3701 supervision is a static threshold improvement. Qualify power-up and turn-off delay under overvoltage before relying on it. Do not connect mains.

## Revision E restrictions

TP20 is MUX_BUS. R36 remains upstream. Place C18/C19 close to U12 VIN, C38-C41 close to VOUT, and L2 between the switch nodes. Verify package pin 1 and grounded pad 17. See https://www.analog.com/media/en/technical-documentation/data-sheets/3113f.pdf
TP6 and J3 now carry the nominal 4.897 V output. The former 2 A DC target is unverified with this new stage. Check loop compensation, saturation, inrush, cold start, thermal margins, U12 overvoltage response and low supply limits before release. U9/U10 do not monitor a downstream regulator fault.
The 5.55556 ohm stress load exceeds the 0.90 A USB current target. Keep J3 loads disconnected on fallback until the input budget is qualified. The 0.75 A output test reduces settled input current but peak recharge exceeds 0.90 A. Do not claim a full USB pass. Hardware validation and PCB layout are pending.
