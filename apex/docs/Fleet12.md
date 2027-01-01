# The 17 cars in the published 12 A build

[Downloadable values](Fleet12.csv) · [Automatic driving](Driving12.md) · [Primary sources](Sources.md) · [Performance](Driving11.md)

## What is actually different between cars?

The nine road cars use separate torque curves, power ceilings, ratios, axle loads and body-frequency targets. The eight fictional vehicles have separate masses, power scales, geometry, tyres, baseline spring rates and engine voices. They still share a 50/50 static load split, a 0.48 m centre-of-gravity height and a simplified propulsion law. There is no defensible measured peak engine torque to quote for them. The dash is left blank in that column. Engine sound and shaft torque are calculated separately.

The figures below are **simulation inputs**. Production specifications and engineering estimates are mixed. In particular, the Holden estate's mass with fuel and weight split involve estimates. The automatic Volvo uses the 350 Nm specification. Power in hp is mechanical horsepower, so its number can differ from a badge or metric PS. For the eight characters, power is a force-model scale. Wheelbase is obtained from the supplied geometry. The projected head-on area is a silhouette measurement from the rendered model. Drag area, where specified, is separate in the CSV.

| Vehicle | kg | Front / rear % | kW | hp | Peak Nm | Wheelbase m | Area m² |
|---|---:|---:|---:|---:|---:|---:|---:|
| Boost | 1260 | 50.0 / 50.0 | 328.0 | 439.9 | — | 2.438 | 2.72 |
| DJ | 1450 | 50.0 / 50.0 | 296.0 | 396.9 | — | 1.936 | 3.44 |
| Wingo | 1210 | 50.0 / 50.0 | 308.0 | 413.0 | — | 2.424 | 3.29 |
| Snot Rod | 1520 | 50.0 / 50.0 | 410.0 | 549.8 | — | 2.532 | 3.60 |
| Lightning McQueen | 1480 | 50.0 / 50.0 | 480.0 | 643.7 | — | 2.637 | 3.11 |
| Sally | 1340 | 50.0 / 50.0 | 268.0 | 359.4 | — | 2.327 | 2.45 |
| Doc Hudson | 1650 | 50.0 / 50.0 | 310.0 | 415.7 | — | 3.090 | 2.77 |
| The King | 1500 | 50.0 / 50.0 | 445.0 | 596.8 | — | 2.543 | 2.78 |
| Porsche 944 Turbo S | 1360 | 50.7 / 49.3 | 183.9 | 246.6 | 350 | 2.400 | 1.85 |
| Porsche 911 Turbo S (930) | 1335 | 40.0 / 60.0 | 242.7 | 325.5 | 432 | 2.272 | 1.85 |
| Aston Martin DB5 | 1468 | 52.5 / 47.5 | 210.3 | 282.0 | 379.629 | 2.489 | 1.76 |
| V8 Vantage (1977) | 1727 | 54.0 / 46.0 | 279.6 | 375.0 | 515.21 | 2.610 | 2.01 |
| V8 Vantage (2005) | 1570 | 49.0 / 51.0 | 283.4 | 380.0 | 409.462 | 2.600 | 2.02 |
| Aston Martin Vantage | 1745 | 50.0 / 50.0 | 500.1 | 670.7 | 800 | 2.705 | 2.18 |
| BMW 730d xDrive M Sport | 1825 | 52.0 / 48.0 | 195.0 | 261.5 | 620 | 3.070 | 2.43 |
| Volvo V70 R | 1713 | 54.0 / 46.0 | 219.9 | 294.9 | 350 | 2.756 | 2.26 |
| Holden SS V Redline | 1867 | 51.0 / 49.0 | 304.0 | 407.7 | 570 | 2.915 | 2.45 |

## Wheel and brake setup

All pairs run front then rear. Section width, rotor diameter and cold gauge pressure are the values the solver reads. Pressure rises with the temperature of the trapped gas. The nominal hydraulic share precedes wheel-specific interventions. Some rotor sizes, pressures and leverage are estimates. Do not use these settings as maintenance instructions.

| Vehicle | Width mm | Cold kPa | Disc mm | Nominal front share |
|---|---:|---:|---:|---:|
| Boost | 266 / 293 | 211 / 207 | 370 / 356 | 61.6% |
| DJ | 248 / 266 | 214 / 215 | 350 / 330 | 62.5% |
| Wingo | 258 / 282 | 206 / 206 | 365 / 342 | 61.3% |
| Snot Rod | 252 / 395 | 223 / 190 | 340 / 326 | 63.4% |
| Lightning McQueen | 315 / 340 | 190 / 190 | 373 / 360 | 61.3% |
| Sally | 229 / 265 | 215 / 237 | 330 / 318 | 60.3% |
| Doc Hudson | 218 / 236 | 214 / 216 | 345 / 319 | 62.0% |
| The King | 290 / 315 | 202 / 202 | 358 / 358 | 61.0% |
| Porsche 944 Turbo S | 225 / 245 | 250 / 250 | 304 / 299 | 64.2% |
| Porsche 911 Turbo S (930) | 205 / 245 | 207 / 300 | 304 / 309 | 58.5% |
| Aston Martin DB5 | 185 / 185 | 201 / 214 | 292 / 274 | 66.0% |
| V8 Vantage (1977) | 255 / 255 | 221 / 241 | 292 / 274 | 66.7% |
| V8 Vantage (2005) | 235 / 275 | 230 / 250 | 355 / 330 | 62.2% |
| Aston Martin Vantage | 275 / 325 | 230 / 245 | 400 / 360 | 63.5% |
| BMW 730d xDrive M Sport | 245 / 275 | 240 / 260 | 348 / 345 | 65.9% |
| Volvo V70 R | 235 / 235 | 240 / 240 | 330 / 330 | 66.6% |
| Holden SS V Redline | 245 / 275 | 248 / 248 | 355 / 360 | 65.0% |

