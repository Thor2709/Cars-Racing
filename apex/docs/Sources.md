# Source register and reuse

<!-- close12 -->
## Final verification of 12 A

[Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download the full game](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-12) · [Verification report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Delivery12.md) · [Fleet and brakes](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Illustrated comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-all.pdf)

The release engine reproduced all 544 finish times, every minimum road margin and 12,393 one-second vehicle samples in 68 high-wear races to the recorded precision. The deployed files and offline game are unchanged. The two-file browser check completed a wet race with the network disabled. The managed browser blocked opening a file URL directly, so this check supplied the two files through Playwright. The development cutoff is 1 January 2027 at 14.55.23 UTC. Final transfer and verification follow the cutoff. There is no further development scheduled.
<!-- /close12 -->

<!-- release12 -->
## Verification sources for 12 A

[Raw trials](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/grids12) · [Summaries](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Evidence12.json) · [Three dry laps](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintDry11.json) · [Three wet laps](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintWet11.json) · [Manual controls](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Parity12.json)

12 A reuses the measured inputs and tyre equations recorded in [the tyre review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md), [the brake protocol](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md), [the original road and tyre comparisons](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics07.md) and [the broader physics review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics08.md). The new measurements are from the game. Wear allowance and turn-in reserve are control parameters tested in simulation. None of these test results is a measured limit for a real vehicle or the real circuit.

The audio model and its references are in [Acoustics09](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Acoustics09.md) and [Driving09](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md). The experiment records distinguish published curves, approximations and borrowed measurements. The road condition data does not supply measured wet surface friction at Zandvoort. The earlier and revised body views are labelled as archival. This update used the supplied models without further changes.
<!-- /release12 -->

<!-- release11 -->
### Wheel computation · 11 A

[Matched time measurements](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Paired11.json) · [Full replays](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Replay11.json) · [Failure examples](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Worn11.json) · [A/B programs](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/solver11)

The profiling data comes from this host. The road and tyre parameters, validation evidence and source attributions from [10 A](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) apply. The comparison uses identical inputs at the current simulation rate. It adds no external measurements.
<!-- /release11 -->

<!-- release10 -->
### Tyre setup and ABS · 10 A

