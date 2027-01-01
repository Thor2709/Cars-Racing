# Zandvoort · Final delivery record

1 January 2027 · Evidence compiled at 14.53.36 UTC

## Final verification of 12 A

[Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download the full game](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-12) · [Verification report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Delivery12.md) · [Fleet and brakes](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Illustrated comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-all.pdf)

The release engine reproduced all 544 finish times, every minimum road margin and 12,393 one-second vehicle samples in 68 high-wear races to the recorded precision. The deployed files and offline game are unchanged. The two-file browser check completed a wet race with the network disabled. The managed browser blocked opening a file URL directly, so this check supplied the two files through Playwright. The development cutoff is 1 January 2027 at 14.55.23 UTC. Final transfer and verification follow the cutoff. There is no further development scheduled.


### What the release check establishes

The earlier tests counted individual contact episodes using a special diagnostic binary. The verification replay instead used the exact production engine included in the game. The script rejects a binary with the instrumentation export and requires the hash in each original experiment. Four processes independently instantiated the engine. Each ran the 17-car set with a different combination of wetness, pace and starting wear. The settings and competitors matched the controlled runs.

| Selected set | Finishers | Steps | Vehicle samples | Minimum margin, m |
|---|---:|---:|---:|---:|
| Dry, 90% | 136 | 344,007 | 2,745 | 0.724 |
| Wet, 90% | 136 | 418,507 | 3,439 | 1.114 |
| Dry, 100% | 136 | 340,408 | 2,751 | 0.703 |
| Wet, 100% | 136 | 417,137 | 3,458 | 1.107 |

The game took 1,520,059 simulation steps at 120 Hz. Every step checked projected road clearance for each unfinished car. The comparison included the selected vehicle’s speed and station once a second, plus 49,572 wheel samples of thermal data, pressure and wear. The minimum margin over the entire set was 0.703 m. No corner went outside the road. The replay did not independently recount contact episodes because those counters are absent in production. The diagnostic runs reported none.

The test compares fields rounded to three decimals. It does not claim equality of every internal bit. The minimum margin uses a simplified road boundary. These are controlled simulations. They do not validate friction on a real track.

[Production results](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Production12Check.json) · [Reproduction script](https://github.com/Thor2709/Cars-Racing/blob/main/apex/tests/release12.cjs) · [Complete driving report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving12.md) · [Original raw data](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/grids12)

### Offline and hosted use

The offline package needs only **play.html** and **vehicles.js** together. Network access was disabled before the browser loaded them. Playwright intercepted only those local resources. All 17 cars were in the initial garage data. The test selected DJ with 90% wear, chose wet conditions with gusts and advanced the entire race. Eight entrants finished in 23,664 steps. DJ finished in 197.196 s. No external requests or page errors were recorded. The test confirmed the two-file content. The managed computer refused direct file navigation. Launching by a local double-click therefore remains untested.

For the full website use the private Sites link above. The earlier launch test held back the last large model block and confirmed the game waited for it. The hosted start verified 98 payloads and retrieved 101 files before the ready signal. The browser then tested both model resolutions for all 17 cars, the four skies, instruments, sound and a full race, with zero subsequent requests. The full-detail garage files ship in Hosted. The smaller offline pair uses the driving models.

[Offline check](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Offline12Check.json) · [Hosted launch](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Startup12Check.json) · [File manifest](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Site12.json)

### Rebuilding the binary files

The main source checkout was compiled again with rustc 1.101.0. The engine, voice bank and sound module each matched their shipped bytes, and all 75 native driving tests passed again. Use the following commands from the apex directory. Direct outputs to a scratch directory. Use the supplied voice-bank.bin or rebuild the bank with the sound script in a separate checkout.

    mkdir -p verify
    (cd build && rustc -C opt-level=3 -C strip=symbols --target wasm32-unknown-unknown --crate-type cdylib engine.rs -o ../verify/engine.wasm)
    rustc --edition 2021 -C opt-level=3 -C panic=abort -C strip=symbols --target wasm32-unknown-unknown --crate-type cdylib build/acoustics.rs -o verify/acoustics.wasm
    cmp build/engine.wasm verify/engine.wasm
    cmp build/acoustics.wasm verify/acoustics.wasm

Rust embeds some relative source paths. The sound helper runs from inside build, which shortens the embedded paths and produced a file 24 bytes smaller. Passing build/acoustics.rs from the parent as shown above reproduced the released file exactly. The helper produced an identical 313,344-byte voice bank. The comparison in this section concerns the instrument and sound code only. It does not establish that the sounds match recordings of real cars.

### Delivery identities

- Development source at release was [ba69e00c](https://github.com/Thor2709/Cars-Racing/commit/ba69e00cd4f141d0d4616bb9c74881360eb76e05). The closing commit adds documentation, tests and verification evidence.
- The [GitHub release](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-12) points to 2cb055f71f0a87456e53de4b533575aa32854877. Its main ZIP is a complete project containing 3,150 files. The downloaded archive was 656,425,227 bytes. Every file matched the assembled master. GitHub may regenerate its ZIP container. Its extracted file contents were the basis for the comparison.
- GitHub ZIP SHA-256 when checked was d28f21182ed94324b085a9fc741e9343fc6aeb019782a84a3cba19707f21ac7a.
- Hosted Sites version 13 uses cc4ca373b6c51e52d424c8c25fc304ec86b05ce6. The deployment was confirmed at 14.31.42 UTC. The program checks the end of 30 January 2027 in Amsterdam time. Hosting, subscription terms and service availability are controlled by the platform.
- Engine SHA-256 is 89940d44eb708b010dee91d50253e492a94d4fbb0166a3fcb2b8bd458550033c. The saved 12 A release and the final evidence set use the same game files.

### Scope and limits

The [17-car table](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) lists mass, front and rear balance, propulsive power, road-car peak torque, tyre width, brake diameter, pressures and stopping distances. The eight fictional cars still use a common nominal 50/50 split and a simplified power model. Other estimates include the Holden wagon's fuelled mass and static balance. Current tyres use rig-derived fits and example compound families. The pavement is modelled from geometry and scenarios. It lacks measured local wet friction. The three-zone thermal comparison used one published tyre whose late samples had already been inspected. The work does not establish factory or professional simulator equivalence.

The [acoustics report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md) explains why pressure and gas exchange drive the sound while the vehicle model still determines transmitted torque. The nominated repositories were reviewed. Playback of the linked video was unavailable. Body and track visual work had been paused by the owner. The supplied assets are subject to their individual licences.

[Plan](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Plan.md) · [Development history](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Development.md) · [Source list](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Sources.md) · [Screenshots](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/12)
