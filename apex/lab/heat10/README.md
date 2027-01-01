# Recreate the 10 A tyre and road experiments

The baseline is 09 A with a test-only function for setting a uniform initial tyre temperature on the bench. The first candidate had an incorrect heat split. The calibrated candidate is a separate directory. Full engine binaries, Rust sources, test inputs and simulation output are included for all three. None of these test-only functions can change the road tyres in the game unless the test surface has explicitly been selected.

## Reproduce in a scratch directory

Each variation has a build folder, a full.json log and a hold.csv cornering test. The engine uses the relative packed, production and env data installed in the complete ThreeJS/build-equivalent folder, or in the repository at apex/build. For the offline archive, the lab is Engineering/lab/heat10 and the project is ThreeJS. From the repository root run the following in Bash, with Node, rustc and Python installed.

```sh
study="$PWD/apex/lab/heat10"
project="$PWD/apex/build"
tmp=$(mktemp -d)
for version in baseline initial calibrated
do
  dst="$tmp/$version"
  mkdir -p "$dst"/{build,audit}
  cp -a "$study/tests" "$dst/tests"
  cp -a "$study/$version/build/." "$dst/build/"
  cp -a "$project/env" "$project/packed" "$project/production.json" "$dst/build/"
  cp "$study/data/points.csv" "$dst/audit/"
  variant=current
  if test "$version" = baseline
  then variant=previous
  fi
  (cd "$dst" && node tests/temperature.cjs audit/full.json && bash tests/thermal-fit.sh "$variant")
done
(cd "$tmp/initial" && python tests/prepare_tuning.py && rustc -Awarnings -C opt-level=2 build/adjust10.rs -o audit/tune && python tests/fit_heat.py)
(cd "$tmp/calibrated/build" && rustc -Awarnings -C opt-level=1 --test engine.rs -o ../audit/check && ../audit/check --test-threads=1)
```

Tests compile in the scratch tree. Use the calibrated version for the current regression suite. Its seven new test groups and the unloaded cooling check account for the eight extra Rust tests. The initial version is a preserved experiment, including its limitations. A vehicle at rest with the road test disabled cannot be preheated from the test interface.

### Data and units

The driver repeats a straight-line stop, two cornering cases and split-friction braking. All wheel forces, brake pressure, shaft response and chassis motion are from the actual engine. The 19 cases per car retain the same measurement start geometry. Only the wet80 case changes the initial speed to 80 km/h. Steering cases use a fixed analogue input. Distance is longitudinal progress on the straight, so it is unsuitable as path length through a turn. The last fraction of a tick is interpolated at 0.12 m/s. The first heat check is made after one solver step. The pressure log uses the value applied at the start of each step.

The thermal_data ABI exposes 20 floats per wheel, in front left, front right, rear left and rear right order, followed by the next car. Channels 0 to 5 are the left, centre and right strips, gas, rim and contact-weighted temperature in degrees C. Channels 6 to 10 are mechanical input, road transfer, air and other losses, stored power and numerical clipping in watts. Channels 11 to 13 are strip weights. Channels 14 to 17 contain vertical hysteresis, rolling, brake and slip power. Channels 18 and 19 are effective airflow in m/s and local film depth in mm. Shocks have their own independent dissipation. The thermal check tests local rates, before surface deposition and weather relaxation.

The reference driver uses 60 km/h, 4,000 N, 8 degrees and a 205/65 R15 tyre. Mode 0 forces the heat source with the digitized lateral coefficient. Mode 1 closes the loop on the tyre force. Speed and load remain controlled in both modes. The first value of each zone uses the chart. The starting bulk temperature of 36 °C, air and pavement at 25 °C, rolling coefficient 0.011, friction parameter 1.13, 0.313 m rolling radius and initial 230 kPa are assumptions. Run the compiled driver with optional arguments after the CSV path to vary air and road temperature, bulk temperature, dry surface factor and rolling coefficient.

### Measurement source

The CSV is a numerical estimate read from the coloured traces in figures 14 and 15 of [Alcázar Vargas et al., Sensors 22, 6380, 2022](https://doi.org/10.3390/s22176380), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The chart line thickness limits precision. Sensor 5 is interpolated at 13 s where two lines cross. The original files are not included. Download [figure 14](https://mdpi-res.com/sensors/sensors-22-06380/article_deploy/html/images/sensors-22-06380-g014.png) and [figure 15](https://mdpi-res.com/sensors/sensors-22-06380/article_deploy/html/images/sensors-22-06380-g015.png) to one folder and run python tests/digitize_tread.py FOLDER audit/points.csv with NumPy and Pillow. Source fingerprints are recorded in ThermalSources10.json.

The fit uses SciPy least squares, on the measured-force replay at a 0.1 s step. It scores 18 instants from 5 to 90 seconds and regularizes the parameters around stated priors. The runtime and validation operate at 120 Hz, with rounded coefficients. The remainder of the trace was already inspected and is a consistency check on later times. Test the work on other tyres before treating any calibration as general. The rig protocol is unrelated to the independent manufacturer's power curves used for acceleration.
