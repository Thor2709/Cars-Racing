# Development report · 31 December 2026

## Checkpoint 01

This is a playable development build. Eight film cars can be driven and inspected. All fourteen Zandvoort bends are connected. Daylight, sunset and a fictional night setup are available. Five stages still need work. They are matching character shape and materials across more views, adding the seven real vehicles, refining the circuit, validating vehicle dynamics, and profiling performance on real hardware.

### Car work

The supplied glTF files were separated into parts, oriented and rescaled. A studio camera was solved against individual reference silhouettes. The pipeline deforms the original shapes, adds new geometry, reworks paint and decals and names movable components. The game and inspection models share the same fundamentals. Full-resolution master assets use a 4096-pixel paint atlas. Smaller maps can remain appropriate for lamps, hardware or a face. No process can restore missing photographic detail just by resampling.

| Car | Revisions | Remaining checks |
|---|---|---|
| Boost | Projectors, bodywork, carbon weave, wheels, splitter, pressure bottles, twin rear wing and exhausts | Ground clearance and the partly occluded wing in the night frame |
| DJ | Side speakers, rear cabinet and cones, turntable, faders, illuminated equalizer, eyes and bumper | Cabinet depth, brighter rim highlights and windshield detail. The original GLB ends 2,348 bytes early in a JPEG. |
| Wingo | Five aerofoils, seals, hardware, nose intakes, projectors, mirrors, flares and exhaust | Wing thickness, translucent green trim and lower lip |
| Snot Rod | Blower, throttle plates, side pipes, slicks and graphics | Nose lift and rear tyre silhouette need separate neutral and moving checks |
| Lightning McQueen | 95 graphics, lightning flash, logos, hood pins, lamp graphics, grille, fasteners, expressions and outlets | Mouth corners, hood curvature and race-wear placement |
| Sally | Lamp bezels, wheel hubs, trim, crest, movable spoiler and pinstripe | Rear quarter glass, reflections and spoiler reveal |
| Doc Hudson | Hood ornament, grille, chrome, fins, whitewalls, alternate wheels, race graphics and headset | Dirt-wheel stance and highlights under outdoor light |
| The King | 43 markings, Dinoco art, contingency marks, chin, side exhausts and wing hardware | Sponsor microtype, nose rake, roof and wing alignment |

The stock-car lamp graphics stay printed. The tuners have coloured light spill. Headlamps, rear lights, braking, underglow and exhaust effects depend on vehicle equipment and operating state. The simulation feeds chassis motion and material wear back into the game.

### Measured silhouette overlap

The following figures are the intersection divided by the union of the reference mask and a rendering of each model, in percent. Each row measures one fitted film view. Both versions use the same solved camera. The chosen reference was also used to guide the fit. These scores cannot establish unseen shape, surface detail, absolute scale, colour accuracy or physical dimensions to the millimetre.

| Car | Supplied | Previous | Revised |
|---|---:|---:|---:|
| Boost | 86.6 | 86.4 | 88.7 |
| DJ | 82.2 | 90.8 | 96.5 |
| Wingo | 86.6 | 96.2 | 96.5 |
| Snot Rod | 82.3 | 91.1 | 89.2 |
| Lightning McQueen | 94.2 | 94.9 | 95.8 |
| Sally | 93.2 | 94.1 | 96.3 |
| Doc Hudson | 81.6 | 93.3 | 96.4 |
| The King | 90.9 | 93.9 | 95.8 |

All eight improve on their supplied outline. Snot Rod regresses from the intermediate revision in the neutral pose. His film shot shows acceleration and a lifted nose. A separate pose check gives about 92.4%. Boost has the most uncertainty in the supplied view. Review the contour overlays in [show/report](../show/report) alongside the pictures.

### Circuit and physics

