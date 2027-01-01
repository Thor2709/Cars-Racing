# Listen to the 09 A bench study

The 17 engine samples in [samples](samples) play a common scripted pedal sequence. Start with the volume low. Each engine idles, pulls to 93.5% of its configured cut speed, cuts ignition for a shift, accelerates again and runs down. The simulated sound is driven by prescribed rpm, throttle and boost. The gearbox, tyre and differential forces are disconnected for this test. The samples are 48 kHz stereo, at their generated relative levels. The last three clips isolate the tyres in dry, wet and worn conditions using the same slip history.

## Reproduce the results

Run from this folder. The Rust compiler needs its wasm32-unknown-unknown target. Node runs the binary directly. Python uses NumPy for the spectral analysis. No live game, external recording, Internet connection or music is needed for the tests. The commands write to stage.

```sh
mkdir -p stage
rustc --edition 2021 -C opt-level=3 -C panic=abort -C strip=symbols --target wasm32-unknown-unknown --crate-type cdylib build/acoustics.rs -o stage/check.wasm
rustc --edition 2021 -Awarnings -C opt-level=3 build/test_gas.rs -o stage/gas
stage/gas > stage/gas.csv
node tests/bench.cjs stage/check.wasm stage/revised
node tests/bench.cjs tests/before.wasm stage/earlier
python tests/analyse.py stage/earlier stage/revised
node tests/cycle.cjs stage/check.wasm stage/cycle
node tests/shaft.cjs stage/check.wasm > stage/power.csv
```

The prior folder contains the earlier trial's acoustic sources. Use prior/acoustics.rs with prior/gas.rs and prior/sound_path.rs plus the same build/motor_spec.rs and build/contact_sound.rs. The early d1.csv is a historical thermal experiment with constant heat capacity. The default test_gas.rs reproduces the updated d2.csv trial without returned pressure, while cycle.cjs and shaft.cjs include the acoustic returns. Timing columns vary with host load.

## Interface

Each WebAssembly instance owns one engine. audio_init(sampleRate, id) accepts 0 through 16 and returns a maximum frame block of 512. All data are 32-bit floats. Write the following values into audio_params(), call audio_generate(frames), then read interleaved stereo floats from the returned address. The first 25 ms are silent followed by an 84 ms startup fade. The worklet and driving telemetry integration are still in development in this snapshot.

| Slot | Unit or meaning |
| --- | --- |
| 0–4 | Catalogue index, rpm, throttle fraction, boost fraction, ignition fraction |
| 5–7 | Ambient kelvin, pressure in Pa, vehicle speed in m/s |
| 8–11 | Engine, tyre, cockpit and output levels in the range 0–1 |
| 12 + 8w through 19 + 8w | Wheel w sliding speed in m/s, power lost in W, load in N, grip use, wear, tread °C, water and roughness |
| 44–47 | Reserved |

The tests and data use zero-based IDs. Sample filenames use one-based numbers. The car order follows the in-game catalogue. The gas calculation is a single-zone ideal-gas approximation. Valve timing, runner length, wall loss, microphone gain and breakaway parameters are estimates. The combustion model has no authority over the driven wheels in this study.
