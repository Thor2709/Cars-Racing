# Panels and raised trim · development 05

These are matched, fixed studio views of the fourth pass and the subsequent physical detailing work. Both use the actual car meshes. The before and after views use the same camera. The absolute image widths differ slightly. The seven production cars are still being revised.

The badges are new drawings based on the photographic references, including the grey V8 with the grille blank and the close-up of the yellow 2005 car. The grille badge varies between early V8s. Thicknesses and small lettering dimensions are estimates.

[Measurement tables](Geometry.json) · [Cameras](Cameras.json) · [Full fourth pass](../04)

The material test forces the windows opaque and looks for exposed interior materials. The two widths are 1,000 and 1920 px. These tests cover the sampled views only. They do not establish physical accuracy. Each emblem is compared with its isolated silhouette. The 930 wing blocks a steep view of the script. The separate 22° rear view clears it.

Distance error measures the difference between the nominal mounting depth and the depth recovered from the GLB at each sampled perimeter vertex. It is a numerical consistency check, independent of how closely our dimensions match a particular real example.

## Reproduction

From the road folder, compile the Rust contact and inspection libraries as described in contact.py and leaks.py. Use the normal wheel and visibility build prerequisites from pass four. Run these after generating the seven GLBs in draft.

```sh
for task in weatherstrip presscheck closures badgecheck contact legibility leaks
do
  python "$task.py" draft check
done
WIDTH=1920 python witness.py draft check
python ../tools/edge-report.py check
PX=1150 python closeup.py draft plates ../media/road/05/details/Cameras.json
```

## 944 Turbo S

| Detail | Before | After |
| --- | --- | --- |
| Crest front | ![944 Turbo S before](before/8-crest-front.jpg) | ![944 Turbo S after](after/8-crest-front.jpg) |
| Script rear | ![944 Turbo S before](before/8-script-rear.jpg) | ![944 Turbo S after](after/8-script-rear.jpg) |

## 930 Turbo S

| Detail | Before | After |
| --- | --- | --- |
| Crest front | ![930 Turbo S before](before/9-crest-front.jpg) | ![930 Turbo S after](after/9-crest-front.jpg) |
| Lettering rear | ![930 Turbo S before](before/9-lettering-rear.jpg) | ![930 Turbo S after](after/9-lettering-rear.jpg) |
| Script rear | ![930 Turbo S before](before/9-script-rear.jpg) | ![930 Turbo S after](after/9-script-rear.jpg) |

## DB5

| Detail | Before | After |
| --- | --- | --- |
| Crest front | ![DB5 before](before/10-crest-front.jpg) | ![DB5 after](after/10-crest-front.jpg) |
| Script rear | ![DB5 before](before/10-script-rear.jpg) | ![DB5 after](after/10-script-rear.jpg) |
| Crest rear | ![DB5 before](before/10-crest-rear.jpg) | ![DB5 after](after/10-crest-rear.jpg) |
| Grille | ![DB5 before](before/10-grille.jpg) | ![DB5 after](after/10-grille.jpg) |

## 1977 V8 Vantage

| Detail | Before | After |
| --- | --- | --- |
| Script side | ![1977 V8 Vantage before](before/11-script-side.jpg) | ![1977 V8 Vantage after](after/11-script-side.jpg) |
| Crest rear | ![1977 V8 Vantage before](before/11-crest-rear.jpg) | ![1977 V8 Vantage after](after/11-crest-rear.jpg) |
| Blank | ![1977 V8 Vantage before](before/11-blank.jpg) | ![1977 V8 Vantage after](after/11-blank.jpg) |
| Bonnet | ![1977 V8 Vantage before](before/11-bonnet.jpg) | ![1977 V8 Vantage after](after/11-bonnet.jpg) |

## 2005 V8 Vantage

| Detail | Before | After |
| --- | --- | --- |
| Crest front | ![2005 V8 Vantage before](before/12-crest-front.jpg) | ![2005 V8 Vantage after](after/12-crest-front.jpg) |
| Crest rear | ![2005 V8 Vantage before](before/12-crest-rear.jpg) | ![2005 V8 Vantage after](after/12-crest-rear.jpg) |
| Script rear | ![2005 V8 Vantage before](before/12-script-rear.jpg) | ![2005 V8 Vantage after](after/12-script-rear.jpg) |

## Vantage

| Detail | Before | After |
| --- | --- | --- |
| Lettering side | ![Vantage before](before/13-lettering-side.jpg) | ![Vantage after](after/13-lettering-side.jpg) |
| Crest front | ![Vantage before](before/13-crest-front.jpg) | ![Vantage after](after/13-crest-front.jpg) |
| Crest rear | ![Vantage before](before/13-crest-rear.jpg) | ![Vantage after](after/13-crest-rear.jpg) |
| Lettering rear | ![Vantage before](before/13-lettering-rear.jpg) | ![Vantage after](after/13-lettering-rear.jpg) |
| Gill | ![Vantage before](before/13-gill.jpg) | ![Vantage after](after/13-gill.jpg) |

## 730d xDrive M Sport

| Detail | Before | After |
| --- | --- | --- |
| Crest front | ![730d xDrive M Sport before](before/14-crest-front.jpg) | ![730d xDrive M Sport after](after/14-crest-front.jpg) |
| Crest rear | ![730d xDrive M Sport before](before/14-crest-rear.jpg) | ![730d xDrive M Sport after](after/14-crest-rear.jpg) |
| Script rear | ![730d xDrive M Sport before](before/14-script-rear.jpg) | ![730d xDrive M Sport after](after/14-script-rear.jpg) |
| Lettering rear | ![730d xDrive M Sport before](before/14-lettering-rear.jpg) | ![730d xDrive M Sport after](after/14-lettering-rear.jpg) |
| Flag | ![730d xDrive M Sport before](before/14-flag.jpg) | ![730d xDrive M Sport after](after/14-flag.jpg) |
