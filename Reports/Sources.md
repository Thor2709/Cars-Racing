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
