# Build a dedicated, throwaway regression probe. Only numerical
# parameters change. This does not copy the observed trace to the game.
from pathlib import Path as P
t=P('build/thermics.rs').read_text()
constants=['0.582-0.071*wet','0.32*power','66.+29.*wear','0.0035-0.00154*wear','0.60*shear','0.343+0.55','3.7*size','0.147*roll','0.704*roll','0.88*load[i]+0.12*base']
vary=['(unsafe{TRIAL[0]})-0.04*wet','(0.902-unsafe{TRIAL[0]})*power','(unsafe{TRIAL[1]})+29.*wear','(unsafe{TRIAL[2]})*0.001*(1.-0.44*wear)','(unsafe{TRIAL[3]})*shear','(unsafe{TRIAL[4]})+0.55','(unsafe{TRIAL[5]})*size','0.147*roll','0.704*roll','0.96*load[i]+0.04*base']
for a,b in zip(constants,vary):
 assert t.count(a)==1,a
 t=t.replace(a,b)
t='static mut TRIAL:[f32;6]=[0.;6];\n'+t.replace('0.065+0.071*wet','0.065+0.04*wet').replace('0.87,0.87','0.97,0.97').replace('self.inflation,pressure,DT,out','self.inflation,pressure,DT*12.,out')
P('build/cal10.rs').write_text(t)
src=P('build/engine.rs').read_text().replace('include!("thermics.rs");','include!("cal10.rs");')
d=P('tests/thermal-driver.rs').read_text().replace('for mode in 0..2{','for mode in 0..1{').replace('let file=', 'unsafe{for i in 0..6{TRIAL[i]=std::env::args().nth(6+i).unwrap().parse().unwrap();}}\n    let file=').replace('for tick in 0..=184*120','for tick in (0..=90*120).step_by(12)')
P('build/adjust10.rs').write_text(src+'\n'+d)
