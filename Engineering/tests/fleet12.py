"""Audit the shipped Rust inputs and the matching 748-case regression data.
Use python tests/fleet12.py to write a Markdown review and matching CSV.
"""
import re,sys,json,math,statistics as st,csv
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
b=root/'build';docs=root/'docs'
if not b.is_dir():b,docs=root.parent/'ThreeJS',root.parent/'Reports'
def src(n):return (b/(n+'.rs')).read_text()
def rows(raw):
 return [[float(n) for n in v.split(',') if n.strip()]for v in re.findall(r'(?m)^\s*\[([0-9., \-]+)\],',raw)]
def values(raw,s,e):
 return [float(n)for n in raw.split(s,1)[1].split(e,1)[0].split(',')if n.strip()]
def read(s):return json.loads((docs/(s+'.json')).read_bytes())
vehicles=read('Fleet08')['vehicles']
equipment=rows(src('fitment').split('const EQUIPMENT')[1].split('];\nfn fitment')[0])
dim=rows(src('packed/chassis'))[:17]
front=rows(src('profile'))[:17]
fiction=values(src('impulse'),'map_or_else(||[','][id]')
fictionW=values(src('engine'),'let power = [','][model]')
assert '(pull, 0.24, 0.50, 0.48)'in src('engine')
production=[{k:float(v)for k,v in re.findall(r'(?m)^\s*([a-z_]+): ([-+.0-9]+),',q)}for q in src('packed/production').split('Variant {')[1:]]
assert len(vehicles)==len(equipment)==len(dim)==len(front)==17 and len(production)==9 and len(fiction)==len(fictionW)==8
pre=json.loads((root/'lab/grids12/prep12.json').read_bytes())['results']
assert pre==read('Preparation10')['results'] and len(pre)==306
def stop(k,warm,wear,road='wet'):
 r=[v['distance']for v in pre if v['id']==k and v['roadName']==road and v['loss']==wear and v['temp']==warm]
 assert len(r)==1
 return r[0]
data=[]
for i in range(17):
 eq=equipment[i]
 car=production[i-8] if i>=8 else dict(mass=fiction[i],kw=fictionW[i]/1000,balance=0.5,h_cg=0.48)
 assert car['mass']>800 and 0.25<car['balance']<0.7 and len(eq)==10
 row={'id':i,'name':vehicles[i]['name'],'road_model':int(i>=8),'mass_kg':int(car['mass']),'static_front_pct':round(car['balance']*100,2),
      'static_rear_pct':round(100*(1-car['balance']),2),'power_kW':round(car['kw'],2),'power_hp_mechanical':round(car['kw']*1.34102209,1),
      'peak_Nm':car.get('peak',''),'cg_height_m':car['h_cg'],'wheelbase_m':dim[i][0],'projected_front_m2':front[i][0],
      'drag_area_m2':car.get('cd_area',''),'front_frequency_Hz':car.get('freq_f',''),'rear_frequency_Hz':car.get('freq_r',''),
      'front_mm':eq[0],'rear_mm':eq[1],'sidewall_F_mm':eq[2],'sidewall_R_mm':eq[3],
      'rotor_F_mm':eq[4],'rotor_R_mm':eq[5],'cold_F_kPa':eq[6],'cold_R_kPa':eq[7],'nominal_front_brakes_pct':round(100*eq[8],1),
      'warm_dry_m':stop(i,'warm',0,'dry'),'warm_wet_m':stop(i,'warm',0),'cold_wet_m':stop(i,'cold',0),'worn_cold_wet_m':stop(i,'cold',.9)}
 data.append(row)
