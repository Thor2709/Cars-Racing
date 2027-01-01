# What the engine sounds can tell us

**1 January 2027 · 13.46 CET review · 09 A laboratory build**

[Listen to all 20 WAV files](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Code, tests and sounds](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/audio09) · [Driving tests for 08 A](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics08.md) · [Reference register](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/AcousticsSources09.json)

The private game is still **08 A**, Sites version 9. These samples come from a new Rust module compiled to WebAssembly. The module has yet to pass a live browser audio test. Leave the driving model in charge of crank speed and torque while we check the discrepancies below.

## What changed

08 A builds a periodic wave from cylinder count and pulse weights, then filters it as speed and throttle change. That can follow rpm, but opening a valve or changing the length of a manifold cannot alter the gas exchange. The new calculation treats the source of the pressure pulse explicitly. The 17 samples use a common throttle test scaled by engine speed. Each pulls through a simulated shift, then coasts. Their waveform, valve pulses and exhaust returns are calculated locally. No sound library or downloaded recordings are mixed in.

1. **Intake**. Atmospheric pressure and temperature, throttle area, boost request and an estimated charge temperature fill a plenum. A pressure-ratio table estimates reversible flow through the ports and includes choking. The exhaust volumes release hot gas to the atmosphere.
2. **Cylinder**. Each piston follows a slider-crank with valve lift sampled every half crank degree. An energy balance includes enthalpy, wall heat, signed pressure work and an ideal-gas heat capacity that rises with temperature. Fuel is represented by a fresh-charge energy budget. The current model does not track the mass of injected liquid fuel separately. A normalized Wiebe curve releases heat, with a separate pilot and main stage for the diesel.
3. **Exhaust and inlet**. Each pipe carries delayed waves in both directions. At a collector, the pressure is shared and the volume flows balance. The expansion chamber scatters the pulse twice. The open tailpipe sends a negative reflection back. Mean gas temperature changes the propagation speed. The inlet has its own resonator. Additional modes approximate block vibration, valve seating and induction hiss.
4. **Tread**. Each wheel has two driven shear modes and filtered contact noise. Sliding speed and grip use set the onset of oscillation. Mechanical power lost at the patch supplies the excitation. The estimate of shear wave speed is the square root of modulus divided by density. Dividing by four tread depths gives a provisional resonance. Wear reduces that depth. Load, heat and water affect the response.

### A defect caught by the spectrum

At idle, a very small pressure change could reverse the valve flow and generate an unrealistically strong wave on the next step. Disconnecting the returning waves stopped the whistle in a five-engine control run. In the revised calculation the incoming pressure sees the impedance of the pipe. The flow response is divided by one plus the product of incremental nozzle admittance and line impedance. This keeps reflections and bounds the response near pressure equilibrium. The second revision also balances the microphone gains across single and twin banks.

Across the 17 idle tests, energy above 800 Hz fell from 70.15 to 99.68% in the first prototype to 0.15 to 6.14% in the revised one. The 75 revised renders had zero pressure resets, zero frames above 0.93 full scale and a maximum output of 0.817.

These are energy fractions within each render. They are independent of any absolute sound pressure calibration. The first comparison includes gain changes. The separate return-off trial isolates the feedback path. At 3,000 rpm all 17 engines gave exactly the predicted number of firing events over two seconds. A loud harmonic or an individual bank can still dominate the spectrum.

## One cylinder at 3,000 rpm

The comparison uses 80% throttle, 80% nominal boost where fitted and the same atmosphere. The peak is for the first cylinder over one settled cycle. The final column compares separate idle tests. The first eight engine designs are assumptions for fictional vehicles. All pipe lengths and valve timings are estimates. A dimensional match alone cannot establish the recorded sound of a car.

