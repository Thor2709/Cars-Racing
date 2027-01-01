# Predicting tread temperatures and stopping distances

**1 January 2027 · 14.46 CET review · results cut 13.35 UTC**

## Physics review · 1 January 2027 · 14.46 CET · 10 A laboratory version

**09 A is live on private Sites version 10.** [Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Complete 09 A ZIP](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-09) · [Measured tyre comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) · [New code and traces](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/heat10) · [All 18 comparison sheets](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

The 10 A experiment tracks three tread zones, carcass, gas, rim, disc and pads at each wheel. On the later 94 seconds of a published cornering test, three-zone temperature error fell from 37.8 °C in the previous model to 6.6 °C. The first version of the new model was worse at 41.3 °C. The data covers one tyre. Estimated lateral force still has significant cold error. We ran 323 braking trials per version across 17 cars and 70 Rust checks on the revised candidate. Earlier car and circuit artwork remains unchanged.


![Track and two sides of the test tyre](../media/updates/2027-01-01-1446-17.jpg)

## What was missing in the prior build?

The prior tyre had a bulk temperature and one tread temperature. The surface and carcass exchanged heat, and the temperature of the carcass set inflation pressure instantly. Rotor heat could warm the tyre without an equal subtraction from the brake. The road received a fraction of slip work, but did not receive the corresponding heat lost by a warm tyre touching cold pavement. The model used the service brake's full torque limit to estimate work during wheel lock.

The candidate adds a thermal state for each shoulder and the middle of the tread. A heat path connects the three zones to the structure and then to trapped gas, rim, disc and pads. The gas has a finite heat capacity and sets pressure using absolute kelvin and pressure. Heat sent from a disc to its rim is removed from the disc. The normal dashpot in the tyre contributes the damping work calculated from the corrected 600 Hz wheel step. Shock absorber heat is kept separate. The service and parking brakes heat the assembly through their applied reaction. On a sticking wheel the controller's requested capacity can exceed the required reaction. The work estimate limits torque accordingly.

The pavement exchange follows the sign of the local temperature difference. Sliding and rolling also deposit energy in the road cells. The circuit solver queues contacts, so cars within a physics step read the same surface state. Grip and load distribution depend on inflation, camber, lateral shear and zone temperatures. Brake cooling follows relative airflow and the wake. Conditions include local water and reduced contact under flooding.

## What did the measured tyre actually do?

[Alcázar Vargas et al., Sensors 22, 6380](https://doi.org/10.3390/s22176380) tested an Austone Athena SP-6, 205/65 R15. In one test a constant slip angle of −8 degrees was applied at 60 km/h with 4,000 N normal force. The chart of sensor readings starts with nonuniform temperatures, around 43 to 58 °C. We used those plotted starting values even though the text describes a cold start. Figure 15 shows a rapid grip rise followed by a shallow decline.

We sampled the centre of each coloured trace in figures 14 and 15 once per second. A single crossing at 13 seconds hid sensor 5 and was interpolated. Sensors 3 and 4 provide an average for the more lightly loaded side, sensor 5 provides the middle and sensors 6 and 7 represent the more heavily loaded side. The article and chart data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). These estimates have finite graphical precision. They cannot recover individual force samples recorded by the authors.

The **measured-force** test drives heating with the published coefficient times load times the magnitude of lateral sliding velocity. The **coupled** test uses the tyre model's own lateral force to heat the rubber. The latter therefore exposes force errors. Air and road at 25 °C, initial structure at 36 °C, initial pressure of 230 kPa, dry friction parameter 1.13 and rolling resistance 0.011 are assumptions.

### Lateral grip and temperature error

Errors are root mean square differences. Temperature errors pool the three width groups. Grip error is the difference between predicted and plotted lateral force divided by load. The 09 A single tread temperature is scored against all three positions.

| Version | Heat input | 1–90 s, °C | 91–184 s, °C | 91–184 s, grip | Final cool side, °C | Final hot side, °C |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 09 A | Input from chart | 22.70 | 41.48 | 0.1039 | 132.8 | 132.8 |
| 09 A | Simulated force | 23.14 | 37.75 | 0.0924 | 126.1 | 126.1 |
| First attempt | Input from chart | 27.93 | 51.05 | 0.1846 | 116.6 | 180.2 |
| First attempt | Simulated force | 27.19 | 41.34 | 0.1439 | 113.0 | 159.6 |
| Revised | Input from chart | 1.34 | 5.59 | 0.0648 | 70.3 | 116.5 |
| Revised | Simulated force | 2.18 | 6.61 | 0.0590 | 70.7 | 111.9 |

At 184 s the measured groups were **55.6, 104.5, 111.8 °C**. The revised closed-loop test gives **70.7, 101.8, 111.9 °C**. The cooler side still runs high and initial grip rises too early. Comparing the initial 09 A to the new solver includes the advantage of measured individual starting zone temperatures. The first and revised candidates had exactly the same initial conditions.

Six effective parameters were estimated by regularized least squares. We used 18 instants five seconds apart through 90 s. The two starting guesses converged to a similar result. Fit and validation use different time steps, 0.1 s in the probe and 1/120 s in the game. Seconds 91–184 were excluded from the fit. The full chart was seen during development, so the later interval measures consistency on the same test. It is not an independent validation on a separate specimen.

| Parameter | First estimate | Revised | Meaning |
| --- | ---: | ---: | --- |
| Dry sliding heat retained at surface | 58.2% | 28.2% | Local work into active tread |
| Sliding heat sent to the road | 32% | 62% | Complement after tyre, core and ambient shares |
| Tread to belt conductance | 66 | 60 | W/K at 240 mm, fresh rubber |
| Effective active thickness | 3.50 | 2.79 | mm before wear |
| Lateral load redistribution coefficient | 0.600 | 0.807 | Estimated response to shear divided by load |
| Central load share | 0.343 | 0.428 | Reference inflation ratio of one |
| Adjacent zone conductance | 3.7 | 2.53 | W/K at 240 mm |

The trial also increased the share of slip heat distributed by load from 88 to 96%, allowed a larger lateral load asymmetry and reduced the water-dependent surface heat adjustment. The road share is derived. None of the fitted quantities identifies a material property uniquely. The brake assembly and wheel rim were absent from the measured reference rig and are effective approximations in this comparison.

## What changes for the driver?

Each build ran 19 scenarios for each of 17 cars, including initial temperatures of 4, 20, 70 and 112 °C, pressure changes of ±28 kPa, split friction, two steering cases, wear and water. The table uses identical speed and pedal inputs on a level uniform surface. ABS is active except in the final column. The driver commands full braking at 100 km/h and the measurement ends at 0.12 m/s. The wet case uses 1 mm of water. The worn tyre has lost 92% of the modelled usable rubber. These are simulation outputs. Film vehicles, historic cars and modern cars do not share one real equipment specification.

| Vehicle | 09 A dry | Revised dry | Cold 20 °C | Hot 112 °C | Wet | Wet, worn | Dry without ABS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boost](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-00.jpg) | 30.83 | 30.93 | 36.36 | 32.03 | 40.96 | 57.95 | 39.06 |
| [DJ](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-01.jpg) | 31.00 | 31.14 | 36.91 | 32.24 | 41.32 | 59.02 | 39.59 |
| [Wingo](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-02.jpg) | 30.69 | 30.66 | 36.08 | 31.83 | 40.39 | 57.29 | 38.67 |
| [Snot Rod](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-03.jpg) | 31.65 | 31.71 | 37.41 | 32.90 | 42.07 | 59.78 | 40.02 |
| [McQueen](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-04.jpg) | 30.71 | 30.70 | 36.31 | 31.85 | 41.15 | 58.82 | 39.25 |
| [Sally](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-05.jpg) | 31.63 | 31.67 | 37.31 | 32.83 | 41.66 | 59.31 | 40.05 |
| [Doc Hudson](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-06.jpg) | 31.26 | 31.30 | 37.35 | 32.67 | 42.00 | 59.96 | 39.64 |
| [The King](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-07.jpg) | 31.01 | 31.04 | 36.72 | 32.28 | 41.37 | 58.98 | 39.63 |
| [Porsche 944 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-08.jpg) | 38.39 | 38.38 | 42.07 | 42.53 | 52.45 | 60.80 | 51.63 |
| [Porsche 911 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-09.jpg) | 36.11 | 36.11 | 39.08 | 39.46 | 49.40 | 57.14 | 46.64 |
| [Aston Martin DB5](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-10.jpg) | 42.97 | 42.94 | 47.34 | 47.64 | 64.65 | 75.74 | 56.58 |
| [Aston Martin V8 Vantage ’77](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-11.jpg) | 36.34 | 36.34 | 39.39 | 39.81 | 53.37 | 62.33 | 45.70 |
| [Aston Martin V8 Vantage ’05](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-12.jpg) | 35.83 | 35.82 | 40.54 | 38.32 | 46.73 | 53.75 | 47.54 |
| [Aston Martin Vantage](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-13.jpg) | 35.54 | 35.54 | 39.66 | 37.72 | 45.45 | 52.03 | 45.70 |
| [BMW 730d xDrive](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-14.jpg) | 34.32 | 34.30 | 37.29 | 37.75 | 44.72 | 51.26 | 44.33 |
| [Volvo V70 R](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-15.jpg) | 37.45 | 37.43 | 40.85 | 41.27 | 48.23 | 55.23 | 49.17 |
| [Holden SS V Redline](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1446-16.jpg) | 38.36 | 38.37 | 41.88 | 42.31 | 49.75 | 57.27 | 51.09 |

