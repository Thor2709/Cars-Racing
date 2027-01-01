# What you hear under acceleration and braking

**Apex Run · 09 A · 1 January 2027 · 14.16 CET review · data cut 13.10 UTC**

[Private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [All 17 driving recordings and traces](https://drive.google.com/open?id=1gUoEumA3bnRRaD1hJQWOLBBe9A-yoeLi) · [Comparison sheets](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80) · [Sources](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/AcousticsSources09.json)

**09 A has passed local release tests.** In the garage choose a vehicle, start the race and accelerate. Listen through a shift, lift completely and brake. Switch cameras to hear how the path changes. A browser may require a button press to turn on sound. This page supersedes the earlier bench report for the live game. The reference artwork in the comparison sheets is archival.

## What the physics controls

The player engine now runs a separate Rust/WebAssembly pressure solver. It receives shaft speed, throttle, boost, firing state and atmospheric conditions from the race. The four contact sources receive load, dissipated slip power, local slip and thermal state. The race still sets wheel force and engine torque. This avoids feeding an uncalibrated pressure estimate into traction control.

The inlet and exhaust model can move gas in either direction. Gas exchange remains signed, but the outgoing pressure excitation distinguishes hot blowdown from reverse flow. Previously 9 of 17 sweeps grew louder on the first part of the coast. Now 0 do. Measuring 3.99–4.25 seconds and 4.43–4.69 seconds, the average change in level across vehicles went from **-0.69 to -17.17 dB**. These are digital RMS ratios within a test, independent of speaker volume. The early and final modules also differ in gain and filtering.

Instead of running eight live thermodynamic solvers, the other seven vehicles use phase-aligned responses calculated by the same equations before launch. Each of 17 engines has six engine speeds and three load settings, 306 responses in all. Runtime interpolation follows rpm and throttle. The browser downloads the bank with the other assets. This reduces processing cost but omits some of the individual cylinder transients of the foreground solver.

## Seventeen starts

The driver applies the brake for half a second, accelerates for six seconds then brakes for 5.5 seconds. The generated straight is dry at 32 °C with 20 °C air. The 120 Hz run supplies one state per 400 output samples at 48 kHz. The interactive sound system receives the most recent state on render frames. The recordings are from the same compiled simulation, with deterministic updates. The energy columns are the model's integrated work over the clip. Braking starts at different speeds, so the times are unsuitable for ranking brake performance. The end threshold is 0.5 m/s.

| Vehicle | At pedal, km/h | To threshold, s | Brake work, kJ | Tread work, kJ | Early lift, dB | Final lift, dB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boost](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/01-Boost.mp3) | 149.1 | 3.08 | 983.6 | 167.1 | -5.9 | -23.5 |
| [DJ](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/02-DJ.mp3) | 140.2 | 2.92 | 998.5 | 151.7 | -7.4 | -25.6 |
| [Wingo](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/03-Wingo.mp3) | 147.4 | 2.99 | 917.7 | 158.6 | -4.6 | -21.7 |
| [Snot Rod](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/04-Snot-Rod.mp3) | 150.4 | 3.20 | 1208.6 | 190.7 | +1.1 | -14.0 |
| [McQueen](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/05-McQueen.mp3) | 156.4 | 3.17 | 1271.2 | 217.9 | +4.7 | -8.7 |
| [Sally](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/06-Sally.mp3) | 140.4 | 2.96 | 925.4 | 151.5 | +4.0 | -13.3 |
| [Doc Hudson](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/07-Doc-Hudson.mp3) | 135.1 | 2.85 | 1045.4 | 166.4 | +7.1 | -13.5 |
| [The King](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/08-The-King.mp3) | 154.8 | 3.18 | 1256.4 | 211.8 | +5.2 | -10.1 |
| [Porsche 944 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/09-944-Turbo-S.mp3) | 103.0 | 2.70 | 498.7 | 101.5 | -1.6 | -18.1 |
| [Porsche 911 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/10-930-Turbo-S.mp3) | 111.5 | 2.75 | 574.3 | 99.5 | -4.0 | -21.5 |
| [Aston Martin DB5](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/11-DB5.mp3) | 91.6 | 2.70 | 420.5 | 93.2 | +8.7 | -10.3 |
| [Aston Martin V8 Vantage ’77](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/12-V8-Vantage-1977.mp3) | 109.7 | 2.72 | 712.9 | 155.5 | +5.2 | -12.9 |
| [Aston Martin V8 Vantage ’05](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/13-V8-Vantage-2005.mp3) | 115.1 | 2.83 | 719.3 | 149.4 | +4.4 | -13.1 |
| [Aston Martin Vantage](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/14-Vantage-Twin-Turbo.mp3) | 146.4 | 3.52 | 1285.8 | 290.4 | -5.0 | -21.9 |
| [BMW 730d xDrive](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/15-BMW-730d.mp3) | 102.4 | 2.38 | 663.4 | 106.3 | -19.6 | -25.0 |
| [Volvo V70 R](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/16-Volvo-V70R.mp3) | 86.8 | 2.22 | 447.7 | 71.2 | -8.8 | -27.3 |
| [Holden SS V Redline](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/audio/09/17-Holden-SSV-Redline.mp3) | 108.4 | 2.84 | 757.5 | 158.0 | +4.8 | -11.4 |

[Full traces](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/audio/09) · [Energy and speed results](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/DriveSound09.json) · [Test procedure](https://github.com/Thor2709/Cars-Racing/blob/main/apex/tests/sound-drive.cjs)

## How far can the sound model predict actual engine power?

Mean absolute relative difference across 18 rated points on the nine production engines is **14.37%**. The table compares gross cycle work after an estimated friction loss with the configured rated target. It is an engineering cross-check, with no independent dynamometer trace. Assumed valve area and timing, residual gas, combustion heat release, boost and mechanical friction remain important uncertainties. The road car torque curves still drive the gearbox. The first eight designs are excluded from this power comparison. The 2005 Vantage compression ratio remains unresolved between sources.

| Vehicle | rpm | Configured kW | Estimated kW | Difference |
| --- | ---: | ---: | ---: | ---: |
| Porsche 944 Turbo S | 4000 | 146.6 | 148.5 | +1.3% |
| Porsche 944 Turbo S | 6000 | 183.9 | 177.5 | -3.5% |
| Porsche 911 Turbo S | 4000 | 181.0 | 189.6 | +4.8% |
| Porsche 911 Turbo S | 5750 | 242.7 | 228.2 | -6.0% |
| Aston Martin DB5 | 4500 | 178.9 | 136.7 | -23.6% |
| Aston Martin DB5 | 5500 | 210.3 | 144.7 | -31.2% |
| Aston Martin V8 Vantage ’77 | 4000 | 215.8 | 184.1 | -14.7% |
| Aston Martin V8 Vantage ’77 | 5800 | 279.6 | 222.3 | -20.5% |
| Aston Martin V8 Vantage ’05 | 5000 | 214.4 | 190.0 | -11.4% |
| Aston Martin V8 Vantage ’05 | 7000 | 283.4 | 223.7 | -21.1% |
| Aston Martin Vantage | 2000 | 167.6 | 180.0 | +7.4% |
| Aston Martin Vantage | 6000 | 500.1 | 386.2 | -22.8% |
| BMW 730d xDrive | 2000 | 129.9 | 120.4 | -7.3% |
| BMW 730d xDrive | 4000 | 195.0 | 216.9 | +11.2% |
| Volvo V70 R | 1850 | 67.8 | 87.4 | +28.9% |
| Volvo V70 R | 6000 | 219.9 | 218.9 | -0.5% |
| Holden SS V Redline | 4400 | 262.6 | 218.1 | -17.0% |
| Holden SS V Redline | 6000 | 304.0 | 226.1 | -25.6% |

[Pressure, friction and work](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Audio09Power.csv) · [Earlier model analysis and Engine Simulator review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Acoustics09.md) · [Road, brake, suspension and tyre comparisons](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics08.md)

## Release checks

* **Browser startup.** Held one real car block and checked that the garage stayed locked at 97/98. All 98 packet checks passed. The local production harness counted 101 successful startup requests and 235,927,387 bytes. Disconnected the network, selected 17 cars at both levels of detail, visited four lighting states and the telescope, exercised the live worklet, muted and unmuted, and finished a full eight-car lap. There were zero post-garage requests. The label in the index was updated for the release. The game code and data tested are the same.
* **Browser audio.** 17 selections each at 44.1 and 48 kHz in AudioWorklet, plus three fallback checks at 48 kHz. The disconnected race held the same 4,803.66 rpm in the worklet input and the instrument reading at the sampled instant. This verifies connection and basic activity. It cannot establish audio deadlines on every phone or the actual sound pressure inside the cockpit.
* **Bench.** 62 Rust checks passed. The final set of 75 sound renders had no numerical guard interventions and peaked at 0.592 full scale. All 17 firing counts matched at 3,000 rpm. The highest idle energy fraction above 800 Hz was 8.45%. Test timing on a busy shared machine is unsuitable as a guarantee of audio continuity.
* **Steering.** Limit steering demands using cross-track velocity and whether the front of the car can reach the edge. Five matched, previously troublesome replays went from six road-edge events to zero, and minimum clearance went from −0.362 to +0.836 m. The wider focused test with the same steering source has 442 of 544 races logged here, 3536 finishers, 0 off-road samples, 0 car-contact starts, 0 rail-contact starts and 0 overlap flags. Its compiled module predates the read-only sound telemetry interface. Separately the previous 08 A grid has 1020 of 1,632 races recorded in this cut. This larger sample uses different weather coverage and cannot provide a direct failure-rate comparison.
* **Reproduction.** A repeated hosted build matched the packaged web files. The offline bootstrap can serialize keys in a different order. A second build was compared by data and decoded resources. The offline pair was tested through local HTTP. Direct file launch could not be confirmed in the managed browser.

[Load and race](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Startup09Check.json) · [Browser measurements](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Audio09Browser.json) · [Engine tests](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Audio09Bench.json) · [Steering](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Candidate09.json) · [Earlier grid](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Grid08.json)

## External comparisons and limits

The [NASA choking derivation](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html) provides an ideal-gas limit for port flow. [Cantera's piston example](https://cantera.org/stable/examples/python/reactors/ic_engine.html) separates an inlet reservoir, moving wall, cylinder and exhaust. Its species chemistry and numerical integration go beyond the fresh-charge and prescribed burn law here. The pressure path in the game is a time-delay approximation. The [COMSOL muffler model](https://www.comsol.com/model/automotive-muffler-3) shows the geometry-dependent transmission loss a designer can examine with a full acoustic field. We lack measured exhaust geometry and impulse responses for those comparisons.

[Linear Interpolation | Physical Audio Signal Processing](https://www.dsprelated.com/freebooks/pasp/Linear_Interpolation.html) · [SI Core Engine](https://www.mathworks.com/help/autoblks/ref/sicoreengine.html) · [CI Core Engine](https://www.mathworks.com/help/autoblks/ref/cicoreengine.html) · [Mapped SI Engine](https://www.mathworks.com/help/autoblks/ref/mappedsiengine.html)

The two Engine Simulator repositories supplied in the brief were reviewed. Access to the video did not yield playable media. No audio was taken from it. Absolute sound level, tyre squeal spectra, transient torque and the road texture at Zandvoort still need measured references. No new vehicle or circuit artwork was produced.

**1 January 2027 · 14.16 CET · 09 A**  

- The release includes engine gas exchange, separate intake and exhaust wave paths, four tyre contact sources and a lower cost distant engine bank. Reproduced the web build, tested the complete download gate, disconnected for racing and checked the resulting wheel and sound signals. [Evidence](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md)
- Owner direction received at 12.55.23 UTC. Freeze all development at **14.55.23 UTC on 1 January 2027**. Finish the final Drive and GitHub delivery and verification, then end activity. This replaces the open-ended development schedule further down. Keep car and circuit artwork frozen. Do not initiate any recurring task. The existing site availability setting is separate.
- Until the freeze, prioritize matched tyre, brake and pavement tests at the same speed, controlled thermal histories, and the remaining race matrix. Record the surface in every comparison. Leave unresolved real-world calibration gaps explicit.
- Preserve a full project snapshot, sources, compiled assets, known issues, plan, report, diagrams and listening tests with each handoff.