- [UN Regulation 13-H, Annex 6](https://eur-lex.europa.eu/eli/reg/2015/2364/oj/eng), sections 5.3.1–5.3.6. We selected the sudden grip loss, sudden recovery and split surface exercises. The connected driveline, virtual surface properties, load cases and controller in the game differ from those prescribed. The 50 km/h recovery test is closest to section 5.3.3. The 40 and 100 km/h variants are sensitivity checks.
- [Bosch on anti-lock braking](https://www.bosch-mobility.com/en/solutions/braking-systems/antilock-braking-system/) describes wheel-speed signals and reducing and restoring brake pressure. [MathWorks ABS example](https://www.mathworks.com/help/simulink/slref/modeling-an-anti-lock-braking-system.html) shows wheel slip, tyre force and hydraulic modulation for a single wheel. We record slip at each of four contacts, pressure in MPa, motion of the whole car and a sustained deceleration threshold. We have no manufacturer controller maps.
- [Numerical tests and limitations](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md) · [Source data for tread behaviour](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/ThermalSources10.json) · [Tyre and brake model](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) · [Reproducibility files](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/solver11)
<!-- /release10 -->

<!-- tyres1446 -->
**14.46 CET · Tyre heat**  

[Source register](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/ThermalSources10.json) · [Reference data and modifications](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/heat10) · [Method and error measurements](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md)

Alcázar Vargas et al., [Modeling of the Influence of Operational Parameters on Tire Lateral Dynamics](https://doi.org/10.3390/s22176380), Sensors, 2022, figures 14 and 15. Lines digitized at one-second intervals and pooled into three transverse positions. Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The 185 data samples are approximate, derived from figures. Other technical references guided the structure and checks. No measured tyre data was available for each of the 17 cars.
<!-- /tyres1446 -->

<!-- release09 -->
**14.16 CET · 09 A**  

[Engine, exhaust, tyre and sound references](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/AcousticsSources09.json) contains 56 retrieved entries. [Application and remaining measurement gaps](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md) and [earlier code review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Acoustics09.md) separate live code from experiments. The cited Engine Simulator repositories were read for comparison. The linked YouTube clip could not be played in this workspace. The sounds here were synthesized from the local Rust model. Independent direct recordings would be needed to compare timbre.
<!-- /release09 -->

<!-- lab1346 -->
## 09 A sound and steering trials · 1 January 2027 · 12:41 UTC

[Study](Acoustics09.md) · [Source register](AcousticsSources09.json) · [Steering results](Candidate09.json) · [Audio samples](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Illustrations](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

46 retrieved entries support this review, covering cylinder physics, pressure waves, tyre squeal, browser audio and specifications. Some overlap with the earlier register. Model constants are labelled estimates in the study. The linked engine demonstration could not be viewed. There are no imported commercial sound samples.
<!-- /lab1346 -->

## Physics, professional simulation and engine sound · 08 A

[References and purposes](DynamicsSources08.json) · [Engineering analysis](Dynamics08.md) · [Input details](Fleet08.json). This index records 182 checked public responses, their SHA-256 digests and the scope of use. It includes earlier driving references. A software product page documents capabilities, not independent validation. Parameter examples can test an equation without identifying a specific vehicle. Papers and proprietary libraries are not bundled.

The [Engine Simulator source](https://github.com/ange-yaghi/engine-sim) and [Community Edition](https://github.com/Engine-Simulator/engine-sim-community-edition) have different scopes. The former was read to understand acoustic simulation. No binary, sample set or third-party engine code has been copied into the build.

## Vehicle dynamics and road surfaces · 07 A

[Scope and tests](Dynamics07.md) · [97 references and response digests](DynamicsSources07.json) · [Reproduction URL list](../refs/vehicle07.psv)

Source equations and example tyre coefficients are scoped to their test conditions. The Chrono attribution and redistribution notice is preserved in the project. The research cache containing articles, manuals and photographs stays outside the game and repository. A source URL documents its use and does not grant permission to redistribute third-party media or brands.

## Porsche 944 pop-up lights

The [951 front report](Type951.md) maps twenty distinct frames from the approved photo registers to [the studio cameras](Type951Cameras.json). The six UK angles show a 1989 Turbo with M030. Those pictures determine shared European sheet metal and the combination lights. The 1988 US Turbo S supplies raised and closed checks without transferring its plate, US impact pads, side markers or ride height. Three Richmonds cars provide secondary checks of the common lights. See [individual URLs and checksums](ReferenceLibrary.json) and [the additional records](RoadReference06.json). The images in the public comparison and motion study are original renders of the game geometry. No donor image forms part of the car.

## Late 930 and related Porsche galleries

[Study and limitations](Type930.md) · [Exact measurements](Type930Study.json) · [Supplement](RoadReference06.json) · [Original catalogue](ReferenceLibrary.json)

The main views are from the existing Collecting Cars series le89 and pr89r. The later independent checks include the [1987 blue 930](https://richmonds.com.au/portfolio/1987-porsche-930-turbo/), a [white 1985 example](https://richmonds.com.au/portfolio/1985-porsche-930-turbo/) and [a converted car](https://richmonds.com.au/portfolio/1987-porsche-930-turbo-coupe-manual/) for selected interior and fan details. Exclude the changed lights and bumpers. The additional 944 leads include a [1988 MY89](https://richmonds.com.au/portfolio/1988-porsche-944-turbo-2/) and [two](https://richmonds.com.au/portfolio/1989-porsche-944-turbo-2/) [1989 cars](https://richmonds.com.au/portfolio/1989-porsche-944-turbo/). Forty-seven 930 and 68 related 944 views passed feature review. The supplement records the limits for each image. See manifests 111, 112 and 113.

The public package includes the hand measurements, geometry, new artwork, references and comparisons of the 3D models. Private comparison sheets include third-party reference photography. The project makes no grant of rights over those photographs.

## Models

The game uses eight source files supplied for this project. Each source model carries an attribution in [credits.json](../build/models/credits.json) with its exact name, creator profile, original URL and stated CC BY 4.0 licence. Most are by DinseyPixarCarsModels. The King is credited to zairiq-123. The licence covers the contributions its author can grant. The fictional characters, liveries, likenesses, brands and film images remain subject to their respective rights. This report does not grant permission to reuse third-party characters or trademarks. The project is unofficial.

Changes include transform normalization, revised shape and proportions, materials, textures, new panels and hardware, animated components, wheel pivots and compression. The comparison pages distinguish the supplied, intermediate and current geometry. Some reference masks are hand-fitted to specific photographs. A single silhouette does not determine the complete 3D surface. Reference imagery is for calibration and comparison. Never substitute a gallery rendering for film evidence.

## Geographic evidence

| Source | Use |
|---|---|
| [AHN6](https://www.ahn.nl/actueel/eerste-deel-ahn6-beschikbaar), Het Waterschapshuis, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Point selection, elevations and colour, section fits and terrain. Six tile URLs and byte sizes are provided with the data. |
| [3DBAG](https://docs.3dbag.nl/en/copyright/), TU Delft 3D geoinformation group and 3DGI, CC BY 4.0 | Geometry around the venue. Transformed and simplified for rendering. |
| [PDOK](https://www.pdok.nl/) and Kadaster | Aerial RGB and near infrared, BGT vegetation, buildings, water and roadway footprints. Processed into material and context layers. |
| [AHN WCS](https://service.pdok.nl/rws/ahn/wcs/v1_0?service=WCS&request=GetCapabilities) | 2 m resampling of wider DTM and DSM coverage around the 1,600 m working area. |
| [Circuit Zandvoort](https://www.circuitzandvoort.nl/en/) and [corner guide](https://www.circuitzandvoort.nl/en/corners/) | Published dimensions, corner naming and visual observations. |
| [Dromo](https://www.studiodromo.it/) | Reconstruction imagery and track engineering context. |
| [Dutch GP map](https://dutchgp.com/app/uploads/2026/07/2026_F1_Netherlands_WayfindingMap_Negative_VISUAL.pdf) and [official event imagery](https://dutchgp.com/en/news/) | Stand zones, general admission, temporary roofs, hospitality and rear service-yard interpretation. |
| [FIA circuit map](https://www.fia.com/system/files/decision-document/2025_dutch_grand_prix_-_event_notes_-_circuit_map_pit_lane_map_emergency_exit_map_quarantine_zone_and_red_zones_.pdf), [pit drawing](https://www.fia.com/system/files/decision-document/2025_dutch_grand_prix_-_event_notes_-_pit_lane_drawing_v2.pdf) and [race director notes](https://www.fia.com/system/files/decision-document/2025_dutch_grand_prix_-_race_directors_event_notes_.pdf) | Event layout, access, lane and equipment placement. |

The raw archive tiles listed in the data manifests are external dependencies for re-authoring. The runtime consumes the processed meshes, maps, camera and lane data. It does not need a live survey service. The files use local east, height, south coordinates. Add 97,000 to east and subtract south from 490,200 for RD New. Verticals use NAP. The raw PLY uses a different axis order, documented in the [survey notes](../build/survey.txt).

### Unreviewed video leads

[Reference 1](https://youtu.be/2M0inetghnk), [reference 2](https://youtu.be/heWPTnan1vw), [reference 3](https://youtu.be/e5hJzTXEECY) and [reference 4](https://youtu.be/lNVnOBM8Pnk) could not be viewed during this pass. No measurements have been attributed to them.

## Runtime and authoring

Three.js 0.188.0 and meshoptimizer are used under their supplied licences. Barlow and Barlow Condensed by Jeremy Tribby are used under the SIL Open Font License. Copies accompany the game. [Poly Haven](https://polyhaven.com/license) supplies CC0 environments and surface inputs. The authoring code uses the asphalt_track, asphalt_pit_lane, grass_ground, coast_sand_01, gravel_floor_04, kloofendal_48d_partly_cloudy_puresky and kloppenheim_06_puresky assets. Colour, normal and mask channels are processed in the terrain scripts.

The playable build is self-contained under `apex/build` once dependencies are installed. Recreating raw-to-asset transformations is a separate offline process. The source manifests record candidate URLs as well as usable data. A URL in a download manifest is not by itself a claim that it was available or used. The project excludes credentials, temporary environments and raw web page caches.

## Celestial sphere and first light

[Deep Star Maps 2020](https://svs.gsfc.nasa.gov/4851/) by Ernie Wright at NASA's Scientific Visualization Studio supplies the 8,192 × 4,096 equatorial star map. This is a rendering from astrometric observations, including ESA's Gaia DR2 and Hipparcos catalogues. A [Gaia sky map](https://www.esa.int/ESA_Multimedia/Images/2018/04/Gaia_s_sky_in_colour) was used for visual comparison. The night scene uses [XHIP via D3 Celestial](https://github.com/ofrohn/d3-celestial) for individual stars. [Astronomy Engine](https://github.com/cosinekitty/astronomy) by Don Cross supplies the ephemeris and coordinate transformations offline. There is no location request.

The Moon uses the [Lunar Reconnaissance Orbiter camera and laser altimeter maps](https://svs.gsfc.nasa.gov/4720/) with illumination computed in the shader. The telescopic views place [M31 in ultraviolet](https://science.nasa.gov/photojournal/andromeda-galaxy/), [M1](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-1/), [M33](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-33/) and [M42](https://science.nasa.gov/mission/hubble/science/explore-the-night-sky/hubble-messier-catalog/messier-42/) at catalogue directions. Hubble observations come from NASA and ESA. The shapes and colours of the visible fields follow processed scientific imagery. The fields of view, orientation and brightness are approximations. The [image credits and catalogue licence](../build/Sky-LICENSE) accompany the downloadable and hosted builds.

The dawn panorama uses [Citrus Orchard Road](https://polyhaven.com/a/citrus_orchard_road_puresky) by Dimitrios Savva and Jarod Guest under CC0. Its low sun is oriented east-northeast at the circuit. The atmosphere is an artistic interpretation of an early morning at Zandvoort.

## Camera and surface evidence for checkpoint 03

These links identify the photographs used for comparison. They retain their creators’ rights.

| Source | Evidence interpreted in the scene |
|---|---|
| [Circuit Zandvoort, Tarzanbocht by Chris Schotanus](https://circuit-zandvoort.b-cdn.net/production/Bochten-CMcom-Circuit-Zandvoort-Chris-Schotanus-1_0001_tarzan-bocht-1.jpg?v=1664454850&width=1200&height=795&quality=75&crop=1280%2C848%2C0%2C2) | The turn, the cantilever, the pit entry to the straight and the temporary club end |
| [Dutch GP aerial](https://dutchgp.com/app/uploads/2026/03/DJI_0124.jpg) | Rooftop silhouette, stairs, tent positions, dimensions of the media office, working area beside Gerlach |
| [Trackside gallery](https://dutchgp.com/app/uploads/2023/06/MGC1230-1920x1281.jpg) and [overhang](https://dutchgp.com/app/uploads/2023/06/JPG-RGB-72-DPI-MR_2023_GP-DUTCH_-PCLUB-035.jpg) | Upper terrace recesses, open decks, umbrella sizes, apron outline and barriers |
| [Pit lane during practice](https://dutchgp.com/app/uploads/2023/06/JPG-RGB-72-DPI-MR_2023_GP-DUTCH_-PCLUB-028.jpg) | Service arms, timing hardware, trolley shapes, division of the pit apron |
| [Hospitality by Wouter Kingma](https://dutchgp.com/app/uploads/2023/07/Dutch-GrandPrix-4sept-foto-Wouter-Kingma-214-1920x1280.jpg) and [start](https://dutchgp.com/app/uploads/2024/12/46A1251-1-1439x847.jpg) | Cladding, banner width, fencing and temporary flags |

The 2025 aerial mosaic is sampled in RD New coordinates for road colour. The shader uses those intensity changes alongside the scanned textures. Paint, hero signage, low-frequency shading and the procedural tyre streaks are separate elements. The virtual cameras and measured image-space residuals are reproducible from `track/camera_match.py` and the images at the linked sizes.

## Road-car modelling and camera records

The manifests in `apex/refs/motor1` onward pair local names with source URLs. `road/dimensions.json` and `road/traces.py` give the side-elevation control points and wheel measurements. `road/observations.json` identifies the perspective photographs, hub locations and traced perimeters at 800 pixels wide. `road/match.py` writes camera parameters and residuals. The stills and car marks belong to their respective owners.

- Porsche Classic’s 944 Turbo and 911 Turbo 3.3 photographs are body-family comparisons. They do not document every Turbo S option.
- Auto-Data supplied the DB5 view. The V540 and 4.3 Vantage views are from AstonMartins.com. Tim Cottingham is credited on the 4.3 photograph. The current Vantage rear view is from Aston Martin Media.
- The front and rear [G11 reference photographs](https://commons.wikimedia.org/wiki/File:2017_BMW_740d_XDRIVE_M_Sport_Automatic_3.0_Front.jpg) are by Vauxford, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cropped or framed versions in comparison sheets retain that licence. [Rear view](https://commons.wikimedia.org/wiki/File:2017_BMW_740d_XDRIVE_M_Sport_Automatic_3.0_Rear.jpg).
- In the April 2016 BMW 730dX parts catalogue, a [17-inch 618 wheel](https://www.realoem.com/bmw/enUS/showparts?id=7C41-EUR-04-2016-G11-BMW-730dX&diagId=36_2213) has ET27 and the staggered [19-inch 647M pair](https://www.realoem.com/bmw/enUS/showparts?id=7C41-EUR-04-2016-G11-BMW-730dX&diagId=36_2258) has ET25 / ET39. Applying twice the offset change to the nominal 1,617 / 1,646 mm tracks gives an estimated 1,621 / 1,622 mm with those wheels, assuming identical hub faces.
## Road-car performance sources for 04

The simulation takes full-load peaks, masses and gear ratios from [production.json](../build/production.json). The field labelled “front” is the front axle’s fraction of static mass as a percentage. It is independent of the split in driving torque. PS is metric horsepower, bhp and hp here use the mechanical horsepower. The simulation works in SI units. A kerb, DIN and EU mass may differ by a driver, fuel and equipment.

- **1988 Porsche 944 Turbo S**. The [specification table](https://www.ultimatespecs.com/car-specs/Porsche/3603/Porsche-944-Coupe-Turbo-S.html) anchors performance. [Clark’s Garage](https://www.clarks-garage.com/shop-manual/trans-04.htm) identifies the AOR transaxle. The front share is a provisional series figure. Some [period configurations](https://de.wikipedia.org/wiki/Porsche_944) place more weight behind the driver.
- **Porsche 911 Turbo S, type 930**. The project uses the late European upright-headlamp 3.3-litre car with the factory output upgrade and a four-speed 930/36. See the [transaxle breakdown](https://californiamotorsports.net/pages/porsche-930-transaxle-specification), [period upgrade](https://en.wikipedia.org/wiki/Porsche_930), [German specifications](https://de.wikipedia.org/wiki/Porsche_930) and [performance table](https://www.auto-data.net/en/porsche-911-coupe-type-930-3.3-turbo-s-330hp-6655). Specifications vary across markets and years. I chose 432 Nm at 4,000 rpm for this car. The last table quotes 467 Nm and a different gearbox. The 40% front share is an estimate.
- **Aston Martin DB5**. The [factory heritage record](https://www.astonmartin.com/en/models/past-models/db5-db5-convertible) identifies the 4.0-litre engine and ZF gearbox. The engine torque is 280 lbf ft, converted to 379.63 Nm. The 52.5% front figure needs axle-scale evidence.
- **1977 Aston Martin V8 Vantage**. The [early V540](https://astonmartins.com/car/v8-vantage-v540-bolt-on-and-flip-tail/) and [period guide](https://supercarnostalgia.com/blog/aston-martin-v8-vantage-v540) describe the bolt-on and flip-tail variants. The chosen 375 bhp, 380 lbf ft and 1,727 kg are early-car estimates. The [factory model history](https://www.astonmartin.com/en/models/past-models/v8-vantage) spans later versions. The 54% front figure is also provisional.
- **2005 Aston Martin V8 Vantage**. See the [original 4.3](https://astonmartins.com/car/v8-vantage-4-3/), [performance table](https://www.auto-data.net/en/aston-martin-v8-vantage-2005-4.3-i-v8-32v-385hp-3054) and [model history](https://en.wikipedia.org/wiki/Aston_Martin_Vantage_(2005)). This setup uses the optional 19-inch wheels, 1,570 kg kerb, 302 lbf ft and the published 49/51 figure. Tables also list 1,630 kg under other mass conventions.
- **Current Aston Martin Vantage**. The [current Vantage](https://www.astonmartin.com/en/models/vantage-coupe) and [engineering page](https://www.astonmartin.com/en/models/vantage-coupe/engineering) quoted 680 PS for the standard coupe during this pass. The [launch announcement](https://media.astonmartin.com/introducing-new-vantage-engineered-for-real-drivers/) quotes 665 PS. This build follows the revised rating, 800 Nm, the 3.083 final drive and the factory 50/50 split.
- **2016 BMW 730d xDrive M Sport**. [BMW technical data](https://newsroom.bmwgroup.com/global/download/a7bd2ab8-8119-4d4d-97b0-51ba5d7b1c3d/20260722105938384-105.pdf) specify 195 kW, 620 Nm, 1,825 kg DIN or 1,900 kg EU and the eight-speed ratios. The 52% static front load is estimated. Axle limits are maximum permitted loads and cannot establish the static balance. The model changes driving torque split with measured wheel speed and longitudinal acceleration.

Power between published points is interpolated. Gear-change duration, boost response, clutch or converter behaviour, tyre force coefficients, ride and damper settings, the aerodynamic coefficients and the calibration of the stability systems are modelling assumptions where measurements are missing. Engine sounds are synthesized from firing pulses, RPM, load, tyre slip and relative speed. No commercial audio recordings are embedded.

### Additional road-car references in review

The new source manifests [motor21](../refs/motor21), [motor22](../refs/motor22) and [motor23](../refs/motor23) list the candidate originals and public URLs. The photographer, licence terms and metadata for a Commons file are on its associated File page. A URL in a manifest means the image was considered. It alone does not establish that a download succeeded or that the car in the image is an exact variant match.

- The 1988 944 Turbo S photographs include the wheel faces, hatch and rear graphics. The 930 and V540 sets require separating later and earlier trim. The 1978 flip-tail reference can only support shared parts on the earlier bolt-on Vantage.
- Aston Martin media photographs include views of the DB5 at 5,300 × 3,533, and the current Vantage lamp at 8,000 × 5,333, side strake at 8,000 × 5,333, brake at 8,256 × 5,504 and rear at 8,256 × 5,500. Paint, optional trim and interior specifications differ across examples.
- The 2005 Geneva motor show photographs are 2,592 × 1,944. The G11 M Sport picture is 3,347 × 2,488. A 2018 730Ld is useful for some trim details. Its long-wheelbase body does not set the 2016 short-wheelbase rear door or axle positions.

## Reversible asset compression

- The browser decoder is compiled from the project’s [Rust transport source and pinned crate versions](../build/transport). See [redistribution notices](../build/Transport-LICENSE), [Microsoft Lepton JPEG](https://github.com/microsoft/lepton_jpeg_rust), [lzma-rust2](https://crates.io/crates/lzma-rust2/0.27.0) and [XZ Utils](https://tukaani.org/xz/).
- The packer reproduces the standard geometry with [meshoptimizer 0.23](https://github.com/zeux/meshoptimizer/tree/v0.23), distributed with [its licence](../build/Meshopt-LICENSE). Repacking depends on the locked version. See the comparison of [file sizes and decoded hashes](Compression.json).
- Reference lists in [motor21](../refs/motor21), [motor22](../refs/motor22) and [motor23](../refs/motor23) include public exterior views, historic Porsche details, G11 M Sport, V8 Vantage variants, factory DB5 and current Vantage details. The retrieval lists include unavailable links. Only successfully opened images count as evidence. Filenames preserve which model variant was used. Verify the source page, authorship and terms before any redistribution.
- [Additional Porsche references](../refs/motor24) for pass three include the [1989 930 Turbo S LC25](https://commons.wikimedia.org/wiki/File:1989_Porsche_930_Turbo_S_LC25.jpg), a 1989 red 944 Turbo seen from both ends and two views of an earlier 930. The LC25 and the selected European upright-lamp car have differences in trim and equipment. The ordinary 944 Turbo photographs help with bumper sections shared with the S. The 1988 US 944 and European bumper inserts also differ. The BMW grille, rear lenses and bumper use pre-facelift 740d M Sport photographs for common sections. They cannot verify the 730d drivetrain.

## Wheel and cockpit sources

The [wheel geometry inputs](../road/rolling.json) name the images used to identify wheel designs, rim profiles, spoke counts and details of the hubs. The [control layouts](../road/cluster.json) define each dial's scale limits, angular range, assumed wheel diameter and steering ratio. The face artwork is drawn by [insignia.cjs](../road/insignia.cjs). The [interior source list](../refs/motor25) supplements the previous exterior reference lists.

- The 944 layout uses the later oval dashboard in a 1989 944 S2 photograph. The 930 five-instrument arrangement uses an earlier 1978 cabin photograph. Their details differ from some 1988 trim.
- For the DB5, an [Aston Martin photograph](https://media.astonmartin.com/wp-content/uploads/2024/10/9ff187cc30160d9241f7d86b6a00ee1a.jpg) shows the right-hand steering column, metal spokes, rivets and paired instruments. A [V8 Vantage cockpit](https://astonmartins.com/wp-content/gallery/v8-vantage/am012111.jpg) and a US-market 1979 car helped reconstruct the 1977 interior.
- The [2005 Vantage instruments](https://astonmartins.com/wp-content/gallery/vantage-4-3/dsc_3763_v8_vantage_instruments.jpg) and the [right-hand-drive dashboard](https://astonmartins.com/wp-content/gallery/vantage-4-3/dsc_3743_v8_vantage_interior.jpg) inform the opposing needles, wheel, console and vents. The [current Vantage](https://www.astonmartin.com/-/media/models---vantage-coupe/interior/scrollable/desktop/03_ngv-interior-desktop.jpg) has a different wheel, central touchscreen and display surround.
- For the G11, the 2017 Osaka show photograph of the 740d shows the right-hand-drive dashboard of the same generation. The game uses a left-hand-drive arrangement and a diesel scale.
- Hub travel, caster angles, camber curves, caliper size, arm lengths, tyre deformation, driver eye height and control placement are approximations. No suspension pickup survey or matched road-test telemetry was available. [Rust linkage assumptions](../build/suspension.rs) and [tyre calculations](../build/patch.rs) are explicit.

## New comparison library · 31 December 2026

The [first photo inventory](ReferenceLibrary.json) contains native image dimensions, source URLs, file digests, visual subject, view and restrictions on use for tracing. Gallery pages are listed in [collection 26](../refs/motor26) and [collection 29](../refs/motor29). Original links are in collections [27](../refs/motor27), [28](../refs/motor28) and [30](../refs/motor30). File extensions can differ from the format the server returned. The recorded format comes from decoding the file.

- [Pixar, Cars](https://www.pixar.com/cars) supplies finished frames, advertising views and development art. Only imagery of the finished design enters the appearance review.
- [Car and Driver, 2025 Vantage](https://www.caranddriver.com/aston-martin/vantage-2025) includes road views, the rear lamp and exhaust, mirrors, the cabin, storage and two engine views. [Aston Martin](https://www.astonmartin.com/en/models/vantage-coupe) supplies a current promotional photograph.
- Tim Cottingham’s AstonMartins.com galleries document the [DB5](https://astonmartins.com/car/db5/) and [4.3 Vantage](https://astonmartins.com/car/v8-vantage/). Several images identify individual parts while providing limited evidence for fine geometry.
- The [P2 V70 R](https://commons.wikimedia.org/wiki/Category:Volvo_V70_R_(P2)) and [VF Commodore](https://commons.wikimedia.org/wiki/Category:Holden_Commodore_(VF)) categories include views of related variants. Check each Wikimedia file page for the photographer, licence and subject. A shared model family alone does not establish the requested trim.

The original third-party photos are held apart from the open-source game. The inventory does not grant reuse rights. Each comparison board uses project renders. No new visual body fitting uses the historical image set after the owner's 01:00 note.

## Fresh comparisons, 31 December at 14:42 UTC

- The [1988 944 Turbo S in Silver Rose](https://www.pcarmarket.com/auction/1988-porsche-944-turbo-s-silver-rose/) supplies a profile and views under the bonnet and behind the wheels. US details need checking. The [1989 930](https://www.pcarmarket.com/auction/1989-porsche-911-turbo/) supplies common greenhouse geometry only.
- Compare the [DB5](https://www.wsupercars.com/wallpapers/aston-martin/1964-aston-martin-db5/) coupé separately from the convertible. Check the [early V8](https://commons.wikimedia.org/wiki/File:AstonMartinV8Vantage-red-Cropped.jpg) against a confirmed bolt-on car. Compare the [early Vantage](https://www.wsupercars.com/wallpapers/aston-martin/2006-aston-martin-v8-vantage/) with the [2006 auction gallery](https://www.pcarmarket.com/auction/2006-aston-martin-v8-vantage/). The moving 2025 Vantage is a Car and Driver image. Each original used for measurement has a link and hash in [the assessment](AngleReview.json).
- [BimmerToday in London](https://www.bimmertoday.de/2015/10/13/bmw-7er-2015-mit-m-sportpaket-730d-xdrive-g11-in-london/) identifies the original short-wheelbase 730d xDrive with M Sport equipment. The 2015 launch date precedes the target 2016 registration year.
- [CarsGuide](https://www.carsguide.com.au/car-reviews/2016-holden-commodore-ss-v-redline-sportwagon-review-road-test-39993) gives VF II wagon views. Cross-check the [later VF II specification](https://www.carsales.com.au/research/holden/commodore/2017/ss-v-redline/3b8577f3-b1d4-4e48-8180-5e5353c7c91f/) and [earlier listing](https://www.carsales.com.au/research/holden/commodore/2015/ss-v-redline/0f3c3d24-7133-4bc5-8695-db7e6fcfe015/). Tare mass cannot be substituted for kerb weight. The P2 set includes four [launch photo compositions](https://www.wsupercars.com/wallpapers/volvo/2003-volvo-v70-r/) with multiple crops in motor32.
- [Film stills](https://animationscreencaps.com/cars-2006/) and [advertising and still-image gallery](https://www.themoviedb.org/movie/920-cars/images/backdrops) are candidates. Images with imposed text, wrong model years, toys, crops or uncertain provenance require review before use. The project does not redistribute the original galleries.

## Fresh film-camera review · 31 December

[Eight film-camera studies](FilmAngles.json) record the exact still URLs, original dimensions, digests, traced subject widths, common camera, pose limits, measurements and next checks. The sources are Pixar’s Cars gallery, TMDB, ScreenCaps and AlloCiné. Copyright remains with the respective rights holders. The public study contains model renders and independently measured outlines. Reference pixels appear only in the owner's private review. The Snot Rod frame is a repeat control because an earlier crop came from the same shot. DJ's suspension, McQueen's road trip expression and effects such as neon halos can move an apparent edge. None of these single-view results is a measurement in millimetres.

## 06 detail study

[Source and purpose for each film observation](../refs/film-checks.psv) are recorded separately from the model-only renders. The [main register](ReferenceLibrary.json) gives original addresses and SHA-256 values. The inspector uses the displayed source dimensions to locate points, subject to projection, compositing and image resolution. Owner-supplied mesh revisions remain the basis for rendering.

- [Collecting Cars, 2004 Volvo V70 R](https://collectingcars.com/for-sale/2004-volvo-v70-r) supplies the British right-hand-drive automatic, body, open hood and engine references for the four-view study. The public guide excludes licence plates and VIN details.
- [Autoevolution, V70 R 2003–2004](https://www.autoevolution.com/cars/volvo-v70-r-2003.html) describes the 2.5-litre six-speed manual. Confirm the target year, power, axle loads and torque limits in period factory documents.
- [PCARMARKET, 2006 Aston Martin V8 Vantage](https://www.pcarmarket.com/auction/2006-aston-martin-v8-vantage/) is a secondary body and aperture check. Photographs 017 and 014 set the proposed adjustment. 005, 018 and the independent press image press43-008 were held out.

## 06 · Estate measurements, drivetrains and evidence quality

The [measurement report](EstateEngineering.md) records the results, discrepancies and next checks. The [source index](EstateSpecs.json) includes URLs and file digests for the checked technical PDFs. Images are for reference and remain separate from source distribution.

- [2004 V70 R engine, code 52](https://charm.li/Volvo/2004/V70R%20AWD%20L5-2.5L%20Turbo%20VIN%2052%20B5254T4/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Engine/System%20Specifications/Specifications%2C%20Mechanical/), [cylinder block data](https://charm.li/Volvo/2004/V70R%20AWD%20L5-2.5L%20Turbo%20VIN%2052%20B5254T4/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Engine/Cylinder%20Block%20Assembly/System%20Specifications/Specifications%2C%20Mechanical/General%20Data/), [ignition order](https://charm.li/Volvo/2004/V70R%20AWD%20L5-2.5L%20Turbo%20VIN%2052%20B5254T4/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Firing%20Order/), [alignment table](https://charm.li/Volvo/2004/V70R%20AWD%20L5-2.5L%20Turbo%20VIN%2052%20B5254T4/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Alignment/).
- [June 2003 R press pack](https://www.volvoclub.org.uk/press/pdf/presskits/R-PressKitJune2003.pdf), [pre-production R booklet](https://www.volvoclub.org.uk/tech/VolvoR-Oct2002.pdf), [SAE specification table, 2005](https://www.volvoclub.org.uk/tech/r-05-specs.shtml), [2006 comparison](https://www.volvoclub.org.uk/tech/r-06-specs.shtml).
- [MY16 SS V Redline Sportwagon](https://www.carsales.com.au/research/holden/commodore/2016/ss-v-redline/50bd29a6-0c3d-4b5a-8f6e-37618830b2b8/), [broader V8 Sportwagon range](https://www.auto-data.net/en/holden-commodore-sportwagon-iv-vfii-facelift-2015-6.2-v8-413hp-automatic-51264), [CarsGuide wagon views](https://www.carsguide.com.au/car-reviews/2016-holden-commodore-ss-v-redline-sportwagon-review-road-test-39993).
- [2016 manual sedan](https://collectingcars.com/for-sale/2016-holden-commodore-ss-v-redline), [2017 automatic sedan](https://collectingcars.com/for-sale/2017-holden-commodore-ss-v-redline), [LS3 crate dimensions](https://www.chevrolet.com/performance-parts/crate-engines/ls-lsx-engines/ls3-engine).
- [Chevrolet LS3 EFI guide, page 4](https://www.chevrolet.com/content/dam/chevrolet/na/us/english/index/performance/powertrain/performance-parts/installation-guides/01-images/ls3-efi-crate-engine-19419862.pdf), [long-block guide, page 5](https://www.chevrolet.com/content/dam/chevrolet/na/us/english/index/performance/resources/installation-guides/crate-engines/2023/01-pdfs/LS3_LS376_480_LS376_525_Long_Block_Installation_Guide_19420381_Supplier.pdf), [6L80 installation guide](https://www.chevrolet.com/content/dam/chevrolet/na/us/english/index/performance/powertrain/performance-parts/installation-guides/01-images/6l80-transmission-installation-instructions-19360715.pdf).

### Porsche reference study · 31 December

[Findings, exact years, controls, page numbers and tests](PorscheStudy.md) · [Gallery links](../refs/motor73) · [Photos 74](../refs/motor74) · [Additional controls 76](../refs/motor76) · [Close-ups 78](../refs/motor78) · [Workshop tables and Porsche Classic parts books](../refs/motor77).

Two 944 and four 930 collections add 318 checked files. A related 1989 M030 and 1989 Turbo LE illustrate common parts. The UK Limited Edition and regular G50 cars cannot confirm the four-speed WLS specification. Photographs, factory diagrams and scans retain their original rights. Their presence on a public page grants no licence to redistribute them.

### DB5 and 1977 Vantage follow-up

[Source-by-source assessment and lens assumptions](AstonStudy.md) · [392 additions in groups 81, 84, 85, 88 and 91](ReferenceLibrary.json) · [68,278 same-car pair checks](AstonRepeats.json) · [Lamp observations](AstonLamps.json) · [Window checks](AstonPartitions.json). The 1965 Gooding car is a 3995 cc left-hand-drive example. Keep the two 4.2-litre DB5 conversions separate. The restored blue first production Vantage, automatic silver prototype and manual red car differ in wheels, guards, number plate and engine equipment.

### Vantage 4.3 and current coupe

[Study, galleries and test limitations](VantageStudy.md) · [Early UK and press](../refs/motor92) · [Australian and Dubai galleries](../refs/motor96) · [Register, groups 93, 94, 95 and 97](ReferenceLibrary.json) · [Duplicate screening](VantageRepeats.json) · [Fixed end views](VantageLamps.json)

The NSW vehicle and the press and dealer cars can differ in ride height, market, paint and options. Two elevated US frames have estimated lenses. The 17-car register includes 2327 candidates at this stage.

### 2016 BMW 730d xDrive M Sport

[Photo groups and limitations](BMWStudy.md) · [Discovery](../refs/motor98) · [Additional listings](../refs/motor100) · [Trim variants](../refs/motor99) · [Walkarounds](../refs/motor101) · [Interior, controls and engine](../refs/motor102) · [View notes](../refs/bmw_views.py)

The pre-facelift London press car and August 2016 M Sport are the primary comparisons. A January 2017 example and two late-2015 profiles help test the result. Exclude incompatible lower trim, registration numbers, personal documents, altered wheels and unsupported appearance assumptions. The candidate uses newly generated geometry. Photography remains with each source.

### DJ · detailed sound system

[Speaker study](DJStudy.md) uses the same frozen library of supplied model provenance, film frames 2255, 2260 and 2320 and promotional references 060, 061 and 064. [Frame assignments](../refs/film-checks.psv) and [observed centres](../cars/dj06.json) separate the camera and centre measurements. The preview uses models derived from the supplied DJ GLB, its documented credit and the local Three.js rig. Film images remain in the owner comparison. [Screen-space measurements](DJColour.json) use fixed digital thresholds and do not imply physical lamp readings.

## Boost and DJ · 19:11 UTC

Boost uses film06-02272, film06-02274, film06-02277 and promo06-022 in the [frozen library](ReferenceLibrary.json). Camera and control data are in [the rear study](BoostStudy.md). The supplied starting mesh retains its own source entry. The lower wing is an interpretation of the two bands of coloured lights.

DJ uses film06-02260, film06-02255, film06-02320 and promo06-060, promo06-061 and promo06-064 from the same selection. [Trial settings](DJLightingTrials.json), [mask sensitivity](DJLightRevision.json) and [clearance](DJClearance.json) record revision E. Full film imagery remains outside the open repository. Links to the model builds and side-by-side renders are in the [DJ study](DJStudy.md).

### Wingo · 31 December, 19:43 UTC

User-supplied base file 2, with the original credits embedded. Frozen library entries film06-02291, 02294, 02297, 02301 and 02320 plus promo06-064 are the only photo references used in this revision. See [Wingo study](WingoStudy.md), [measured coordinates](../cars/wingo06.json) and [frame index](../refs/film-checks.psv). The reference frames stay in the private comparison. No new third-party model or music was added.

### Snot Rod · 31 December 2026, 20:09 UTC

Use the supplied GLB and seven existing files from [the reference index](ReferenceLibrary.json). Promo 022 and 060 provide the distant front and rear orientations. Film 2280 provides the intake, 2284 and 2287 the pipes, 2327 the side view and 2331 the burst. The reference list and licensing boundaries are unchanged. See [marked coordinates](../cars/snot06.json), [camera registrations](../cars/snot06-camera.json) and [test limits](SnotStudy.md). The cross-plane order and exhaust parameters are engineering assumptions. No external engine recordings were added.

## 20:40 UTC · Lightning McQueen, original race trim

[Reference directory and file hashes](ReferenceLibrary.json) · [Marks and framing](../cars/mcqueen06.json) · [Study](McQueenStudy.md)

Verified the 50 McQueen entries in the frozen library. Matched promo 068, 072, 049, 042 and 071 and film frame 420 to the rear panel. The graphic covers the first stay on 071. I used the four remaining lower links, the visible insert and port, the band, script and pan. The near wheel and face references include 1276, 1394, 1492, promo 069 and 070, with 050 for the dish depth and sidewall. Original film and promotional art belong to their respective owners. New geometry and material work builds on the supplied credited model. The Drive review uses reference crops. Public panels show renders. The course tests use the existing Rust vehicle parameters, with the new race mesh repacked locally.

## 21:10 UTC · Sally

[Study and reproduction](SallyStudy.md) · [Pose and feature marks](../cars/sally06.json) · [Camera registration](../cars/sally06-camera.json) · [Rack poses](SallyTurn.json)

The source model is the supplied GLB in slot 5. Studio 010 and film 12700 show the wheel, marker, headlights, mouth and body hardware. Film 12733 and 12765 show the flank. Film 12755 and 12759 show different expressions, 12774 and promo 031 show the retracted rear lid and promo 020 shows the illuminated marker. These entries come from the [fixed source directory](ReferenceLibrary.json). The original images stay in the private review. The comparison renders use the exported geometry, with and without the Three.js lighting pass. Measurements from the game use its own Rust model, recorded positions and tyre envelope. They are simulation checks.

### Doc Hudson · 06 measurement pass

The five rows for slot 6 in [the film inspection index](../refs/film-checks.psv) cover Promo 001, 013 and 075, Studio 015 and French 033. They were read at source resolution and verified against [the library hashes](ReferenceLibrary.json). Disney and Pixar artwork is used for measurement and the owner review. The public gallery contains renders of the supplied and revised models. [Study and limitations](DocStudy.md).

### 22:11 UTC · The King, number 43 and the first combined 06 tests

The source is the supplied slot 7 model with its original GLB credit. [KingStudy](KingStudy.md) links the 19 checked films and promotional images in the frozen reference index. The 14 camera fits cover 00370, 00392, 01267, 01367, 01374, 01429, 01433 and 01438, plus promos 005, 015, 016, 053, 066 and 067. The oblique and motion-blurred views bound the precision of the redrawn livery. The public references are descriptions, measurements and links. Private image crops stay in the owner edition. The mixed and class grids use the same circuit and vehicle parameters as the candidate pack. The temporary contact counter is in [contact_probe.py](../tests/contact_probe.py).

### Driving and traffic · 31 December 2026

The [traffic audit](Traffic.md) uses the 06 candidate dimensions in [FilmLaps06.json](FilmLaps06.json), the existing fitted Zandvoort road and the original [contact measurements](FilmContacts06.json). The earlier Rust source is preserved at [8819b08](https://github.com/Thor2709/Cars-Racing/tree/8819b089ba9d7fd1d0a32cac5cfb174466a8a93a/apex/build). The [comparison frames](../media/race/06/README.md) come from the two local WebAssembly builds in the same Three.js scene. The scaled plots use the measured simulation states and body extents. The following reserves and passing rules are engineering decisions for this game. No new external imagery or vehicle specifications entered this test.

### G11 and new wagon evidence · 31 December 2026, 23:12 UTC

The [BMW study](BMWOptics.md) keeps the cameras, body marks and photos from [the earlier G11 registration](BMWStudy.md). The 20 lighting frames use two actual packed models. The [first three transport trials](Transfer06First.md) record the same 30 GLB inputs across every stage.

The [estate extension](EstateReferences06.md) uses the second UK Volvo R gallery, Street Machine, Richmonds and Exhaust Notes Australia. Its [per-photo record](RoadReference06.json) separates shared mechanical details from body-specific evidence and rejected files. Read it alongside [the original library](ReferenceLibrary.json). The photographs stay out of the public build.

### V70 R P2 model · 31 December 2026, 23:41 UTC

See the [workshop study](P2Body.md) for geometry, inspection and limitations. The [2004 target](https://collectingcars.com/for-sale/2004-volvo-v70-r) supplies the colour, rail type, right-hand cabin and early exterior details. Twenty-six more inspections from the [2003 Edinburgh example](https://collectingcars.com/for-sale/2003-volvo-v70-r) are catalogued in the [extension](RoadReference06.json), including three subjects too distant to use. The [independent check](P2Cross.json) preserves the different early landmark conventions. The [edge series](P2Contours.json) uses whole optical boundaries. Paint colour, roof height, overhang, track and approximate 18-inch wheel geometry are design assumptions. The licence text is fictional.

### Holden Sportwagon · 1 January 2027, 00:12 UTC

See [body and lamp measurements](VFBody.md) and the [specific admission limits](RoadReference06.json). Two [stock wagon photos](https://www.carsguide.com.au/car-reviews/2016-holden-commodore-ss-v-redline-sportwagon-review-road-test-39993) identify this variant. The [modified wagon](https://www.streetmachine.com.au/events/drag-challenge/11-second-holden-vf-commodore-ssv-redline-sportwagon-wins-the-k-n-dial-your-own-class-at-drag-challenge-2018) supplies outer trim and greenhouse comparisons. Other VF wagon files include [the MY16 SV6](https://commons.wikimedia.org/wiki/Category:Holden_Commodore_%28VF_II%29_SV6) and additional VF II images. Read the exact links in vfsv, vfmy and vfad2 before using them. The two manifests have 2,659 records with 2,653 distinct hashes. Three newly identified repeats are different encodings or reductions. Their admission flags prevent them from being counted twice. The commissioned colour is an approximation. The number plates and drawn details belong to this model. The private comparison photographs retain their source rights.

### Late 930 front and sides · 1 January 2027

[Front, wings and interior changes](Type930Front.md) · [Pose estimates](Type930FrontCameras.json) · [62 front and 34 rear checks](Type930FrontStudy.json) · [Public before and after](../media/updates/2027-01-01-0116-09.jpg)

The Collecting Cars 1989 Limited Edition informs the twin intake slots, inclined H4-style lamps, wing shape, mirrors, sill bands and red Fuchs-style wheel centres. The same camera calculations are reused for both model versions. The two additional front controls are the 1987 blue and 1985 white Richmonds cars in [the additions](RoadReference06.json), identified by rs930b-002 and rs930e-006. Their headlamps were excluded from the camera calculations. The owners' plates and photos are not embedded as game textures. The comparison uses the same left-hand-drive four-speed WLS interpretation as before.

### 944 Turbo S · Front, tail and market-specific details · 1 January 2027

[Front and hinge study](Type951.md) · [Rear study](Type951Tail.md) · [Front photographs and lenses](Type951Cameras.json) · [Rear photographs and lenses](Type951TailCameras.json) · [44 new public views](../media/updates/2027-01-01-0216-08.jpg)

The UK M030 example supplies raised and lowered front lamps plus the [rear elevation](https://images.collectingcars.com/images/2020/04/rear.jpg) and the m30new-016, 017, 018 and 062 detail views in [the main set](ReferenceLibrary.json). The [US Silver Rose](https://images.collectingcars.com/006021/STM00275.jpg) is the 1988 Turbo S control. Its bumper pads, side markers, exhaust and missing rear wiper differ. The later UK Turbo supplies a European interpretation, including the outline lettering seen on this example. The paint is Guards Red and the plate is fictional. For shared features I checked three other Richmonds cars, [gold](https://richmonds.com.au/wp-content/uploads/2021/01/Porsche-944-Turbo-Gold-7.jpg), [first silver](https://richmonds.com.au/wp-content/uploads/2020/06/Porsche-944-turbo-silver-19.jpg) and [second silver](https://richmonds.com.au/wp-content/uploads/2022/05/Porsche-944-Turbo-Silver-6.jpg). See [the additions](RoadReference06.json) for source hashes and usage limits. The pictures are inspection sources only. The public sheet uses geometry and hand-drawn contours.

### DB5 · Front panels, lamp covers and trim · 1 January 2027

[Detailed study](DB5.md) · [48 matched views](../media/updates/2027-01-01-0246-10.jpg) · [Fixed cameras](DB5Cameras.json) · [All measured edges](DB5Study.json)

The silver 1965 DB5 from Gooding's Pebble Beach 2021 sale is the visual guide for white pilot lamps and overriders. The gate is exposed on the [silver 1963 car](https://images.collectingcars.com/016416/edited-3685.jpg). The [green 1965 conversion](https://images.collectingcars.com/019480/DSC02587.jpg) supplies elevated and close views of the front corners. The db63, db65 and good65 entries in [the catalogue](ReferenceLibrary.json) give the URLs and hashes. Two cars have engine conversions, and the lamps, mirrors and plate mounts differ. This study concerns their common exterior geometry. The public edition uses projected outlines and native model renders. The private review includes the photographed views for comparison.

### 1977 V8 Vantage · Manual with bolt-on rear spoiler · 1 January 2027

[Workshop study](V540.md) · [62 comparisons](../media/updates/2027-01-01-0316-11.jpg) · [Camera records](V540Cameras.json) · [Trace results](V540Study.json)

The [first production car](https://dylan-miles.com/wp-content/uploads/2025/02/V8V-11640A8D_1090-v01.jpg), photographed by Étienne Dricot for Dylan Miles, supplies the bumper guards, dark plate and production trim. [Gooding’s red manual](https://media.goodingco.com/image/upload/c_fill,g_auto,q_90,w_1280/v1/Prod/Portal/1977%20Aston%20Martin%20V8%20Vantage/1977-Aston-Martin-V8-Vantage-4) shows the cast wheels, exposed cooling ducts and lamp detail. The [silver automatic prototype](https://images.collectingcars.com/011005/V8-11737-A8C9972.JPG) supplies additional angles on exterior forms only. The vb77, good77 and dbbolt records in the [catalogue](ReferenceLibrary.json) contain source URLs and checksums. Owner review photographs are kept separate from the public model comparisons.

### 2005 V8 Vantage · 4.3 manual · 1 January 2027

[Body study](VH43.md) · [72 comparisons](../media/updates/2027-01-01-0346-12.jpg) · [Cameras](VH43Cameras.json) · [Outlines](VH43Study.json)

Collecting Cars UK [left and right](https://images.collectingcars.com/003707/DSC-5512.jpg) [lamp modules](https://images.collectingcars.com/003707/DSC-5516.jpg), [bonnet vent](https://images.collectingcars.com/003707/DSC-5518.jpg), [side outlet](https://images.collectingcars.com/003707/DSC-5571.jpg), [original wheel](https://images.collectingcars.com/003707/DSC-5507.jpg) and [rear cluster](https://images.collectingcars.com/003707/DSC-5578.jpg). The Australian 4.3 contributes the [front](https://images.collectingcars.com/095814/sales-12.jpg), [upper nose](https://images.collectingcars.com/095814/sales-15.jpg), [both](https://images.collectingcars.com/095814/sales-01.jpg) [profiles](https://images.collectingcars.com/095814/sales-57.jpg), [tail](https://images.collectingcars.com/095814/sales-41.jpg), [rear panel](https://images.collectingcars.com/095814/sales-44.jpg) and [rear quarter](https://images.collectingcars.com/095814/sales-39.jpg). Plate, wheels and some trim differ. These are visual reference links. Catalogue group 93 provides the UK manual and group 97 the Australian car. Use [the catalogue](ReferenceLibrary.json) to check exact photo IDs and file hashes. No third-party photos are packaged with the meshes.
### Vantage · current 4.0 V8 · 1 January 2027

[Body study](AM6.md) · [80 comparisons](../media/updates/2027-01-01-0416-13.jpg) · [Cameras](AM6Cameras.json) · [Measured results](AM6Study.json)

The [study](AM6.md) indexes the exact files used by each of the 30 comparison cameras, their original dimensions and their custodians. These include [front](https://images.collectingcars.com/083710/SS1-5604.jpg), [grille and lights](https://images.collectingcars.com/083710/SS1-5625.jpg), [lamps and wing](https://images.collectingcars.com/083710/SS1-5638.jpg), [wheel and gill](https://images.collectingcars.com/083710/SS1-5728.jpg), [rear](https://images.collectingcars.com/083710/SS1-5749.jpg), [lettering and badge](https://images.collectingcars.com/083710/SS1-5789.jpg), [corner duct and pipes](https://images.collectingcars.com/083710/SS1-5772.jpg) on the Collecting Cars Dubai car. Supplementary camera views include [Bramley](https://www.bramley.com/blobs/stock/14694/images/a3e829e0-8b49-494c-90e3-7c70a0b5dc0e/untitled-15-of-25.jpg) and [Aston Martin](https://media.astonmartin.com/wp-content/uploads/2024/10/f15adcdff6f0410c52a5871fc92b5ffd.jpg). Only images with the correct vehicle and approved catalogue status were used. Trim, colour, handedness, plates and lighting options vary. The photographs remain separate from the game and public comparison. All 3D geometry, drawn details and camera marks for this iteration are in the repository.

## Zandvoort • Expanded photographic study, 1 January

[Selection and exact URLs](CircuitLibrary06.json) · [Evidence and limitations](Straight06.md) · [Second optical check](Straight06Transfer.json)

| Source | Use |
|---|---|
| [Circuit Zandvoort corners](https://www.circuitzandvoort.nl/en/corners/) and [main grandstand](https://www.circuitzandvoort.nl/en/locations/main-grand-stand/) | Banked road, kerbs, control stripe, spectator access, roof station and rib layout |
| [Permanent stand in daylight](https://circuit-zandvoort.b-cdn.net/production/20240722_102653.jpg) | Underside lettering, end-panel print, seat chevrons, stairs and fasteners |
| [Dutch GP start at 7,712 pixels](https://dutchgp.com/app/uploads/2024/07/145A5963.jpg), [2025 start](https://dutchgp.com/app/uploads/2025/10/46A9175-3.jpg) and [Dutch GP overview](https://dutchgp.com/en/explore-the-track/) | Distinct seasonal event views for temporary structures, flags, vegetation and tyre marks |
| [Circuit Zandvoort and coast](https://circuit-zandvoort.b-cdn.net/production/A38I8892.jpg) | Aerial orientation, water features, arena and links to surrounding streets |
| [Dromo](https://studiodromo.it/portfolio/zandvoort/) | Construction reference only. Exclude pre-race graphics and simulated renders from final surface matching. |

The owner review includes photo comparisons. GitHub and the game use the generated geometry, renders, original graphic layouts and measurements. See the survey and attribution records above for the underlying geographic datasets.
