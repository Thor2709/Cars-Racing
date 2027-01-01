# Measuring cost without changing the forces

These experiments start with 10 A. Recompute the binary using the same Rust target and toolchain, or use the included WebAssembly for a direct rerun. Build and run from the repository layout. The installer expects the same sibling files as the main Rust source. Use a separate throwaway copy of the project for each experiment.

- **10 A** contains the three-zone tread. The game runs 120 steps per second for each of eight cars. Every step includes five suspension substeps.
- **Spin** moves the terms invariant during the wheel spin iterations outside the solve. It omits the trial at zero only when a conservative torque bound makes stopping impossible. All near-zero paths still run the full brake test.
- **Section** adds the cache of tyre dimensions, powers and rotor properties. Rust calculates 34 entries once. The nonstandard tyre path checks all input dimensions and computes new values when necessary. Pressure, temperature and load stay dynamic.
- **Grid** adds more accurate instrument readings before motion and on recovery. The selected car's warm/cold pressure and initial road temperature are populated before the first contact step. This is the later candidate for 11 A.

The `build/` directories contain changed Rust sources for each trial and an executable with the actual simulation. Copy the variant's sources onto the same 10 A build to compile from scratch. Do not combine them cumulatively. All paths in the examples assume an apex working directory. See the test programs for the argument order.

    node tests/timing10.cjs work.json lab/solver11/live/build/engine.wasm lab/solver11/section/build/engine.wasm
    node tests/temperature.cjs result.json 0 17 lab/solver11/section/build/engine.wasm
    node tests/wasm-profile.cjs cpu.json path/to/unstripped.wasm
    node tests/replay11.cjs replay.json lab/solver11/live/build/engine.wasm lab/solver11/grid/build/engine.wasm

For function names use rustc -C opt-level=3 -C strip=none --target wasm32-unknown-unknown --crate-type cdylib engine.rs from the build directory. CPU percentages from the profile are sampled self time. Repeated setup is included there. The timing program excludes loading, starts, warmup, graphics, I/O and audio. It uses a single Node process and swapped order over six weather, vehicle and wind choices, and reports time per physics tick in batches of 60. Each run includes new compilation and scheduling effects. Timings are only comparable within a pair. No mobile device was measured. Diagnostic replays compare states entered into the dashboard on every frame with additional vehicle, tyre and standings fields each second. The programmed starting differences before the first step are intentional.
