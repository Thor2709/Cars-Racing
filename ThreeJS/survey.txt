Circuit Zandvoort | 3D survey reference

Start with Circuit.ply in CloudCompare. It contains 6,040,161 AHN6 points, including vegetation and barriers. One metre per unit. Right-handed coordinates with X east, Y north, Z up. To recover RD New (EPSG:28992) add 97000 to X and 488600 to Y. Elevation is NAP (EPSG:5709). Use class 2 as a starting point for ground selection. It includes the verges too. The PLY uses the upper byte of each source colour channel and local float coordinates.

Circuit/ contains four full-precision LAZ extracts in original survey coordinates. A roughly 56 m wide selection follows a hand-traced loop. Its boundary is a selection aid only. It does not define the racing line or track limits. These data have not been smoothed or combined with earlier surveys. Two further full tiles to the north cover surroundings outside the cutout. six.txt lists raw AHN6 sources and byte lengths. Regional archive tiles cover a larger area and different survey years. Use those separately as changes to the circuit and different registrations can create false bumps.

AHN6 credit for reuse
Actueel Hoogtebestand Nederland (AHN6), Het Waterschapshuis, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/
https://www.ahn.nl/actueel/eerste-deel-ahn6-beschikbaar
Changes include selection along the circuit, conversion to PLY, coordinate translation and RGB conversion as described above.

Building credit for reuse
3DBAG by the 3D geoinformation research group (TU Delft) and 3DGI, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/
https://docs.3dbag.nl/en/copyright/
https://api.3dbag.nl/collections/pand/items?bbox=97000,488600,98600,490200&limit=100
Version v20250903. Buildings.city.json combines 552 records from paginated CityJSON responses. Vertices were re-indexed and transformed to a common millimetre grid. Coordinates use EPSG:7415. Apply the CityJSON scale and translation then subtract the PLY origin for alignment. LoDs 1.2, 1.3 and 2.2 represent the same structures. Pick one. Building roof and wall geometry is reconstructed, not a centimetre survey.

Five 4 m by 4 m road patches selected from aerial imagery. Class 2 only. Spacing = square root of area divided by count. Residual = standard deviation from a local best-fit plane. It mixes real road shape and measurement noise. Neither figure measures absolute vertical accuracy.

Patch | RD X | RD Y | points | points/m² | nominal spacing cm | mean elevation m NAP | plane residual cm
Final bend 97235.2 488960 268 16.8 24.4 7.88 2.02
Main straight 97458.8 489520 320 20.0 22.4 5.216 2.18
Tarzan 97540 489666 314 19.6 22.6 6.669 2.04
Infield 97800 489232 640 40.0 15.8 5.546 2.0
East bend 98214 489240 596 37.2 16.4 4.485 1.88

Use this for road grade, crossfall and banking. Check the results against independent measurements before treating them as simulation-grade. Kerb steps and fine bumps require denser ground-based measurements. Do not interpret colour as a material classification.