All distances are in metres. The change between the two warm dry cases is small. Compare the Volvo's 09 A measured 37.45 m with 37.43 m on this surface. The 36.30 m figure came from a different generated strip. That difference cannot be attributed to the brake code.

The 323 thermal ledgers in the revised candidate each integrated 310 to 733 kJ across the car. The greatest absolute accumulated imbalance per trial was 0.01112 J. No thermal bounds clipped a state in the braking matrix. This checks the heat rate accounting inside the model. It does not validate absolute energy loss, the whole road network or the inferred brake parameters. Two early thermal unit checks incorrectly assumed that a more heavily loaded or worn tread must always get hotter, even on a cold surface with mild slip. Revised tests separate sustained heating from unloaded cooling. All 70 checks pass.

## Professional comparison

- [FTire documentation](https://www.cosin.eu/wp-content/uploads/ftire_model.pdf), section 4.2, describes tread elements inside and outside the contact patch, structural loss, area fractions and thermal coupling to the road. The current 120 Hz system uses three width groups and an average rolling contact fraction. It cannot model a local flat spot at one angular position.
- [Harsh and Shyrokau](https://doi.org/10.3390/app9245328) compare thermal tyre models, carcass and gas histories, the effect on force and manoeuvre-specific errors. We use separate gas and structure states. Measured temperature-dependent coefficients for each compound remain unavailable.
- [Siemens MF-Tyre/MF-Swift](https://blogs.sw.siemens.com/simcenter/mf-tyre-mf-swift/) calls for controlled velocity and temperature tests. [MegaRide thermoRIDE](https://www.megaride.eu/products/thermoride/) uses additional layers and laboratory identification of material properties. A single fixed-speed test cannot establish equivalent quality.
- [Measured test data and full trial protocols](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/heat10) include all three solver versions. [Numeric report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Heat10.json) · [Sources](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/ThermalSources10.json) · [09 A driving and audio tests](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md) · [08 A suspension, tyre, brake and airflow review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics08.md)

### Time remaining and freeze

The owner set the development stop for **14.55.23 UTC on 1 January 2027**. The final action is to upload and verify the frozen project in Drive and GitHub, then stop. The site retains its separate access setting.

- Completed the 09 A upload and verified every file in the GitHub download against the assembled Drive set. The full 09 A steering study completed with 4,352 finishers in 544 races and no sampled road-edge crossings.
- Completed the measured heat study and 969 paired-condition brake runs across three solver revisions. The 10 A experiment is available under lab/heat10. The full game in this interval snapshot is the deployed 09 A release.
- Continue with circuit tests of the revised solver, braking feedback, performance checks and startup validation. Promote a candidate only after review. Open gaps include cold grip, tyre-specific data, road friction measurements and sound calibration. Record unresolved work at the freeze.
