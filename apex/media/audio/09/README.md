# What the car does under throttle and braking

Every file includes a launch and a stop from the active Rust and WebAssembly driving and sound engines. Begin with the volume low. These are simulated sounds. The engines share no recorded samples and no music is present.

After half a second with the brakes on, the car accelerates with full throttle for six seconds and then brakes as hard as its ABS allows. The driver holds the wheel straight. The 32 °C synthetic road is dry with 20 °C air. The last section shows how engine and tyre noise change as the car stops. The surroundings and other cars are silent. All signals are generated in the game modules at 48 kHz stereo. This controlled test sends a new control packet on every physics tick at 120 Hz. In a browser the worklet receives the latest state once per rendered frame.

Starting speeds vary considerably. These distances **cannot rank braking performance**. For a controlled comparison, use the dry, damp and wet stops from 100 km/h in the dynamics report.

| Recording | Speed when braking starts, km/h | Brake work, kJ | Tread work, kJ |
| --- | ---: | ---: | ---: |
| [Boost](01-Boost.mp3) | 149.14 | 983.6 | 167.1 |
| [DJ](02-DJ.mp3) | 140.20 | 998.5 | 151.7 |
| [Wingo](03-Wingo.mp3) | 147.40 | 917.7 | 158.6 |
| [Snot Rod](04-Snot-Rod.mp3) | 150.42 | 1208.6 | 190.7 |
| [McQueen](05-McQueen.mp3) | 156.44 | 1271.2 | 217.9 |
| [Sally](06-Sally.mp3) | 140.41 | 925.4 | 151.5 |
| [Doc Hudson](07-Doc-Hudson.mp3) | 135.13 | 1045.4 | 166.4 |
| [The King](08-The-King.mp3) | 154.76 | 1256.4 | 211.8 |
| [944 Turbo S](09-944-Turbo-S.mp3) | 102.98 | 498.7 | 101.5 |
| [930 Turbo S](10-930-Turbo-S.mp3) | 111.47 | 574.3 | 99.5 |
| [DB5](11-DB5.mp3) | 91.56 | 420.5 | 93.2 |
| [V8 Vantage 1977](12-V8-Vantage-1977.mp3) | 109.73 | 712.9 | 155.5 |
| [V8 Vantage 2005](13-V8-Vantage-2005.mp3) | 115.13 | 719.3 | 149.4 |
| [Vantage Twin Turbo](14-Vantage-Twin-Turbo.mp3) | 146.44 | 1285.8 | 290.4 |
| [BMW 730d](15-BMW-730d.mp3) | 102.43 | 663.4 | 106.3 |
| [Volvo V70R](16-Volvo-V70R.mp3) | 86.78 | 447.7 | 71.2 |
| [Holden SSV Redline](17-Holden-SSV-Redline.mp3) | 108.40 | 757.5 | 158.0 |