with (docs/'Fleet12.csv').open('w',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
ref='https://github.com/Thor2709/Cars-Racing/blob/main/apex/'
power='\n'.join('| {name} | {mass_kg} | {static_front_pct:.1f} / {static_rear_pct:.1f} | {power_kW:.1f} | {power_hp_mechanical:.1f} | {peak} | {wheelbase_m:.3f} | {projected_front_m2:.2f} |'.format(**r,peak=('%g'%r['peak_Nm']if r['road_model']else '—'))for r in data)
wheels='\n'.join('| {name} | {front_mm:g} / {rear_mm:g} | {cold_F_kPa:g} / {cold_R_kPa:g} | {rotor_F_mm:g} / {rotor_R_mm:g} | {nominal_front_brakes_pct:.1f}% |'.format(**r)for r in data)
stops='\n'.join('| {name} | {warm_dry_m:.2f} | {warm_wet_m:.2f} | {cold_wet_m:.2f} | {worn_cold_wet_m:.2f} | {diff:+.2f} |'.format(**r,diff=r['worn_cold_wet_m']-r['warm_wet_m'])for r in data)
summ=[st.median(r[key]for r in data)for key in ['warm_dry_m','warm_wet_m','cold_wet_m','worn_cold_wet_m']]
assert [round(y,2)for y in summ[1:]]==[40.95,47.98,61.93]
review=f"""# The 17 cars in the published 12 A build

[Downloadable values](Fleet12.csv) · [Automatic driving](Driving12.md) · [Primary sources](Sources.md) · [Performance](Driving11.md)

## What is actually different between cars?

The nine road cars use separate torque curves, power ceilings, ratios, axle loads and body-frequency targets. The eight fictional vehicles have separate masses, power scales, geometry, tyres, baseline spring rates and engine voices. They still share a 50/50 static load split, a 0.48 m centre-of-gravity height and a simplified propulsion law. There is no defensible measured peak engine torque to quote for them. The dash is left blank in that column. Engine sound and shaft torque are calculated separately.

The figures below are **simulation inputs**. Production specifications and engineering estimates are mixed. In particular, the Holden estate's mass with fuel and weight split involve estimates. The automatic Volvo uses the 350 Nm specification. Power in hp is mechanical horsepower, so its number can differ from a badge or metric PS. For the eight characters, power is a force-model scale. Wheelbase is obtained from the supplied geometry. The projected head-on area is a silhouette measurement from the rendered model. Drag area, where specified, is separate in the CSV.

| Vehicle | kg | Front / rear % | kW | hp | Peak Nm | Wheelbase m | Area m² |
|---|---:|---:|---:|---:|---:|---:|---:|
{power}

## Wheel and brake setup

All pairs run front then rear. Section width, rotor diameter and cold gauge pressure are the values the solver reads. Pressure rises with the temperature of the trapped gas. The nominal hydraulic share precedes wheel-specific interventions. Some rotor sizes, pressures and leverage are estimates. Do not use these settings as maintenance instructions.

| Vehicle | Width mm | Cold kPa | Disc mm | Nominal front share |
|---|---:|---:|---:|---:|
{wheels}

## Why tread depth matters

Level generated asphalt, simulated stops from 100 km/h. The last column is the extra wet distance between a cold 90%-worn start and a new warm one. It combines two effects. Use the two middle wet columns to isolate cold temperature on fresh tyres, then compare the last two wet trials for the wear penalty at a cold start. The dry and wet conditions also differ in air and road temperatures.

| Vehicle | Dry warm m | Wet warm m | Wet cold m | Wet cold 90% m | Extra m |
|---|---:|---:|---:|---:|---:|
{stops}

The medians for the four conditions are {summ[0]:.2f}, {summ[1]:.2f}, {summ[2]:.2f} and {summ[3]:.2f} m. Each of the 306 pressure, temperature and recovery trial records matched the 10 A results, down to the stored precision. The raw run file is in [lab/grids12]({ref}lab/grids12/prep12.json).

## Evidence against outside references

- **Tyre force.** The [tyre and pavement study](Dynamics08.md) checks algebra against public PAC2002 and MF6.2 examples. Agreement with parameter files checks reproduction of published curves. There is no measured force surface for each installed tyre.
- **Heat.** The [three-region model](Thermal10.md) uses [Alcázar Vargas et al.](https://doi.org/10.3390/s22176380). On the later 94 seconds, three-zone temperature RMS error went from 37.75 °C to 41.34 °C on the first attempt, then 6.61 °C. The later data had already been examined. The cooler shoulder is still biased high and the evaluation is not an independent blind test.
- **Asphalt.** The [pavement model](Dynamics08.md) distributes water over 160,332 paved cells. A modelled 42 mm/h storm produced a depth of 0.878 mm on average and 3.673 mm at the largest cell in that study. These are scenario outputs. Height and colour observations do not determine wet friction.
- **Suspension.** The four-post test compares to a finer time step of the same equations. The 475 sinusoidal inputs in [the rig study](Dynamics08.md) reduced average numerical disagreement from about 2.59% to 0.091%. A physical spring, tyre and damper test is still required to validate the coefficients.
- **Air and chassis.** The wind rig used 306 disturbances and 51 calm controls. Opposing 5 m/s gusts at 120, 160 and 200 km/h follow the research protocol cited in [the comparison](Dynamics08.md). They test sign, load distribution and yaw response. Measured yaw histories and vehicle-specific wind-tunnel maps remain missing.
- **Brakes.** The [split and changing grip tests](Driving10.md) draw on [UN Regulation 13-H, Annex 6](https://eur-lex.europa.eu/eli/reg/2015/2364/oj/eng). They adapt selected scenarios. The test surface, drivetrain and warning system differ from regulatory testing. There is no certification claim.
- **Engine and tyres on audio.** The [Rust sound study](Acoustics09.md) records gas exchange, cylinder pressure, pipe response, tyre modes and numerical stability. The [completed sound review](Driving09.md) reports the power mismatch and explains why the torque tables remain authoritative.

The figures in this file are regenerated from the Rust source, the projected geometry and the 12 A straight-line trial archive by tests/fleet12.py. The vehicle study index uses the same 17 slots as the game. See [the deployment inventory](Site12.json) for the game binary hash.
"""
(docs/'Fleet12.md').write_text(review)
print(len(data),'cars',summ,[(r['name'],r['mass_kg'],r['peak_Nm'])for r in data[-3:]])