| Vehicle | Cyl. | Bore × stroke, mm | cm³ | Compression ratio | Firings/s | Peak bar | Idle energy above 800 Hz, % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Boost | 4 | 86 × 86 | 1998 | 8.6 | 100 | 107.5 | 99.3 → 0.5 |
| DJ | 4 | 86 × 94 | 2184 | 9 | 100 | 103.8 | 98.7 → 0.3 |
| Wingo | 4 | 85 × 88 | 1997 | 8.8 | 100 | 105.0 | 99.1 → 0.5 |
| Snot Rod | 8 | 107.95 × 95.25 | 6974 | 8.6 | 200 | 78.9 | 99.7 → 2.4 |
| Lightning McQueen | 8 | 105 × 84.2 | 5833 | 12 | 200 | 74.8 | 99.6 → 3.4 |
| Sally | 6 | 96 × 78 | 3387 | 11.3 | 150 | 75.8 | 99.7 → 4.9 |
| Doc Hudson | 6 | 96.84 × 114.3 | 5051 | 7.2 | 150 | 46.7 | 97.7 → 0.8 |
| The King | 8 | 109.2 × 95.25 | 7137 | 11.5 | 200 | 77.8 | 99.2 → 3.3 |
| Porsche 944 Turbo S | 4 | 100 × 78.9 | 2479 | 8 | 100 | 81.0 | 97.4 → 0.1 |
| Porsche 911 Turbo S (930) | 6 | 97 × 74.4 | 3299 | 7 | 150 | 72.3 | 94.8 → 0.4 |
| Aston Martin DB5 | 6 | 96 × 92 | 3996 | 8.9 | 150 | 60.4 | 98.5 → 0.7 |
| V8 Vantage (1977) | 8 | 100 × 85 | 5341 | 9.25 | 200 | 61.5 | 99.3 → 2.6 |
| V8 Vantage (2005) | 8 | 89 × 86 | 4280 | 11.3 | 200 | 76.1 | 83.6 → 6.1 |
| Aston Martin Vantage | 8 | 83 × 92 | 3982 | 8.6 | 200 | 109.8 | 95.8 → 0.5 |
| BMW 730d xDrive M Sport | 6 | 84 × 90 | 2993 | 16.5 | 150 | 128.6 | 88.8 → 1.7 |
| Volvo V70 R | 5 | 83 × 93.2 | 2521 | 8.5 | 125 | 91.9 | 92.0 → 0.4 |
| Holden SS V Redline | 8 | 103.25 × 92 | 6162 | 10.7 | 200 | 72.6 | 70.2 → 1.9 |

For the 2005 Vantage, the specialist sheet gives 11.3 while a second catalogue gives 10.5. The current model uses the first value. The DB5 uses an estimated 8.9. The Vantage twin-turbo uses a family bore and stroke with the factory model's compression specification. The 930 is the late 330 PS WLS version. The automatic Volvo has a different low-speed torque limit from the manual. The estate references include the [published firing sequences](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/EstateSpecs.json). The other order and bank assignments should be checked against model-year repair documents. The sound profiles are editable in motor_spec.rs.

## Is it safe to take wheel torque from the audio model?

Mean absolute error across 18 comparison points is **14.3%**. The mean is 12.8% at torque peaks and 15.7% at rated power. The Volvo misses the automatic version’s torque limit at low speed even though its rated power agrees to within 1 kW. The DB5 is about 65 kW low at rated speed. The results rule out letting this first sound model set wheel torque.

The shaft estimate integrates indicated work over 32 cycles after 24 warm-up cycles. Each engine runs at wide-open throttle with maximum requested boost. The gas exchange already includes pumping. We deduct a separate estimate of rubbing and accessory losses. With mean piston speed U in m/s and peak cylinder pressure P in bar the trial uses 0.24 + 0.033 U + 0.002 U² + 0.005 P bar. The coefficients are engineering assumptions. The shaft.csv columns also show the result of changing this loss by ±40%. The target columns come from the game's production-car specification table. A manufacturer rating is a comparison point, not a measured torque curve from the exact vehicle.

| Vehicle | rpm | Target Nm | Model Nm | Δ | rpm | Target kW | Model kW | Δ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Porsche 944 Turbo S | 4000 | 350 | 355 | +1.5% | 6000 | 183.9 | 177.1 | -3.7% |
| Porsche 911 Turbo S (930) | 4000 | 432 | 454 | +5.1% | 5750 | 242.7 | 228.3 | -5.9% |
| Aston Martin DB5 | 4500 | 380 | 292 | -23.1% | 5500 | 210.3 | 145.0 | -31.1% |
| V8 Vantage (1977) | 4000 | 515 | 440 | -14.5% | 5800 | 279.6 | 223.1 | -20.2% |
| V8 Vantage (2005) | 5000 | 409 | 364 | -11.0% | 7000 | 283.4 | 224.5 | -20.8% |
| Aston Martin Vantage | 2000 | 800 | 860 | +7.5% | 6000 | 500.1 | 387.1 | -22.6% |
| BMW 730d xDrive M Sport | 2000 | 620 | 575 | -7.3% | 4000 | 195.0 | 217.3 | +11.4% |
| Volvo V70 R | 1850 | 350 | 452 | +29.1% | 6000 | 219.9 | 220.1 | +0.1% |
| Holden SS V Redline | 4400 | 570 | 475 | -16.6% | 6000 | 304.0 | 226.2 | -25.6% |

The next tests separate boost control, residual gas, pumping, speed-dependent filling and friction. A gain adjustment to the loudspeaker cannot fix an engine power error. A parameter fit to these two points must be checked on the rest of the curve and on a different operating condition.

## Tyres during a controlled slide

