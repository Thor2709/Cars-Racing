# Cars Racing development plan

## 13 · Photo review and frame budget · 2 January 2027

Checkpoint 13 A follows the 12 A closeout. The owner subsequently requested a GitHub release, an offline edition and an update of the private site. The GitHub download snapshots are verified. The web cutoff is unchanged. A live 13 A deployment still needs a Sites receipt.

Start with the [workshop report](Workshop13.md), [photo method](PhotoMesh.md), [measurements](Review13.json), [renderer results](Render13.json) and [Sites handoff](Publish13.md). Sections below the 13 A plan document earlier checkpoints.

### Owner brief, verbatim

> I've got a fuckton of photos and I'm gonna renew through them. We start with the portion nine four four and I have here a site image. And what I want to see there is like ensure that the form is like a direct copy. Like you see that especially the front is a little bit more formed in the game, which is always on the right. But way in these images. So you see the front is not completely the same. I think the roof is pretty decent. The back needs a little bit of work on the back bumper. I think the glass in the game goes back too little. And the area of the fuel cap is wrong. So yeah, just check that out. Then for the second Porsche image, like I said, the game is always to the right. I want you to check out the side arches of the, I mean I see a lot of mistakes, which is fine, but it's quite a bit to point out. I think I see that on the left of the image you see that they added a spoiler, so do not copy that. Just so you know. First I want to point out is the sides of the window are in the game are bulging in, while as in the real life they're more bulging out. I also see in the game that the glass on top is not symmetrical and it's like more of a bulge instead of more like flat rounded in the real life. The lights on the left look also, I don't know, more reflective, I don't know, more like they're made of glass. And on the right they're just color. The wheel arches on the left are more, you know, like hips, like you know, Porsches are known for that. So I see the wheel arches need a lot of work. I think that's basically it for the back of the 944. Then the top, you see you can copy basically all the windshields and you missed the open roof or whatever you want to call it. You can check the mirrors better. And also you can better now copy the contours of the wheel arches. You can also see now the, this is the top-down view by the way I'm talking about. The spoiler, you can copy the spoiler better. And all the areas of the spoiler and the glass and also the, on the right you see that the glass is round on like the left side. But in fact it's straight. Then the DB5 back view. On our game you see it's quite poor. I don't know where to start almost, but it's basically mainly the middle part, the center part that needs a lot of work. It's more bulged in the real life, but for ours it's like dented in weirdly. And all the alignment is wrong on a lot of parts. So this needs a lot of work. Just inspect. You can basically draw over them until it's right, like align them in a way and keep going until they're basically the same. And here again also the lights need a lot of work. Like the lights are sort of, I don't know, glossy type of thing. And if you can fix it for one car, you know how to apply it on all of the rest of the cars. Then the DB front side is pretty good. Just that the headlights, I don't know how to say. I mean the headlights on ours aren't round or like oval shaped. So they need to be more oval shaped. And the around lining of the metal that is not oval shaped. It needs to be a little bit thicker as well. Then to the side view of the DB5. Yeah, you see that the indent is missing. So it needs to stretch out farther back. Like here as well, just try to iterate until the outline of the cars in the certain features are like identical. Now we go back all the way to an image of the 1977 Vantage where you see on the real image that sort of the nose is slanted. So the top of the nose is farther forward than a little bit down of the nose. I don't know how to explain it. Like the nose is sort of tilted, I don't know. If you want to circle, then the top is zero degrees. And then the nose is basically slanted from, if you think of a side view, a little bit towards the negative side if you count clockwise. I also want you to copy the wheels of that image. Then I also gave you a side view of the 1977 Vantage, which you can just like the others fully replicate the outlines until they match. Then the back of the 2005 Vantage. There you can see sort of the trunk indent in the center. Like that needs polishing. It's much more straight in real life, whereas here it's you rounded off. And also on the, there's like a dent sort of, a fold on the left door you see in the image. On ours, I know it isn't really there. And also in the real life car, like the upper curvature like near the window and that leads all the way to the back is more straight rounded. And for ours there's like a wave in it. And the front of the car, you see that the headlights need quite a bit of work. And also the car feels like it's sort of, looks like it's falling back. And the bonnet needs like a lot of work. And ours it's indented inwards, whereas in real life it's curved outwards slightly. Then ours has a black grille, but we need the grey grille for the 2026 Vantage. You see that the bonnet needs a lot of work and the curves. Ours is again indented a little bit inwards instead of outwards with a slight curve. So match those outlines as well. Then we have another of the 2026 Vantage where you can do the trick with the outlining again, matching the, like iterating until the outlines are the same in small features as well. So do that basically for all cars. The back of the 2026 Vantage, you see on the left door that ours is indented instead of like indented inwards into the car where it should be outwards. And also for the back. You can see some other features that need work close to the exhaust pipes, but also in the bonnet where ours is more rounded and it needs to be more sharp. Then the BMW, the headlights need a lot of work as well as the grille. That's like the main issues of the BMW. So yeah, you need to like try to copy that way better. I think I also have a front view which you can use for outlining as well. And a side view which you can use for the outlining as well. And one thing to note as well is that there's like a hockey stick on the side of the real life BMW. And we don't have it in the game one. Then Volvo, the back needs a lot of work. Use outlining. The side also, so use outlining for that as well. And also for the front. Then basically do the same for the Holden, the front, side and back. It just needs iterating. And that's basically it. Now, do all that exactly as I instructed and also with some more tools and advanced tools and like how you model that. Do research and analysis on how to do that. And then also for the game, we probably use like a game engine. Check online with very extensive research and analysis into popular 3JS game engines and if we can use it. Because right now in order to render on my laptop, which is pretty, has a pretty decent graphics card, the resolution is dropping quite a bit to match 60 FPS. So our game needs to run like a lot faster in the graphics department. I think the tire sounds need a lot of work. And I think the engine sounds are also decent but also needs a lot of work. So basically everything to very extensive, extreme amounts of research and analysis into like popular GitHub projects, for example, that are popular and modern, like last weeks, months. But they also need to be like very popular and also other research papers which you can like find a lot of research papers so that you can do tests as well for them. Model engine base and engine as well. So you model it all so you can use the physics of that better. So you can upgrade the physics engine for the, in general and for the car noises. Yeah. And then if you find like a better also graphics engine for 3JS, use that as well. And ensure to write as much in Rust, for example. So maybe rewrite some Python stuff as well. So everything runs much smoother and faster even on lower end hardware. Write this fully, like log this message exactly in the plan and also write some takeaways and make a full plan on how to do it and start executing it. Use maximum thinking performance

### Takeaways from the 23 comparisons

The left panel is the target. Use a fresh render from the game data for each candidate. Do not fit the right panel as a source. Align wheel centres, ground, belt and glass boundaries before changing sheet metal. Account for reflected views, different focal lengths, variants and camera pitch. Match structural contours first, then separate material response from shape with highlights in several directions. A highlight across the width of the bonnet can reveal a hollow even when the silhouette is right.

| Model | Panels in upload order | Work to check |
|---|---|---|
| 944 Turbo S | 17–20 | Lower nose and bumper returns, arch crests, round filler below the quarter glass, longer symmetrical hatch with straight leading edge, mirrors, removable roof seam, stock rubber lip only, reflective six-cell lamps. |
| DB5 | 21–23, 25 | Fastback bulge that narrows over the level deck, smooth painted centre without the strip, body-coloured lamp pockets, aligned lid, plate, handle, taller radiused window, red above amber above clear, oval lens with thicker bright surround, side relief carried rearward. Reverse the side view for comparison. |
| V8 Vantage 1977 | 1–2 | Leading upper nose, inset lower valance, bonnet and roof profile, lattice alloys from the silver car. Reverse the side view. |
| V8 Vantage 2005 | 3–4 | Smooth, gently crowned bonnet and straight shoulder, crease through door, light aperture and silver grille, level recess across tail, check stance. |
| Vantage 2026 | 5–7 | Hood ridges and crown, grey grille, positive door curvature, side blade, defined rear lip, recessed surrounds and quad outlets. |
| BMW 730d | 8–10 | Match front width ratios, grille frames and spacing, chrome slats, twin projector internals, bent sill trim, roof and glass arc. |
| Volvo V70 R | 11–13 | Vertical light stacks, glass taper and spoiler, plate recess, front inserts, wagon roof and sill. Keep P2 identity where the 2008 side reference conflicts. |
| Holden SS V Redline | 14–16 | Wagon outline, rear pillars, lamps, hatch bar, plate and outlet alignment, side extractor and window surround, grille, fascia and projector outline. |

### Standing review rule for this and future vehicle work

Follow the [first pass and two corrections](VehicleReview.md) and keep a [photo register](ReferencePhotos13.md) with the source titles. The 944 is the accepted control. Verify higher-resolution copies against the actual left panel before substituting them.

Use **all** available views of a car together. Check whether each photo is cropped, rolled, off axis, perspective or a different variant. Estimate each camera from stable landmarks before scoring. Keep those cameras fixed through a comparison. Use one initial outline and two labelled corrections for the 944. Record what each one taught us before starting the next car.

