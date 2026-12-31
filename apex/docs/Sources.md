# Source register and reuse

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