All six runs use the same artificial slip ramp. Except for the deliberate stationary case, speed is 29 m/s. The loaded cases use 3,400 N per tyre. The band level is measured from 850 to 3,200 Hz at 1.57–2.22 s, with engine gain set to zero. The airborne case retains wind noise and the no-work case retains rolling noise. The silent case measures a stationary car. A dash means there is no meaningful squeal tone.

| Test | Dominant Hz | Band level, dBFS |
| --- | ---: | ---: |
| Dry | 1014 | -26.8 |
| Wet | 1014 | -36.0 |
| 65% wear | 1645 | -26.7 |
| No sliding work | — | -61.4 |
| No load | — | -63.8 |
| Zero vehicle speed | — | Silence |

The [JSME tyre squeal paper](https://www.jstage.jst.go.jp/article/jsme1958/27/231/27_231_2016/_article/-char/en) reports onset around 1.1 to 1.7 m/s in its tests and an inverse relationship between frequency and tread thickness. The speed interpolation, wet attenuation and modal damping are design choices. Tyre-specific measurements on the relevant pavement are still missing. The 9 dB change is a result of this model and the selected input.

## Numerical checks and performance

- The 136 independent gas trials cover idle, 40% and full throttle at 3,000 rpm, and full throttle at 88% of the limiter. Each uses 15 warm-up cycles and 15 measured cycles. All expected firing counts matched. Comparing the 24 and 48 kHz runs gives 0.33% mean and 0.88% worst absolute indicated-torque error relative to 48 kHz.
- Replacing constant heat capacity and improving the mass and energy updates reduced the maximum mass balance residual from about 26.22 mg to 0.00052 mg over the test. The maximum thermal balance residual dropped from about 5.22 J to 0.00047 J. Peak temperature moved from about 3,186 K to 2,803 K. The throttle bypass also changed. These are joint changes in the model, not a controlled comparison of heat capacities alone.
- The audio renderer used 128 stereo frames per callback and fixed memory. Median elapsed callback costs ranged from 2.66 to 9.46% of a block on this host. Competing race simulations caused long delays, sometimes beyond a block. These measurements are insufficient to certify smooth playback. Repeat in an isolated browser and check the worklet on a phone.
- The gas equations run at approximately 24 kHz when the output rate is 48 kHz. Fractional delays, radiated sound and the tyre modes run at the output rate. Audio remains separate from the 120 Hz driving and 600 Hz suspension solvers.
- The 08 A race campaign and revised steering trial are kept separate. The latter improves the requested path by estimating the room needed to cancel lateral speed. Across the five problem segments, six edge excursions became zero. Worst clearance improved from −0.36 to +0.84 m. Track geometry, tyre forces and measured car positions did not change.

The 08 A test has completed 748 of 1,632 races, with 5,984 finishes and 542 individual samples across the edge. The separate steering candidate has completed 238 of 544 races, with 1,904 finishes, 4,032 passes, 0 samples across the edge, 0 vehicle contacts and 0 barrier contacts. Tests count each 120 Hz frame outside the line. One excursion can account for many samples. The illustration was captured earlier, after 170 candidate races.

## Evidence and limits

The [MIT engine course](https://ocw.mit.edu/courses/2-61-internal-combustion-engines-spring-2017/) provides the pressure-work, gas exchange, heat transfer, diesel and friction framework. [Julius O. Smith's junction treatment](https://www.dsprelated.com/freebooks/pasp/Kelly_Lochbaum_Scattering_Junctions.html) informs the scattering equations. The [Engine Simulator sources](https://github.com/ange-yaghi/engine-sim/tree/85f7c3b959a908ed5232ede4f1a4ac7eafe6b630) and the [Community Edition distribution](https://github.com/Engine-Simulator/engine-sim-community-edition) were reviewed separately. This is an independent Rust design. No code or recordings were copied from those projects. The linked YouTube demonstration could not be played here, so no direct video or microphone comparison is claimed.

The [reference register](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/AcousticsSources09.json) identifies 46 retrieved records, including published abstracts, model specifications and software documentation. These records supplement the 08 A dynamics register and can overlap with it. The calculations use a single zone per cylinder, imposed crank speed, simplified heat release, nominal boost and linear waveguides. They do not resolve a turbine map, a three-dimensional flame, exhaust after-treatment, valve-seat measurements, body transfer paths or absolute sound pressure at the driver's ear. Matching a studio or vehicle recording requires further data.

The downloadable sample set is 48 kHz, stereo, 16-bit PCM. Its SHA-256 is `f631d16595d2c216b59b587945c32e4343e138bd79e30bccc499ff661431e8b5`. The audio module SHA-256 is `13060010a937043b16c1b42242267c0ef2d4a814723b199a47d9493b60be8a9b`.