A close outline alone cannot approve a car. Inspect the unmarked mesh in front, rear, overhead, side and oblique views under broad studio reflections, moving stripes and game lighting. Read the surface generators, inspect sections, normals and joins at the offending stations, and check the actual lit and unlit hardware. Look for pinching, local dents, buckled glass, open panel ends, clipping, unsupported fittings and excessive symmetry or asymmetry. Check clearance, working lights and the delivered levels of detail. Save measurements, the unresolved visual differences and the lessons to carry into the next model. The 944 rear quarter above the bumper return, both hatch corners, both wheel openings and the exhaust surround are explicit regression cases.

**Curvature preference for every car.** Default to gently outward, convex sheet metal on the large exterior surfaces, particularly Porsche rear quarters, wheel shoulders, door skins and bonnets. Use an inward section where the references show an intentional recess, vent or crease. Check horizontal and vertical sections, the sweep of reflected light and the transition into adjacent panels. Removing a pinch can leave a flat or hollow-looking panel. Verify the volume as well as the absence of sharp changes in slope.

**Wheel arches.** Judge each arch from its own reference views. Trace the opening against the hub in profile, then check the width and roll of the wing in end and oblique views. There is no fixed rule for the relative bulge at the crown and the lower returns. In the additional rear photo of the 944, follow the outer shoulder to the bumper, compare the clearances either side of the tyres, and distinguish the exhaust rim from the recess. Keep the standard lip even where an example wears an extra wing.

**DB5 follow-up.** The rear centre can match the outlines of the lid, number plate and window while still lacking its raised volume. Trace the junctions between adjacent surfaces and the path of highlights as well. Use an independent oblique view to tell a line painted on the panel from a separate part and from a bend in the surface. Recheck the flaps, neighbouring glass and seams after changing the surrounding metal. Keep one physical car specification across references that show different lamp colours, outlets or accessories. The requested DB5 retains the bulge alone, without the raised strip. The metal around the three individual rear lenses shares the body paint, including inside the recess.

**Current batch review.** Use a first pass and one correction pass on the remaining road cars. Combine the two sets of checks into that correction. Show the whole group from multiple angles for owner review before making further styling changes. Keep the accepted 944 intact.

#### Lessons from the two 944 corrections

1. Register the actual daytime pose first. Close the lamp pods, fit the hubs and paired landmarks with crop, roll and perspective, then freeze that camera for every candidate. Recheck the original with the same fit.
2. Fit one surface across views. Moving the hatch hinge improved its plan outline but initially made the rear view worse. Define the bend in physical millimetres, cut the aperture afterwards and check the slope between the edges.
3. Inspect unmarked three-quarter highlights at each wheel, bumper and trim joint. End the door crease before the tub, keep the shoulder independent of the rising sill, and check the depth of the pipe and silencer separately from the outlet ellipse. Record conflicts between references instead of stretching the car to absorb them.

### Execution and acceptance plan

The following list records the original scope. The grouped correction covered nine road cars including the retained 930. Hardware profiling, alternative renderer tests and broader sound and tyre changes remain open. Check the workshop report for the results actually delivered.

1. Preserve the 12 A baseline and record a reproducible body build, race mesh pipeline, camera protocol, CPU and renderer workload. The control is the same car, pose, view, weather and pixel count. Separate software rasterizer measurements from laptop GPU results.
2. Digitise reference landmarks by hand in panel coordinates. Project the real mesh from the matching side, end, overhead or oblique view. Use symmetric sections where appropriate. Keep wheelbase, hubs, opening clearances and animated parts functional. Iterate on the 944 first and use the same checks for all eight. Inspect overlays, signed errors, specular sweeps and shaded views. Report residuals and view uncertainty. Do not bake the photographs into the game.
3. Rebuild and validate both driving and inspection assets. Check normals, surface gaps, wheel steering, lamp functions, glass and trim in context. Keep historic comparison assets intact.
4. Investigate current Three.js render paths, WebGPU readiness, competing engines, geometry reduction, profiling and asset techniques. Compare project activity and evidence from publications against measured bottlenecks. Change backends only if the gameplay, offline support, visuals and frame cost justify the migration.
5. Measure and reduce sustained rendering work before adjusting adaptive resolution. Target 16.67 ms per frame at 60 Hz. Test frame pacing, scaling recovery, player detail, cars in traffic, shadows, mirrors and wet scenes. Include a repeatable way to measure on hardware outside this cloud machine.
6. Trace engine output, powertrain loads and tyre contact through the Rust simulation to the audio worklet. Research combustion, intake/exhaust, structural vibration, tyre contact and road noise. Implement bounded, testable models and share measured simulation state. Check torque, energy, transients, grip, pitch, spectral content, mute, sample rates, CPU cost and stability. Port hot work where measurements justify Rust. Distinguish offline tools from live code.
7. Run native, Wasm, model, transport, race and browser checks. Rebuild the offline pair and static game. Record before/after evidence, study links, reproducibility instructions and open limitations. Keep 12 A records as historical results.

<!-- close12 -->
## Final verification of 12 A

[Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download the full game](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-12) · [Verification report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Delivery12.md) · [Fleet and brakes](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Illustrated comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-all.pdf)

The release engine reproduced all 544 finish times, every minimum road margin and 12,393 one-second vehicle samples in 68 high-wear races to the recorded precision. The deployed files and offline game are unchanged. The two-file browser check completed a wet race with the network disabled. The managed browser blocked opening a file URL directly, so this check supplied the two files through Playwright. The development cutoff is 1 January 2027 at 14.55.23 UTC. Final transfer and verification follow the cutoff. There is no further development scheduled.
<!-- /close12 -->

<!-- release12 -->
## 12 A · Using the grip that remains