- Fitted a closed 4,096-sample path, edge and crown profiles and local banking from the AHN6 point cloud, mapping and overhead photography. The fitted 3D path measures approximately 4,257.5 m against the published lap length of 4,259 m. The difference is about 1.5 m. The racing line and survey centre are different paths.
- Built a terrain mesh that joins the circuit boundary. Added the dune reserve, ponds, real building footprints, North Sea, town and a 6.4 km surrounding field. The wider terrain samples the AHN services every 2 m. The inner road uses the much denser classified points.
- Added period and race-weekend details from photographs and plans. The event is an interpretation with a pit building, control tower, pit consoles, hospitality suites, service vehicles, covered platforms, fencing, protection, stands, crowd, marshal posts, displays, signage, lighting towers and a Ferris wheel. Equipment, stand arrangements and sponsorship change with the event.
- Modelled tarmac, painted lines, warm-coloured kerbs, rubber, grass, gravel and sand. Implemented near-field shadows, distant sun attenuation, environment probes, ambient occlusion and bloom. The paddock layout and temporary vehicle placements need checks at ground level.
- Rust runs at 120 Hz and models combined tyre slip, load and temperature behaviour, wheel motion, suspension, roll, power delivery, braking, drag, downforce and tyre pickup. It also generates geometry for the road and protection. The current setup is an engineering approximation. Film-car masses and engine curves are game parameters.
- Built both a self-contained HTML game and a separate static web distribution. Three.js was upgraded from 0.170.0 to 0.188.0. The browser model switcher has also been exercised on all eight 4K masters. Hardware frame rates, thermal behaviour and touch controls need target-device testing.

### Review outputs

Each car has a front and rear matched-camera comparison. The larger review set targets 48 views per version, including a 15-degree orbit, close-ups around the body, the roof, details, and reference cameras. The three stages are the supplied model, the previous workshop pass and the current master. Dedicated portrait renders and the full native comparison sets are being rendered. Track screenshots are captured from the running engine. Staged images, calibration aids and renders from the game have separate purposes.

### Next work

1. Research dimensions, wheelbase, front and rear track, engine output, torque, kerb mass, gearbox and static axle weights for a Porsche 944 Turbo S, a 930 Turbo S, a DB5, three generations of Vantage and a BMW 730d xDrive M Sport. Record unresolved specification differences.
2. Construct each real car in stages, compare shapes and details, then integrate suspension anchors, powertrain and lighting. Match the chosen red, grey or green finishes under the same lighting.
3. Inspect remaining visual defects around the pit exit, exposed ends of fencing, flat sections of grandstand, crowd colour and abrupt detail transitions. Compare more views with the circuit operator's photos.
4. Extend simulation tests to the expanded grid. Check quick direction changes, braking distances, hot and cold grip, steering saturation, straight-line performance, collisions and sustained laps.
5. Review remaining film-car errors against independently sourced angles. Finish the native-resolution images and repeat the browser and packaging checks.

### Evidence limits

The four supplied YouTube references were inaccessible in the working environment. Their contents have not been reviewed. The project uses the operator and Dutch GP material, other linked public sources, the aerial surveys and the supplied models. Timing of the data captures varies. The circuit is unsuitable for engineering, safety, drainage or racing homologation work. No claim of complete film identity or full photorealism is made.
## Assignment history and hosting

The [active plan](Plan.md) gives the vehicle list, finishes, measurement requirements, review criteria, distribution channels and latest circuit brief. The [dated progress log](Progress.md) records additions and completed checks. The private game address is available from the start document in Drive. The intended last access day is 30 January 2027 in Amsterdam. During an active session the owner can supply instructions in Drive and a clear stop instruction halts development. Work does not continue unattended after a session ends.

[OpenAI's Sites documentation](https://help.openai.com/en/articles/20001339-creating-and-managing-chatgpt-sites) explains plan limits. Eligible paid plans include the Sites feature. Building and editing count towards Codex usage. Hosting traffic and storage are tracked separately. There is no assumption of unlimited free hosting.

## Checkpoint archives

The 04:54 UTC request adds a separate, complete Three.js project ZIP to Drive for each playable checkpoint. Every package includes the game folder, dependencies installed on Linux, source and data assets, the offline build, matching static web files, a version record and per-file SHA-256 hashes. Other platforms can recreate their own dependencies with npm ci. The plan and the progress log track archive verification. Source and metadata updates without a game change stay attached to the same playable checkpoint.