## Why tread depth matters

Level generated asphalt, simulated stops from 100 km/h. The last column is the extra wet distance between a cold 90%-worn start and a new warm one. It combines two effects. Use the two middle wet columns to isolate cold temperature on fresh tyres, then compare the last two wet trials for the wear penalty at a cold start. The dry and wet conditions also differ in air and road temperatures.

| Vehicle | Dry warm m | Wet warm m | Wet cold m | Wet cold 90% m | Extra m |
|---|---:|---:|---:|---:|---:|
| Boost | 29.95 | 36.85 | 45.72 | 62.34 | +25.49 |
| DJ | 30.07 | 37.42 | 46.93 | 64.49 | +27.07 |
| Wingo | 29.74 | 36.42 | 45.31 | 62.01 | +25.59 |
| Snot Rod | 30.69 | 37.80 | 47.01 | 64.47 | +26.67 |
| Lightning McQueen | 29.74 | 36.08 | 45.01 | 61.93 | +25.85 |
| Sally | 30.59 | 37.95 | 47.41 | 65.63 | +27.68 |
| Doc Hudson | 30.27 | 38.00 | 48.05 | 67.03 | +29.03 |
| The King | 30.14 | 36.97 | 45.81 | 62.98 | +26.01 |
| Porsche 944 Turbo S | 37.11 | 47.39 | 54.18 | 61.20 | +13.81 |
| Porsche 911 Turbo S (930) | 35.14 | 44.46 | 50.54 | 57.02 | +12.56 |
| Aston Martin DB5 | 41.42 | 56.22 | 64.48 | 73.69 | +17.48 |
| V8 Vantage (1977) | 35.33 | 46.39 | 52.72 | 59.74 | +13.35 |
| V8 Vantage (2005) | 34.89 | 42.81 | 50.60 | 56.42 | +13.61 |
| Aston Martin Vantage | 34.62 | 41.22 | 47.98 | 53.39 | +12.18 |
| BMW 730d xDrive M Sport | 33.40 | 40.95 | 46.28 | 51.61 | +10.66 |
| Volvo V70 R | 36.33 | 44.57 | 50.53 | 56.32 | +11.76 |
| Holden SS V Redline | 37.20 | 45.47 | 51.75 | 57.87 | +12.40 |

The medians for the four conditions are 33.40, 40.95, 47.98 and 61.93 m. Each of the 306 pressure, temperature and recovery trial records matched the 10 A results, down to the stored precision. The raw run file is in [lab/grids12](https://github.com/Thor2709/Cars-Racing/blob/main/apex/lab/grids12/prep12.json).

## Evidence against outside references

- **Tyre force.** The [tyre and pavement study](Dynamics08.md) checks algebra against public PAC2002 and MF6.2 examples. Agreement with parameter files checks reproduction of published curves. There is no measured force surface for each installed tyre.
- **Heat.** The [three-region model](Thermal10.md) uses [Alcázar Vargas et al.](https://doi.org/10.3390/s22176380). On the later 94 seconds, three-zone temperature RMS error went from 37.75 °C to 41.34 °C on the first attempt, then 6.61 °C. The later data had already been examined. The cooler shoulder is still biased high and the evaluation is not an independent blind test.
- **Asphalt.** The [pavement model](Dynamics08.md) distributes water over 160,332 paved cells. A modelled 42 mm/h storm produced a depth of 0.878 mm on average and 3.673 mm at the largest cell in that study. These are scenario outputs. Height and colour observations do not determine wet friction.
- **Suspension.** The four-post test compares to a finer time step of the same equations. The 475 sinusoidal inputs in [the rig study](Dynamics08.md) reduced average numerical disagreement from about 2.59% to 0.091%. A physical spring, tyre and damper test is still required to validate the coefficients.
- **Air and chassis.** The wind rig used 306 disturbances and 51 calm controls. Opposing 5 m/s gusts at 120, 160 and 200 km/h follow the research protocol cited in [the comparison](Dynamics08.md). They test sign, load distribution and yaw response. Measured yaw histories and vehicle-specific wind-tunnel maps remain missing.
- **Brakes.** The [split and changing grip tests](Driving10.md) draw on [UN Regulation 13-H, Annex 6](https://eur-lex.europa.eu/eli/reg/2015/2364/oj/eng). They adapt selected scenarios. The test surface, drivetrain and warning system differ from regulatory testing. There is no certification claim.
- **Engine and tyres on audio.** The [Rust sound study](Acoustics09.md) records gas exchange, cylinder pressure, pipe response, tyre modes and numerical stability. The [completed sound review](Driving09.md) reports the power mismatch and explains why the torque tables remain authoritative.

The figures in this file are regenerated from the Rust source, the projected geometry and the 12 A straight-line trial archive by tests/fleet12.py. The vehicle study index uses the same 17 slots as the game. See [the deployment inventory](Site12.json) for the game binary hash.