**1 January 2027 · 15.46 CET review · evidence as of 14.40 UTC**  
[Play the private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Physics report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving12.md) · [All 17 cars and the circuit in one PDF](https://drive.google.com/open?id=1eDstQinVo19uJ-QAKQvpB0i00stx9yFX) · [Fleet settings and braking](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Screenshots](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/12) · [Complete releases](https://github.com/Thor2709/Cars-Racing/releases)

**12 A is on Sites version 13.** In Settings → Driving, select Cold and 90% wear, then let Auto take the wheel. Press Y for tyre and brake readings. The starting setup applies to your car. All 17 choices are covered. The previous strategy ran off the track in six of 17 dry trials on these tyres. In the matched rerun there were no departures or recorded contacts. The median paired cost was 8.20 seconds over one lap. The automatic driver plans for lost grip. The eight fictional vehicles have individual mass, power scale and hardware data, but still share a 50/50 static load split and a simplified drive force law. Manual braking and setup results matched in all 748 comparisons.

The 12 A high-wear set covers 68 one-lap races with 544 finishers, 0 races with road departures and 0 contact episodes. In a separate 11 A experiment, 34 three-lap runs recorded heat, pressure, brake fade and roll on fresh cold tyres. Median end-of-third-lap tread reached 66.5 °C on the dry day and 40.5 °C in colder rain. These are simulated values. 75 Rust tests passed. Once the 101 site files had loaded, the browser ran both garage resolutions, all sky settings, sound and an entire eight-car race with no further requests.

### Owner instruction and unresolved work

The owner stopped visual development and redirected work to dynamics, validation and procedural sound. The later owner instruction fixes the end of development at **14.55.23 UTC on 1 January 2027**. The only remaining actions after that time are the final Drive and GitHub transfers and their verification. This supersedes earlier rolling development and half-hour requests. No later work is scheduled.

The following limits are recorded for any future independent assessment. They do not represent scheduled changes.

- Compare with measured combined-slip sweeps, aligning moments, hot pressures and thermal images from the actual tyre sizes. Repeat with other pavement temperatures and a separate tyre. The previous cooler-shoulder error remains.
- A measured wet friction map, texture spectra at tyre scale, puddle depths, force and moment traces on each corner, suspension rig data, wind-tunnel maps and manufacturer control software are unavailable. The present estimates cannot establish factory handling.
- The worst 10 A departure exposed errors in the representation of distant terrain and recovery. Check unconstrained spins well outside the ribbon before using that case quantitatively. One fast automated lap does not establish safety over every race or manoeuvre.
- Audio is generated from a physical model. Real microphone and dyno traces, impulse responses and load sweeps would be needed for a matched engine. The linked demonstration was unavailable. Both nominated repositories were reviewed.
- The visual comparison archive predates this physics-only phase. Exact film geometry and a fully photorealistic circuit remain unfinished. Existing asset licences and character rights still apply. Private site availability and billing depend on the hosting service. The browser checks the requested 30 January end date in Amsterdam time.
<!-- /release12 -->

<!-- release11 -->
## 11 A · Faster tyre calculation and grid instruments

**1 January 2027 · 15.15 CET site update** · [Private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Speed study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving11.md) · [Earlier setup study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md)

The Rust solver used 18.3% less CPU time at the median of 384 matched blocks on this host. The earlier and revised solvers produced identical vehicle state at all 375,960 steps in 17 eight-car races. Four-wheel tyre and road readings now start at the correct temperature before the car moves. All 73 Rust tests passed. The browser race and both detail levels for every car worked offline after loading the 101 hosted files.

**Known issue in this version** — Auto can run wide on very worn tyres. We found 6 affected races in 17 cold starts at 90% wear on a dry surface, including 2 car contacts and 53 barrier contacts. Use fresh tyres with Auto while the planner revision is being verified. The experiment used a separate instrumented copy of the previous build. 11 A retains that driving policy.

### Work still in progress

Validate a speed target based on remaining grip at the most worn tyre. Check the manual driving path, recovery, high wear in the wet and repeatability before advancing the live build. Compare three consecutive laps from a cold start on both surfaces. The owner has stopped visual development. Development ends at **14.55.23 UTC** on 1 January 2027, with final Drive and GitHub delivery and verification only after that point.
<!-- /release11 -->

<!-- release10 -->
## 10 A · Starting tyres and braking · 1 January 2027 · 15.16 CET review

[Play on the private site](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Offline edition](https://drive.google.com/open?id=1z_3FetGgXSbA3ZkPbTVostBptVlZydEY) · [17 car tests and track sheet](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80) · [Driving report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md) · [What changed in Rust](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md)

Sites confirmed version 11 for 10 A at 14.03 UTC. All 17 cars now support a warm, cold or overheated set and starting wear. Set these in **Settings → Driving** before the race. In the race, press **Y** to see tread, rim, gas and road temperatures. The initial download includes the entire grid, both detail levels and sound. The disconnected test finished a full race with zero later requests.

The 306 setup and recovery trials and 119 sudden or split-grip runs complement the original 323-stop comparison. The calibrated physics candidate completed 272 eight-car circuit races. The closest measured pair was 0.055 m apart. Reading the road temperature before the first contact step in 10 A can briefly show zero. An instrument correction and faster wheel calculation are being tested separately. The body and track art remain unchanged.

### Delivery plan and remaining issues

The development cutoff is **14.55.23 UTC on 1 January 2027**. Preserve the game, engineering reports, executable, test sources, comparison images and whole project on Drive and GitHub. After development ends, finish only file delivery and verification. No automatic development or monitoring is scheduled.

- Completed the staged heat study. Scoring the later 94 s of a single measured response gave 6.61 °C error after revision. The early response, compound differences and cooler shoulder still need independent data.
- Completed the grid, braking and disconnected tests. The time trial and full-lap state checks are separate from the hosted build. Retain the existing physics unless parity is demonstrated. Record any wheel-to-wheel incidents from extreme setups.
- On hold by direction of the owner are bodywork, engine-bay art, track scenery, lighting and route photography. Other gaps are production-specific tyre data, spring and damper measurements, vehicle sound measurements, frequency-dependent exhaust losses and mobile device tests. Open-source licensing of code does not transfer third-party asset rights.
<!-- /release10 -->

<!-- tyres1446 -->
## Physics review · 1 January 2027 · 14.46 CET · 10 A laboratory version

**09 A is live on private Sites version 10.** [Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Complete 09 A ZIP](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-09) · [Measured tyre comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) · [New code and traces](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/heat10) · [All 18 comparison sheets](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

The 10 A experiment tracks three tread zones, carcass, gas, rim, disc and pads at each wheel. On the later 94 seconds of a published cornering test, three-zone temperature error fell from 37.8 °C in the previous model to 6.6 °C. The first version of the new model was worse at 41.3 °C. The data covers one tyre. Estimated lateral force still has significant cold error. We ran 323 braking trials per version across 17 cars and 70 Rust checks on the revised candidate. Earlier car and circuit artwork remains unchanged.

### Time remaining and freeze

The owner set the development stop for **14.55.23 UTC on 1 January 2027**. The final action is to upload and verify the frozen project in Drive and GitHub, then stop. The site retains its separate access setting.

- Completed the 09 A upload and verified every file in the GitHub download against the assembled Drive set. The full 09 A steering study completed with 4,352 finishers in 544 races and no sampled road-edge crossings.
- Completed the measured heat study and 969 paired-condition brake runs across three solver revisions. The 10 A experiment is available under lab/heat10. The full game in this interval snapshot is the deployed 09 A release.
- Continue with circuit tests of the revised solver, braking feedback, performance checks and startup validation. Promote a candidate only after review. Open gaps include cold grip, tyre-specific data, road friction measurements and sound calibration. Record unresolved work at the freeze.
<!-- /tyres1446 -->

<!-- release09 -->
**1 January 2027 · 14.16 CET · 09 A**  

- The release includes engine gas exchange, separate intake and exhaust wave paths, four tyre contact sources and a lower cost distant engine bank. Reproduced the web build, tested the complete download gate, disconnected for racing and checked the resulting wheel and sound signals. [Evidence](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md)
- Owner direction received at 12.55.23 UTC. Freeze all development at **14.55.23 UTC on 1 January 2027**. Finish the final Drive and GitHub delivery and verification, then end activity. This replaces the open-ended development schedule further down. Keep car and circuit artwork frozen. Do not initiate any recurring task. The existing site availability setting is separate.
- Until the freeze, prioritize matched tyre, brake and pavement tests at the same speed, controlled thermal histories, and the remaining race matrix. Record the surface in every comparison. Leave unresolved real-world calibration gaps explicit.
- Preserve a full project snapshot, sources, compiled assets, known issues, plan, report, diagrams and listening tests with each handoff.
<!-- /release09 -->

<!-- lab1346 -->
## 09 A sound and steering trials · 1 January 2027 · 12:41 UTC

[Study](Acoustics09.md) · [Source register](AcousticsSources09.json) · [Steering results](Candidate09.json) · [Audio samples](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Illustrations](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)
 
- [x] Keep live driving code separate from the experimental sound and steering modules. Record the 08 A release, samples and engine comparison tables.
- [x] Add single-zone cylinders, valve flow, two-way pressure waves, heat and charge balances, intake and exhaust paths, tread modes and the idle feedback fix.
- [x] Reproduce five boundary problems. Retest with an earlier steering response and log the full car footprint.
- [ ] Separate boost control from mechanical losses. Check the automatic Volvo torque limit, vintage engine filling, the two 4.3-litre compression claims and sensitivity to losses. Check more than the fitting points.
- [ ] Send four actual tyre work and slip signals plus ignition cut, crank speed and boost into a browser worklet. Verify automatic muting, operation after one initial transfer, missed deadlines and lower-spec devices.
- [ ] Complete the 08 A race campaign and compare the steering revision on matched runs. Continue the independent tyre, tarmac, brake, aero, chassis and suspension validation in Dynamics08.
- [ ] At the next playable checkpoint, verify startup, private website, offline pair, release and SHA-256 checksums. Continue half-hour reports, full source, images, samples and Drive ZIP sets.
- [ ] Keep earlier art assignments paused. Review owner instructions and stop requests in Drive before further releases.
<!-- /lab1346 -->

Updated 1 January 2027 at 12:41 UTC. **08 A is live on the private site**, Sites version 9. The numbered releases are preserved on [GitHub](https://github.com/Thor2709/Cars-Racing/releases). [Play the private version](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download 08 A](https://drive.google.com/open?id=1mnODGyoe7tOF_bBh0FkuBO1dTCF4rdVh) · [Latest measured results](Dynamics08.md)

## Physics and sound take priority

The owner’s latest instruction pauses improvements to car and circuit visuals, including body, environment and engine-bay art. Earlier art tasks below are retained for context and are on hold. The next priority is to test and improve the mechanical and acoustic model across all 17 cars. The stop-file convention and the January 30 site limit remain active.

- [x] Fit an additional tyre construction response, check 30,240 family samples and assess the limit imposed by the combined force envelope.
- [x] Advance the coupled suspension at 600 Hz. Test dissipation, pressure and flow, body motion, pitch and roll, and add three V70 R damper modes.
- [x] Couple wheel and pavement histories, drainage, gusts, hydraulic braking and recovery control. Repair reverse and sideways motion. Rebuild and verify the upfront package.
- [ ] Complete the 1,632-race matrix including the earlier dry Rookie incident. The one-lap campaign has completed **748 of 1,632 races**. So far there are 5,984 finishes and 14,710 passes, 0 car contacts, 0 barrier contacts, 542 vehicle samples across the nominal edge and 0 overlaps. Counts include completed groups of 34 only. A single edge excursion can span multiple samples.
- [ ] Compare professional simulator inputs to each car and record provenance per parameter. Separate stock, modified and fictional configurations. Identify tyre fitments, carcass data, front/rear loads, motion ratios, spring and damper rates, torsional stiffness, inertias and power curves.
- [ ] Extend combined slip, road contact, wrap over short bumps, thermal, pressure and structural compliance. Preserve energy, frame, symmetry and numerical convergence checks. Compare controller-on and controller-off slides with measured independent data.
- [ ] Model intake, charge, valve timing, burning, work and exhaust waves. Map bank order, gas speed and reflections to audio. Couple tyre noise to dissipated sliding work and road texture. Avoid extra network fetches. Profile CPU time, silence, clipping, pitch, phase and response to RPM and load.
- [ ] Run user-facing offline and site checks on each release. Keep the full Three.js project, playable offline ZIP, tests, reference lists, reports, comparisons and revision links current on Drive and GitHub. Deliver the rolling update every 30 minutes and preserve complete numbered checkpoints.

## Released in 06 G and continuing work

- [x] [Scheivlak and Masters](Scheivlak06.md) · Five ground profiles and the view out to sea, evaluated with 20 pairs of game captures.

- [x] [One download phase](Startup06.md) · Request all race and 4K models, track, imagery, sound assets and lighting at startup. Repeat the disconnected browser test on each release.

- [x] [Turn 9 shoulders](TurnNine06.md) · Rebuild the apex and two adjoining edges from 8,111 lidar returns, compare 17 pairs and update the clubhouse, dune and daylight.

- [x] [Slotemaker and the crest](Crest06.md) · Fit the roof and road separately and together, update the club, marshal stations and branch, and record 19 matched camera pairs. Extend grass over the remaining face of the bank.

- [x] [Banking and verge hardware](Bowl06.md) · Refine crossfall and the substrate beneath the kerbs. Check the road joins, move the television lift and compare 21 paired views, including the sign hardware and the painted apron.

- [x] [Gerlach and Hugenholtz](Bank06.md) · Rebuild the first infield verges and paint with AHN6 and PDOK measurements. Record the 18 before-and-after game views, seven windows of crossfall and unresolved slope and fence differences.

- [x] [Lighting around the lap](Skylight06.md) · Check the Rust lighting table and compare 14 turns plus nine detail cameras. Review the two horizon seams and the wheel contrast.

- [x] [Starting straight and Tarzanbocht](Straight06.md) · Register the 06 wheel in two photos, remap the underside of the stand and test the new 640 m of tyre tracks. Continue the remaining corners next.

- [x] Inspect and revise each of the eight film cars using the fixed photographic library. Retain the shape and lighting residuals with the before-and-after pairs.
- [x] Reproduce the repeated AI contact issue, retest the new traffic rules and record the results under [Passing and braking](Traffic.md).
- [ ] Integrate the revised meshes in both the race and inspection editions. Preserve the separate 05 and 06 comparisons. Repeat road, wheel, control, camera, visual, performance, compression and offline checks before updating the private site.
- [x] Build and validate the first [dark blue Volvo V70 R P2](P2Body.md) workshop models. Preserve the exposed rear corner in the first comparison.
- [x] Construct and inspect the first [Holden SS V Redline Sportwagon models](VFBody.md) in Red Hot.
- [x] Rework the 930 nose, wheels and side trim. Check both exports against earlier and additional photo angles. [Measurements and limitations](Type930Front.md)
- [x] [Rebuild the 944 pop-up headlights](Type951.md) and inspect both exported meshes through the lift.
- [x] Complete the latest set of bodywork studies on all nine production cars. Check both exports against the vetted photographs and retain open findings in each study.
- [x] Integrate the two wagons with the selector, garage, 4K catalogue, telemetry and mixed races.
- [ ] Refine Volvo and Holden systems, engine and sound work. Continue the photographic review of the circuit inside and outside the fences. Revisit unresolved vehicle details in the individual study reports.
- [ ] Deliver one compact comparison per subject every half hour during active work. Recheck Drive for instructions, update GitHub and put the full verified Three.js ZIP set in Drive at each numbered checkpoint.

The dated entries below preserve the requests as they arrived. Later results supersede earlier targets.

## Original scope

- [x] Collect usable original models and genuine film and publicity references for Boost, DJ, Wingo, Snot Rod, Lightning McQueen, Sally, Doc Hudson and The King. Keep toy references out of the comparison set.
- [x] Preserve originals. Recover the supplied DJ asset as far as possible, keeping a note about the damaged image. Trace reference outlines, calibrate cameras, rework geometry, add details and prepare higher-resolution materials.
- [x] Integrate all eight as playable cars with separate wheel and body motion, suitable lighting, material response, exhausts, braking, suspension motion and an inspection mode.
- [x] Build aligned front and rear before-and-after review sheets for each vehicle. Keep the same camera and lighting in each pair.
- [x] Render all eight cars at 48 matching angles per stage, including a 24-stop orbit and close-up views. Verify the 1,152 4K studio images and deliver them on the main branch.
- [x] Finish the sixteen posed portraits. See the [eight-car viewer](../show/Compare.html).
- [ ] Review the three-stage, per-car comparison sets in the repository against separately labelled reference material. Iterate where a reference clearly disproves the shape.
- [ ] Check the remaining movie discrepancies by feature. Priorities include Boost's low body and wing, DJ's audio hardware and lighting, Wingo's wing sections, Snot Rod's pitch, McQueen's printed details and expression, Sally's trim, Doc's alternate equipment and The King's decals. Verify light response and the individual outlet positions.
- [x] Process Zandvoort lidar, terrain, RGB imagery and building geometry. Reconstruct the circuit and the race-weekend surroundings in Three.js. Integrate a 120 Hz Rust simulation with tyre, surface, suspension, aerodynamic, driver and powertrain calculations.
- [ ] Maintain measurable checks on driving behaviour, lighting and geometric fit. Keep the distinction between survey resolution and actual reconstruction accuracy.

## Added scope recorded at 04:36 UTC

- [x] Report current progress, outstanding work and ChatGPT Sites plan limits. Explain which items are verified and which are estimates.
- [x] Install the latest verified Three.js version, 0.188.0, and publish a private development build. Keep the agreed URL for subsequent checkpoints.
- [x] Store the latest eight model comparison sheets, track pictures and initial reports in Drive. Update the collection after significant changes.
- [x] Publish the runtime, core assets, current images, credits, reports and authoring scripts to the requested Cars-Racing repository.
- [x] Add full-resolution source assets, supporting measurements and the latest comparison sets to the repository or its release assets. Keep sensitive data, credentials and local caches outside the public tree. For raw surveys above repository limits, provide retrievable source manifests and processed data.
- [x] Build each of the seven real cars below. Use traceable reference photographs, wheel centres and dimensions. Capture a before-and-after pair for each. The starting point for an original model is its first geometry pass. Do not imply a downloaded original where none was used.
- [x] Record horsepower units, torque and rpm, mass definition, drivetrain, wheelbase, tyre sizes, front/rear distribution and sources or uncertainties. Test the actual simulated outputs.

| Vehicle | Requested finish | Scope of the reference |
|---|---|---|
| Porsche 944 Turbo S | Classic red | 1988 model |
| Porsche 911 Turbo S, type 930 | Classic red | Late European high-output version, identify exact body and option codes |
| Aston Martin DB5 | Classic grey | Standard production coupe |
| Aston Martin V8 Vantage | Classic grey | 1977 production specification |
| Aston Martin V8 Vantage | Classic grey | 2005 4.3-litre production specification |
| Aston Martin Vantage | Standard green | Current standard coupe |
| BMW 730d xDrive M Sport | Grey | 2016 G11, short-wheelbase sedan |

## Direction recorded at 04:50 UTC

- [ ] Apply the same camera matching and reference-driven process to the whole circuit and its surroundings. Prioritise concrete landmarks, material variation, real lighting and local wear to address the smooth toy-like appearance. Review all 14 corners, both ends of the straight, the pit lane, paddock, banking, grandstands, skyline, roads, vegetation and distant coast. Directly compare viewpoints and document residuals and missing evidence.
- [x] Place a clickable private Site link in Drive. Leave workspace URLs and account-specific identifiers out of the public repository.
- [ ] Keep the hosted game accessible through 30 January 2027, local circuit time. Enforce an access cutoff for the web edition at the start of 31 January in Amsterdam. The offline archive is separate. Record any limits on the ability to unpublish the hosting provider's page.
- [ ] During active development read project instructions deposited by the owner in Drive. Stop work on an unambiguous stop instruction. Keep private instructions out of public files unless they are project requirements intended for documentation.
- [ ] Keep the plan, dated log and report synchronized with each significant checkpoint. Repeat the Drive, GitHub and Site checks after publishing. No autonomous monitoring continues when the active session ends.

## Acceptance checks

An image set must open, have the claimed dimensions and show the claimed model. Each comparison needs identical camera settings within a pair. The game must load its complete asset manifest, render from the actual geometry, allow model changes, start a race and finish a lap. Check all roster entries for finite simulation values and stable wheel loads. Inspect the primary public sources for each real vehicle. Track images should expose the same physical landmarks as their references. Record view, crop and lighting differences. Unverified details stay on the open list.

## Archive requirement added at 04:54 UTC

- [x] Verified checkpoints 01–04. Keep archiving every playable checkpoint as a complete, versioned Three.js project ZIP in Drive, beginning with the first hosted revision. Capture the entire build folder, including dependencies, the Rust and JavaScript sources, model and texture data, offline HTML and the matching static site output.
- [ ] Verify each file's digest against the original, test ZIP integrity and confirm the remote file name and size. Retain earlier ZIPs and append the results to the log. A documentation-only commit does not supersede a playable build.

## Sky and time of day requested at 05:04 UTC

- [x] Check existing controls. The first release offers Day, Sunset and Night via the displayed time or T.
- [x] Add a separate Dawn setting. Keep the low sun and shadow direction distinct from Sunset. Verify headlights, bodywork, illuminated signs, circuit structures, reflections and applied lighting at all four times.
- [x] Register the celestial sphere to the circuit. Use NASA and ESA imagery and catalogues for the Milky Way, individual stars, the lunar surface and identifiable galaxies and nebulae. Record the observer location, viewing time, texture resolution, source credits and any artistic exposure changes. Check all skies in real in-game captures.
- [x] Give the player a way to look up and inspect the actual detail from the circuit without disrupting a race.

Checkpoint 01 was archived and independently verified. The Drive connector accepts files up to 100 MiB. Where needed, A, B and C are normal ZIPs with disjoint contents and shared directory paths. Extract them into one directory. Retain a single-download archive of the same tree on GitHub.

Checkpoint 02 added the night sky. The Drive set and the single [GitHub ZIP](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-02) were both verified. Repeat that check for every checkpoint. 

## Reference checks for the circuit

- [x] Calibrate the first two views at Tarzan and Gerlach. Check the sight line, timing bridge, lane wall, gallery, garage roof, rear office and service vehicles.
- [x] Measure the large-scale colour variation of the asphalt around a whole lap. Test the revised materials under the different lighting presets.
- [ ] Extend the comparisons to the banking, dune section, arena and sea-facing skyline. Revisit the circuit edges, roof geometry, glazing, spectator spacing, ground cover and temporary fencing. Check both driver and spectator views.
- [x] Repeat the image, archive and deployment checks for checkpoint 03. Compare all extracted files against the same playable revision.


## Studio and road-car work after checkpoint 03

- [x] Supply all 384 Current 4K renders separately in Drive. Keep the three model generations aligned, with a downloadable comparison viewer for all eight characters.
- [x] Finish the higher-sample portraits in the repository. The 07:44 delivery change supersedes the earlier per-car upload plan.
- [x] Trace the seven side elevations, preserve the first geometry, construct the detailed bodies and compare their silhouettes against a second photographed angle. Record axle, rim, tyre and body-envelope checks from exported files.
- [ ] Correct the additional details that these views reveal. Review the results against other views, including the back, then put 360° and close-up sets in the repository and issue the playable build. The normal checkpoint ZIP, image, report, repository and site procedures still apply.

## Driving priority and delivery change at 07:44 UTC

- [x] Rework driving first. Auto off must leave steering entirely to the player. Test full throttle with zero steering, partial turns and return to centre, keyboard, analog and touch control. Address speed response, slow steering, tyre force limits, braking, load transfer, shifting, uneven surfaces and side contact. Tune by repeatable driving tests.
- [x] Rework camera tracking and transitions. Smooth body response, adapt field of view to speed, maintain a stable horizon and keep the vehicle, the road ahead and nearby barriers in view.
- [x] Keep the current player-versus-AI race as the only game type. Retain spectating. Add selectable distance, correct timing for each lap, traffic across the line, restart and standings. Offer useful driving, camera, graphics and sound settings.
- [x] Improve the menu and make the new controls easy to find on both wide and narrow displays. Check all 15 selection states and 4K asset loading in the actual browser game.
- [ ] Continue the seven road-car comparisons with multiple high-resolution sources per car. Seek front, rear, lateral, high-angle and detail views from press galleries, reviews and photo shoots. Prefer originals above 1080p. Identify related variants and material discrepancies. Continue the circuit photo checks and improve detail and realism.
- [x] Narrow Google Drive deliveries immediately. Keep the launch document, the necessary reports, the complete Three.js ZIP for every playable checkpoint and a concise before/after comparison for each changed car or circuit view. Send no further per-angle or per-car studio archives to Drive. Preserve existing files. Keep the larger source, test and gallery collections in the repository.

### Follow-up after the 04 driving tests

- [x] Confirm that driving with zero steering on a flat curve does not follow the median, including the transition from Auto. Check the keyboard, drag control, buttons and emulated standard controller. Exercise reverse, recovery, handbrake, steering return, brake modulation, unassisted lockup and traction control.
- [x] Test a full 72-lap event as well as shorter class and mixed fields. Test six views, direct body heading and a full camera circuit. Exercise the same build with an optional 4K texture on every car.
- [ ] Validate behaviour on physical controllers and phones, then compare tyre transients, yaw, steering response, lateral grip and brakes with independent data. Continue to reduce render work and loading stalls. Replace remaining simplified parameters and measure the effect on lap results.
- [ ] Check the remaining production-car photos and close-ups. Correct panel curvature, roof and pillar shapes, wheel detail and bumper surfaces. Recheck each physical envelope after geometry changes. Keep the picture and feature discrepancies visible in the report.
- [ ] Extend the track study beyond the first corner and pit complex. Match elevation, position, barriers, curbs, ground cover, horizon and event-day details to actual sources. The current build still has conspicuous repeated crowd patterns and simplified materials.
- [ ] Continue checking for active instructions and a stop signal while working. Apply the delivery and full-archive rules above for every subsequent playable version.

## 08:47 UTC · Second driving review, written at 19:44 in the owner's time zone

Checkpoint 04 was already live at the existing address when the new instruction was read. Finish the 04 archive verification and continue the existing checklist. Before the next site release complete the following work.

- [x] For each Porsche, Aston Martin and the BMW complete five substantial correction passes matched to independent photographs. Keep each stage testable. Cover profile and footprint, compound body and glass surfaces, front and rear fascia details, wheel and trim detail, material and lighting response. Revisit the order or emphasis to suit each model. Include the residual differences from real photographs.
- [x] Make three measured reductions to build size and download requirements. Track the initial menu, first race, additional lighting, optional high-resolution data and complete offline project separately. Aim for 10–20× smaller downloads where possible. Keep the same visual content. Verify output against originals. Do not claim that deferring a download has reduced the complete data set.
- [x] After those checks publish the latest smaller build at the existing private site, repeat its link in the Drive report and in chat, archive the entire Three.js project and matching runtime on Drive, and update GitHub. Retain the limited Drive delivery rules from 07:44 UTC.

## 09:00 UTC · Size priority clarified

The 19:59 owner note asks for smaller actual files. Do not postpone loading, lower texture resolution, omit the stars or change what the player receives to meet a size target. The earlier pilots for loading skies or the scene later are withdrawn. Use the 04 network profile at the same settings as the baseline. Keep the original on-demand 4K option. Complete at least three actual file-compression passes before publishing checkpoint 05, while retaining the five corrections per real car. Compare unchanged asset streams by byte count and decode hashes, and list any model revisions separately. Repeat the game link in the private Drive report and in chat after the verified deployment.

## 09:31 UTC · Before the next publication

- [x] Rebuild the same game with three rounds of measured, lossless compression. Reconstruct the complete source files and compare them. Confirm that the grid and the race still request the same sets of car and environment assets. The requested factor of ten to twenty remains out of reach in the tests. Report actual savings on each build.
- [ ] Run the new seven-car body review with frozen reference cameras. Check a second angle and side drawings, correct contours, join the glazing and bodywork, rebuild front and rear details, refine the wheels and trim, then adjust the coatings under varied lighting. Report each phase and outstanding visual differences.
- [ ] Recheck the final production web directory, archive, offline pair and compressed source tree after the car and circuit changes. Confirm the latest site revision and put the link at the top of the private Drive report and in chat. Preserve every numbered project ZIP and keep the detailed image libraries on GitHub.

#### 09:54 UTC · Bodywork and wheel housings

- [x] Measure original profiles from two angles per car. Rebuild lower shells, wheel arches and wheel housings. Check dimensions and upholstery at 34 angles per car.
- [x] Rebuild each roof, screen aperture, side window and seal. Check the openings against the photographs.
- [ ] Complete the front and rear assemblies, running gear and trim, then finish the paint, glass and lighting on all seven models.

#### 10:09 UTC · Cabin outlines and joined roofs

- [x] Complete the glazing and roof stage on seven vehicles and check the exported joins. Fourteen of the 35 vehicle stages are complete.
- [ ] Compare the actual emitting centres to 31 photographed locations. Rebuild the housings, rear surrounds, bumpers and running lights, then inspect with lights on and off. Revisit the 2005 Vantage rear profile.
- [ ] Recheck all fourteen joins on the 4K masters and on the race build after all changes.

#### 11:03 UTC · Front and rear details

- [x] Third correction to every road car. Rebuild bumpers, grilles, lamps, recesses, tail sections and exhaust exits. Verify actual mesh positions and emitter wiring.
- [ ] Finish fourth and fifth corrections, recheck the 2005 Vantage tail, inspect the remaining profile discrepancies and run daylight and night tests with the smaller build before publishing.

#### 11:33 UTC · Movie comparisons

- [x] Finish and validate the offline [combined film viewer](../show/Compare.html) and the eight native galleries on GitHub.
- [ ] Revisit Snot Rod's blower, grille, wheels, mouth and ground splash. Preserve neutral stance and separate tests for the acceleration pose.

#### 11:48 UTC · Half-hour visual updates

- [x] Make the first short picture report with before-and-after images. The owner requested this in the 22:44 project note.
- [ ] Continue with one concise sheet for each 30 minutes of active work. Use actual current renders and label test fixtures. Keep full galleries in the repository. Continue the separate complete ZIP, report and link at each release.

#### 12:11 UTC · Suspension and the view from the driver’s seat

- [x] Keep each half-hour update to one sheet, covering each change with images or measurements. This incorporates the 22:53 follow-up.
- [x] Resolve wheel interference, test full 120 Hz laps in both mesh resolutions, check the default driver position and repeat manual steering and multi-lap tests.
- [ ] Confirm the HD driver sight lines, repeat after packaging and explicitly inspect the 930 turbo lettering in the next pass. Include every resolved issue in the next checkpoint, with one combined project archive on GitHub and the full project ZIP set in Drive.

#### 12:13 UTC · Fourth correction on all seven road cars

- [x] Complete the fourth correction, 28 of 35 planned road-car revisions. Verify disc, tyre, caliper, wheel well, steering, instrument and pillar geometry in the exported files.
- [ ] Address the 69 interior pixels, the tail script, fitting outliers and the finish and light response in pass five. Repeat the actual compressed runtime tests and the complete packaging process.

#### 12:43 UTC · Body seams and metal badges

The fifth correction remains open. Review the wider camera results, the new car materials and the day and night appearance before releasing. Keep all cumulative comparison media in GitHub and the compact interval sheet in Drive.

#### 12:44 UTC · Full-car views in interval comparisons

For each interval use one comparison image where practical. For every car touched, show the complete vehicle from a few matched angles before and after, plus detail views. Include the affected parts of the circuit when changed. Continue to cover all other work in short test notes. Archive the complete ThreeJS project ZIP at each checkpoint separately.

#### 13:10 UTC · Lamps, paint and saved lighting

- [x] Separate running, brake, reverse and main-beam functions on the seven road cars. Add independent automatic lights for AI and remember the selected time on reload.
- [x] Compare the lamp pieces under fixed studio exposure, exercise the settings and check the original window repairs at 3,840 pixels across.
- [ ] Check the 1977 inner spotlights, current Vantage projectors and BMW dipped beam. Compare the road cars at all four times and confirm that reduced meshes retain every switched surface and correct gear response.
- [ ] Complete the fifth correction and rerun compression against that revision before publishing 05.

#### 13:43 UTC · Lamp fit, body outlines and distance checks

- [x] Open the 1977 spotlight inserts, expose the 2005 Vantage projectors, split the green Vantage lamp elements and clear the BMW optics.
- [x] Review the distance meshes, switches, time controls and telescope return. Compare 126 frames across four skies and make focused night checks.
- [ ] Check brake spill on the grey Vantage, compare the far lamp and wing with independent views, and follow up on the remaining side-view discrepancy.
- [ ] Retest the full seven-car set in both mesh resolutions. Repeat transport and offline checks on those files, then publish, link and verify the complete 05 checkpoint and its project ZIP.

#### 14:12 UTC · One car per comparison and a new reference collection

- [x] Adopt the 00:43 and 01:00 instructions. Prepare one comparison file for each changed car, with several full views, magnified details and a short report. Use a separate file for work on the circuit. Continue half-hour reviews during active work and retain complete checkpoint ZIPs.
- [x] Refit the seven road cars’ reflected lighting to the physical lens panels and check the emitter transforms, vehicle switches and 944 pod interlock. Record where a full independent photographic check remains necessary.
- [x] Assemble a new high-quality reference library. Check source, variant, camera, resolution and which surfaces are visible. Keep the originals separate from game distribution. Exclude toys, early concept designs and unrelated trim. Use only approved members of the new collection for future visual fit decisions.
- [ ] Collect both profiles, front, rear, four corners, roof, underbody, cabin and opening panels for each vehicle. Record each lamp, seal, badge, graphic, vent, wheel, tyre, speaker, pipe, reflector, fastener and engine detail where visible. Fit cameras and measure landmarks, outline errors and visible parts. Audit every model before another body revision. Repeat with held-out views. A missing view is an open question.
- [x] Add Volvo V70 R P2 in very dark blue. Verify year, market, factory colour, AWD system, gearbox, suspension and running mass. Resolve early versus facelift differences.
- [x] Add Holden Commodore VF SS V Redline Sportwagon in Red Hot. Confirm series, motor, rear equipment and brakes using an actual Redline wagon. Distinguish the 6.0-litre VF and 6.2-litre VF II before fixing the specification.
- [ ] Research engine layouts and reference audio for all seventeen vehicles. Tie ignition events to crank angle, firing order, throttle and engine load. Resolve induction, catalysts, manifolds, exhaust and pipe delay where supported. Verify RPM, spectral character, engine braking, gear shifts, tyre speed, scrub, slip, surface and load against usable samples. Restrict redistribution to recordings with appropriate rights. Document inferred parts and sound where no real engine exists.
- [ ] Model engine bays with openable front or rear covers, pivots, latches, internals visible from outside, moving auxiliaries and inspection cameras. Check collisions and synchronize motion with the simulation. Do not claim exact audio or geometry without a comparison.
- [ ] Retain the existing driving, track, storage, site expiry, stop-file, checkpoint, archive and compression requirements. Continue the full-resolution check and final 05 release tests.

#### 14:42 UTC · New photo comparisons and the packaged 05 build

Verify camera assumptions with stationary views, especially for the 944, 930 and both recent Vantages. Retain unfavourable results. Review the first film galleries for the tuner sequence. Confirm the Volvo year, Red Hot VF II specification and axle loads. Separate every photo of auction paperwork and identification plates from candidates. Bundled size and race download must remain separate measurements. Publish 05 with complete ZIP coverage, per-car and track comparisons where changed, latest code, report and renewed site link after verification.

#### 15:06 UTC · Private checkpoint 05 and individual film checks

- [x] Finish five road-car passes, test both detail levels and publish 05 privately. Keep the 10–20× size target open. Record actual savings separately.
- [x] Refit eight camera views for the owner and measure the supplied and current meshes with identical camera settings. Treat repeated imagery as a control.
- [ ] Complete the fresh angle collection before further body work. Confirm natural body pitch, steering, aero hardware, left and right glass apertures and lamp housings using multiple independent sources.
- [ ] Verify each recovery path, retain all earlier releases and keep the owner's private site link with the project. Each subsequent checkpoint still requires the full Three.js ZIP set and 30-minute visual reports during work.

#### 15:18 UTC · Complete release verified

- [x] Publish and verify the private site, all 2,234 GitHub release files and five Drive ZIPs for 05. Keep all prior downloads intact.
- [ ] Continue the 06 photographic survey, recording the exact angle, vehicle, visible region, equipment differences, source resolution and confidence. Reject toy pictures and avoid counting alternate crops of the same shot as new evidence.
- [ ] Compare the resulting views under matched projection. Separate pose and lighting from persistent mesh errors and measure improvements on more than one independent angle.

#### 15:40 UTC · New reference measurements for 06

- [x] Separate 1,189 candidate files by source and status. Retain unsuitable cases and record omissions. Catalogue 119 film observations. Close-up tests cover all eight cars. The reference collection remains open.
- [x] Test the early Vantage glass regression under four additional cameras. Measure a glass-only alternative on held-back photos.
- [x] Trace front, rear, left and right P2 views and locate inlet, bonnet and light details. Confirm automatic versus manual specifications before setting the powertrain.
- [ ] Continue finding independent source angles and close-ups. Rebuild affected parts in the order supported by the evidence. Repeat daylight, lamp and night tests as the geometry changes. Keep 05 playable until the next full release is validated.

#### 16:12 UTC · Two estates, 3D reference points and engine timing

- [x] Check the early automatic Volvo torque and firing order, LS3 dimensions and firing order. Keep total toe separate from per-wheel settings and tare separate from kerb weight.
- [x] Add a 3D fit with reserved views, a camera isolation test, common-equipment diagrams, a photographic repeat survey for both estates and a Rust engine timing experiment.
- [ ] Find independent, left-side and top-down Sportwagon coverage. Validate the P2 glass corner, hinge movement, ride height, fuel, trim and suspension against additional sources. Keep gathering the strongest film and physical-car material before model changes.
- [ ] Test phase and sound on real load sweeps before connecting either car to a race. Continue the half-hour owner review at each interval. At every release upload and verify the entire Three.js ZIP set, update the source, reports and latest authorized site. Check Drive for stop or further owner instructions.

#### 16:41 UTC · Porsche optics, trim and engine timing

- [x] Compare the two Porsche shells on both sides and from both ends. Photograph the model from matched cameras, include the raised and closed 944 lamps, record engine timing and separate trim variants.
- [ ] Follow the [Porsche audit](PorscheStudy.md) when remeshing. Refit seals, pillars and cutlines, taper the 944 lamp panel and bucket, thin the 930 duct vanes and check the upright lamp ridge. Find a four-speed uprated 930 control car and confirm its option list.
- [ ] Continue reference acquisition for the whole roster before changing bodies. Carry the same stored lens, alternate camera and unseen detail tests into the next work. Retain the new photos for private review and continue the full ZIP on Drive at every playable checkpoint.

#### 17:13 UTC · DB5 and 1977 Vantage · Independent cameras and lamp tests

- [x] Match twenty classic Aston cameras. Verify eye heights and compare both panes, lights, grille, bumper and intake.
- [ ] Compare the DB5 04 quarter curve with the shorter proposal. Check lamp spacing against boot and bumper geometry.
- [ ] Rebuild the 1977 vent divider, rear screen, front openings and four lamp positions. Preserve appropriate plate, scoop and lip. Recheck other V540 examples.
- [ ] Review the 4.3 and current Vantage, then the G11. Continue to separate year, powertrain, glass, lamps, underbody and trim. Maintain owner updates, live version and complete verified archive at each release.

#### 17:42 UTC · Vantage glazing, lights and camera checks

Finish the G11 source audit. Then test the older side opening on the 4.3 with the newer shell and lower tail lamps, checking two rear views. Test the modern rear window and reflector positions before moving the outlets. Retain both 04 and 05 for every new comparison. Keep a complete ZIP for each playable release.

#### 18:10 UTC · G11 glass and the 17-car reference audit

- [x] Register the G11 evidence, inspect 21 poses, repeat at alternate lens settings and build two test bodies. Save the second [GLB](../road/revision06/14.glb) alongside 05.
- [ ] Refine the two weaker quarters, mirror mount, door cuts, lower lamp strips and tail clusters. Test at near and far race distances.
- [ ] Apply the measured film details to the supplied masters, beginning with the rear audio array and lighting. Compare the shapes and materials against the locked views. Continue on the other road cars, both estates, engine and sound work, and the circuit.
- [ ] Keep half-hour owner sheets and dated reports current. Each playable release still needs the complete verified Three.js ZIP set, GitHub update and owner-only Site check.

#### 18:41 UTC · DJ · speaker rebuild and controlled night inspection

- [x] Fit three side frames and two rears from the fixed library. Rebuild both speaker banks, seal the corners, retain bass motion, recut the hatch and fit rear light guides. Compare 05 and the new test version under the same studio and Three.js lights.
- [ ] Reduce white clipping, restore the deep violet ring hue and test both circuits from the side and rear. Inspect the wing edge, expression, front lip, wheel stance, mirrors and exhaust colours. Repeat on the race model before promotion.
- [ ] Keep the 30-minute owner sheets separate from playable checkpoints. On promotion, repeat game and delivery checks, update Sites and place the complete Three.js project ZIP and verification record in Drive.

#### 19:12 UTC · Boost and DJ · light and mesh comparisons

- [x] Reduce DJ’s side cabinet clipping, compare 18 combinations and check three shots at three mask sizes.
- [x] Rebuild Boost’s wing profiles, stencils, rear lamp banks, registration and outlet trim. Verify the master and race models, position tests and plate switch.
- [ ] Inspect the other six supplied models, both new estates and remaining road-car details. Continue circuit, handling, engine, bonnet and sound work. Test the candidates on track, including transfer size and race frame times.
- [ ] Maintain one owner sheet for each changed car per half hour. On a playable checkpoint, update the full Three.js ZIP set on Drive, site link, reports and GitHub release.

#### 19:43 UTC · Wingo · lighting, expression and wing geometry

- [x] Check Wingo’s optics, wing joints, blink surface and two lens settings. Both master and race exports passed the geometry and screen checks.
- [ ] Inspect Snot Rod’s blower, exposed drive, hot outlets and rear tyres against the locked library. Continue with Lightning McQueen, Sally, Doc and The King. Check Wingo’s window reflections, film glare, flame shape and blades again in the moving race scene.
- [ ] Keep one Drive sheet per changed car every half hour. Put the full Three.js ZIP on Drive for each actual checkpoint, with its site link, and retain all earlier assignments.

#### 20:09 UTC · Snot Rod · blower and eight separate exhaust pulses

All four tuner candidates have paired reports and testable meshes. Continue the other four supplied cars with Lightning McQueen, Sally, Doc Hudson and The King. Revisit the 2327 side view using the suspension pose before moving the pipes. Keep the estates, road cars, mechanical audio and engine bay work, realistic handling and reference-based circuit work open. Continue Drive checks and half-hour reports. Upload the complete Three.js project as a ZIP at every numbered checkpoint and verify every part before marking it delivered.

#### 20:13 UTC · Combined tuner race test

Repeat the isolated packing and grid checks after the next four models. Keep checkpoint 05 online until the combined release passes site, offline and ZIP checks.

#### 20:40 UTC · Lightning McQueen · five rear views closer, one farther away

Recheck McQueen’s rear glass and wing together against promo 071. Compare the three-quarter camera and the roof-relative height before altering the body again. Continue Sally, Doc Hudson and The King using the frozen library. Then repack all eight for mixed and class testing. Keep the road cars, two estates, engine and sound studies, track, controls and open reliability work active. Check Drive and deliver one before-and-after image per changed subject every half-hour. Upload the complete Three.js ZIP and the link with every numbered checkpoint.

#### 21:10 UTC · Sally · matching the stance and testing both front wheel wells

Continue with Doc Hudson and The King. Keep the steering and compression checks for future releases. Recheck Sally’s bumper overlap, projected rim height, glass brightness and expression in motion. Repack the full roster, then complete the game, performance, mixed-race, offline and delivery checks before promoting 06. Maintain the half-hour owner sheets, Drive stop and instruction checks, the site record and the full Three.js ZIP at every playable checkpoint. Keep the open circuit, road-car, estate, control, engine and acoustic work on the plan.

#### 21:43 UTC · Doc Hudson · measured grille, wheels and on-track clearance

Complete The King’s registered views, side graphics, front numbers, wheels and wing. Then validate all eight together with the other cars. Retain the static and moving checks for both sets of Doc’s wheels. Keep his side crease, roof, hub depth, reflections and steering fit on the refinement list. Keep the road cars, estates, engine bays, sound, race controls, photoreal track and performance passes active. Check Drive for a stop or new instructions. Keep monitored development sheets to one per changed subject each half-hour. Deliver a complete Three.js ZIP, play link, sources and reports on each numbered release.

#### 22:11 UTC · The King and the first combined 06 film grid

- [x] Inspect The King with the 19 selected sources. Verify the new detailed and race meshes, steering, expressions and 64,026 moving front wheel cases. Review all eight candidates on the same grids and record the separate car-contact test.
- [ ] Improve AI braking, following and overtaking. Repeat the 16 races and check long races, track bounds, manual steering and contact physics. Keep the original contact results for comparison. Continue road-car corrections, Volvo and Holden, engine bays, audio, Zandvoort and file-size work. Revisit the unresolved film, paint and camera differences. Keep checking Drive for stop or steering notes and send one compact progress sheet per changed subject each half-hour. Deliver the entire verified Three.js ZIP set on Drive with the play link, GitHub source and reports at every playable checkpoint.

#### 22:38 UTC · Passing, braking and stopped-car tests

- [x] Compare the original and revised 16 races, four laps at all four difficulty levels, sideways and stopped obstacles, manual steering and the camera. Preserve measurements and matched images.
- [ ] A 72-lap Expert mixed race passed on the simulation bench. Check manual-to-AUTO transitions and prolonged browser sessions. Validate the integrated 06 cars, all four light settings, road geometry, lighting cost and input latency. Repeat three lossless size checks on the new content, prepare the site, verify the full Three.js ZIP, place its parts and site link in Drive and update GitHub. Continue the production models, estate vehicles, cabin, engine, audio and circuit work. Keep reading Drive during development, respect a stop instruction and deliver the compact half-hour comparisons.

#### 23:12 UTC · BMW glass and lights, first compression results and additional wagon photographs

- [x] Compare race and detailed BMW against the same photos, inspect beams and powered rear lamps, test distances, and evaluate three lossless geometry approaches.
- [ ] Follow the 23:03 UTC note. Extend the existing approved library first for the Volvo and Holden, then BMW, both Porsches and four Aston Martins. Check each front, lights, internal optics and the rear red Porsche lettering. Make independent camera and parts checks. Draw, build and drive both estates. Repeat for the track and its surroundings with full-lap coverage. Keep five road-car passes, handling, sound, engine compartments and performance active.
- [ ] Validate the new storage modes in the actual browser and measure complete files. Keep checking Drive and produce compact half-hour comparisons for the cars and track when edited. Publish every playable checkpoint to the existing site with a complete, verified Three.js project ZIP, Drive link, reports and GitHub updates.

#### 23:41 UTC · Volvo V70 R · first model and four revisions

- [x] Inspect 26 more Edinburgh photographs, reserve 126 points after aiming ten cameras, build the first V70 R body, repair the mirror and rear return, fit the clear lamps and cargo glass and compare 31 outlines.
- [ ] Check frame 059 and both rear lamp stacks, complete the cabin, bonnet and underfloor, add a tested automatic, verify steering, lights and running clearance, then compare the car in a full race.
- [ ] Give the Holden wagon an independent body and optical study. Continue the other fronts, Porsche lettering, circuit references, driving, audio and checkpoint size work. Retain the complete ThreeJS ZIP at every release.

#### 1 January 2027 · 00:12 UTC · Holden SS V Redline Sportwagon

- [x] Add five limited-use Holden wagon views after excluding three repeats and one small image. Finish and verify the two [workshop exports](VFBody.md) and 28 before-and-after comparisons. Preserve the full-body regressions.
- [ ] Improve Holden end geometry, seals, steering travel and engine compartment. Validate the two estate powertrains. Keep the other seven road cars in the reference queue with priority for the Porsche red strip and lettering, lamp shape and detailed front hardware.
- [ ] Continue circuit, driving, sound and deployment tasks. Maintain one review image for each road car or track changed in a review interval and one complete versioned ThreeJS archive per released checkpoint.

#### 1 January 2027 · 00:39 UTC · Type 930 reflector, rear glass and lid

- [x] Rebuild and inspect the 930 reflector and lamp bar, shortened tips, rear lid, spoiler, wiper and rear glass. Keep the [residuals](Type930.md).
- [ ] Check the 930 upright headlights, fender crowns, front valance, glass, side inlets, mirrors and wheel faces. Retain passive rear fog elements until an independent switch is implemented. Continue with the 944 and Aston lamps and the track study.

#### 1 January 2027 · 01:08 UTC · 930 bonnet, lamps, wheels and sides

The current [930 front and side changes](Type930Front.md) have 62 front and 34 rear checks per export. Continue with the 944 Turbo S using the raised and closed headlight views, related cars and current source markings. Retain the UK Limited Edition trim distinction and verify the broader angled light fit. Complete the three generations of Vantage and DB5, continue the other vehicles, engine and camera work, then the track and its surroundings. Keep the private comparison, repository and source record current. The full checkpoint ZIP accompanies each released checkpoint.

#### 1 January 2027 · 01:37 UTC · 944 Turbo S pop-up lights and front panels

- [x] Replace the disappearing 944 lamp covers with a rigid hinge and an opening on either wing. Record [the 38-view study](Type951.md), including the early trim interference and both final sweeps.
- [ ] Revisit the 944 hatch, lettering, spoiler, lamps, bumper, exhaust, side shut lines and the far headlamp in a low-angle view. Keep the old 05 controls for the rear study.
- [ ] Use the same approved-photo method for the four Aston Martins and circuit surroundings. Retain race integration, controls and camera testing, engine bays, sound, compression and deployment checks in the queue. The 30-minute Drive image is a progress review. Include the complete Three.js ZIP, backup and site link with the next full checkpoint.

#### 1 January 2027 · 02:05 UTC · 944 liftback, European lighting and apron

- [x] Rebuild and audit the 944 liftback, rear optics, European lettering, bumper and exhaust. Keep the 930 reflector and 944 foil stripe distinct. Retain the 44 comparison pairs and both glass measurements.
- [ ] Check the new 944 rear under actual low sun and night lighting. Revisit outboard returns, lens clarity, exhaust and rear glass. Continue with all four Aston Martins using the approved references and comparable audits. Keep traffic and handling tests, track work and the complete ZIP at each release in the plan.

#### 1 January 2027 · 02:30 UTC · DB5 front, sealed beams and trim

- [x] Rebuild both DB5 front exports from the approved photos. Match the grille and fairing hardware, check 66 outline comparisons and keep each of the 48 pairs with its camera. Retain the weaker results for review.
- [ ] Confirm the DB5 covers in side light, windscreen corners, trim, mirrors, cabin, rear and opening bonnet. Use the production manual car to settle trim on the 1977 Vantage and then revisit both newer Vantages. Continue the drivetrain, sound, control, full circuit and release tests. Keep a complete Three.js ZIP in Drive with every checkpoint.

#### 1 January 2027 · 02:58 UTC · 1977 V8 Vantage body, lighting and wheels

- [x] Compare and revise both exports of the early 1977 Vantage using the registered manual and prototype photographs. Correct grille, lower intakes, lamps, hub and wheel surfaces, spoiler, trim, taillights and exhausts. Keep case-specific lighting checks and trace results.
- [ ] Continue with the 4.3 manual and latest Vantage. Check the early car's rear corners and windscreen. Confirm all nine road cars in the staged race. Keep the reference-driven track and environment pass, controls, engine and sound work, size tests, full checkpoint ZIP and publication checks active.

#### 1 January 2027 · 03:27 UTC · V8 Vantage 4.3 manual, 2005

- [x] Compare and revise both exports of the 4.3 V8 Vantage using the UK and Australian pictures. Recheck lamps, front, rear, wheels, opening edges, mounts, controls and all 72 visual pairs.
- [ ] Continue the current green Vantage. Revisit oblique lamp views, wheel arches and cabin in-game. Complete the track reference study inside and outside the circuit. Continue sound, engines, physics, controls, transfer tests, full ZIP, live site and publication checks.

#### 1 January 2027 · 03:52 UTC · Current Vantage, 4.0 twin-turbo coupe

- [x] Current green Vantage. Two exports, 80 pairs, 134 contours and 196 lighting combinations per variant. Preserve the oblique rear badge regression.
- [ ] Continue full circuit and surroundings study with the combined reference set. Recheck aero, grip, controls, steering transitions, suspension, camera, sound, engines, storage, vehicle integration and real play. Maintain compact half-hour reviews by changed subject, GitHub updates and the full verified Three.js ZIP at every numbered checkpoint.

#### 1 January 2027 · 04:20 UTC · Grid, main grandstand and Tarzanbocht

- [x] Rebuild the straight and Tarzan scene in the 06 workshop and register the wheel against two photographs. Check all 7,000 cabin orientations, the five roof interfaces, the grid and sector timing. Keep 123 selected photographs indexed with dimensions, URLs and hashes.
- [ ] Carry the photographic study to every corner and the off-track surroundings. Revise local materials, shading, banks, rails, vegetation and lighting. Keep the 17-car integration, camera, driving, audio, engine, performance and storage checks in progress. Include a complete Three.js ZIP and fresh comparisons at each numbered release.

#### 1 January 2027 · 04:48 UTC · Lighting and all fourteen turns

- [x] Rebuild event shadowing, capture every corner at driver height and test the two cases where the sky panorama wrapped. Compare the wheel against e003. Check 6,912 individual rays and one roof example.
- [ ] Check Gerlach, Hugenholtz and the first rise against the selected views and survey. Keep banked road checks, night, vehicle work and compression on the list. Retain a complete Three.js ZIP in Drive with every numbered checkpoint.

#### 1 January 2027 · 05:16 UTC · Gerlach, banking and grip surface

- [x] Use the ground survey and locked photos on the first infield corners. Record the paint spacing, crossfall, sign position, restored ground distances and remaining differences. Test runoff and mixed-grid racing.
- [ ] Recheck the banking, kerb flanks, service areas and later turns. Continue the night pass, model integration, driving, engine, sound and lossless distribution work. Every playable checkpoint needs a verified complete Three.js ZIP in Drive, site link and source update.

#### 1 January 2027 · 05:43 UTC · Hugenholtz crossfall and Gerlach trackside equipment

- [x] Update the bank, tyre and kerb heights. Check the rail, lift and Gerlach hardware against the photo set and the measured course. Document remaining differences and compare all 21 pairs.
- [ ] Study the climb, shelter and sightlines outside Slotemakerbocht, Scheivlak, the outer dunes and the rest of the lap. Continue vehicle integration, sound, lighting and delivery tests. Include the complete Three.js ZIP in Drive for every checkpoint.

#### 1 January 2027 · 06:10 UTC · Slotemaker clubhouse and the uphill junction

- [x] Trace the roof and crest, rebuild the clubhouse and marshal area, update the branch and check 19 paired angles.
- [ ] Cover the far part of the bank, check the Turn 9 kerb against the aerial map and continue along Scheivlak, Masters and the remaining corners. Carry forward the cars, sound, testing, delivery and full Three.js ZIP requirements.

#### 1 January 2027 · 06:44 UTC · All downloads before the garage and a new Turn 9 profile

- [x] Use the complete site asset list before gameplay. Load race and 4K cars, skies, scene and any audio data up front. Include the full download count and verify it. This replaces all earlier proposals for staggered downloads.
- [x] Register Turn 9 from above and beside the fence. Fit the shoulders, check the actual game heights and extend vegetation below the clubhouse.
- [x] Pass the disconnected checks with 15 cars, both detail settings, all four skies, the sky viewer and a full eight-car lap.
- [ ] Repeat on the 17-car release. Check the coastline, Scheivlak and Masters, then the linked turns and banked finale. Preserve the complete ZIP, GitHub, site and Drive duties.

#### 1 January 2027 · 07:00 UTC · Five shoulder profiles, the coast and the site update request

- [x] Register the full circuit against n276. Check Scheivlak, Masters and the surroundings at 20 angles with five road-height fits, a paint check and another lighting test.
- [x] Check the live version on request. Prepare all 17 cars outside the active build and run the new powertrain and grid tests.
- [ ] Bring the live private site to the latest tested build now. Preserve every upfront download, check three lossless passes, the Volvo and Holden, browser controls and all four skies. Put the link and entire verified Three.js ZIP in Drive and update GitHub.
- [ ] Continue the photographic circuit work at Turns 10–14, including the shoreline and marsh. Resume the outstanding vehicle, engine, driving, camera and sound work.

#### 1 January 2027 · 07:24 UTC · Interim 06 G is live

- [x] Release the current build before waiting for more art. Keep the same private address, confirm visibility and record the build label.
- [x] Publish and verify the 06 G website and the complete project in Drive and GitHub.
- [ ] Match the automatic Volvo launch to the period data, test the new cabins, finish the remaining track comparisons and continue sound research.

#### 1 January 2027 · 07:29 UTC · Owner requests a full vehicle-dynamics review

- [ ] Collect research and make the tyre and tarmac, suspension, braking and aero comparisons reproducible. Release validated improvements with specific before-and-after measurements.

#### 1 January 2027 · 07:40 UTC · Downloads verified and collision test repeated

- [x] Verify the extracted files individually, recheck contact and edge measurements with separate counters and upload the site address and full restoration links.

#### 1 January 2027 · 09:37 UTC · Complete 07 A delivery and traffic rerun

Retain 07 A and its failed merge as the fixed baseline. Test the closing-speed change with new tyre constructions, longer races and interruptions. The complete 07 A set is available on Drive and GitHub.
