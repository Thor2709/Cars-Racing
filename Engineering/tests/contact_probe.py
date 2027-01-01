"""Count the exact automated-grid contact branches on a temporary build.
No code is inserted in the runtime that ships to the player.
"""
from pathlib import Path

def inject(trial):
 b=trial/'build'
 assert trial.name.startswith('gridtrial-')and b.is_dir()
 def splice(p,old,replacement):
  txt=p.read_text()
  if txt.count(old)!=1:raise ValueError((p.name,old))
  p.write_text(txt.replace(old,replacement))
 engine=b/'engine.rs'
 splice(engine,'const N: usize = 4096;',"""const N: usize = 4096;
static mut PROBE_COUNTS: [u32; 6] = [0; 6];
static mut PROBE_BITS: u64 = 0;
static mut PROBE_LAST: u64 = 0;
#[no_mangle]
pub unsafe extern "C" fn probe_count(i:usize)->u32 {PROBE_COUNTS[i]}
unsafe fn probe_step(index:usize, group:usize) {
    let mask=1u64<<index;
    PROBE_COUNTS[group+1]+=1;
    if PROBE_LAST&mask==0 {PROBE_COUNTS[group]+=1;}
    PROBE_BITS|=mask;
}
""")
 splice(engine,'fn reset(len: f32) {','fn reset(len: f32) {\n    PROBE_COUNTS=[0;6]; PROBE_LAST=0; PROBE_BITS=0;')
 splice(engine,'    for i in 0..8 {\n        for j in i + 1..8 {','    PROBE_LAST=PROBE_BITS; PROBE_BITS=0;\n    for i in 0..8 {\n        for j in i + 1..8 {')
 test='if gap.abs() < longitudinal && lat.abs() < lateral {'
 splice(engine,test,test+'\n                probe_step(8*i+j,0);')
 splice(engine,'if imp * gap > 0. {','if imp * gap > 0. {\n                        PROBE_COUNTS[4]+=1;')
 wall='collision(car, &DIMS[grid_id(selected, i)], i == 0 && auto == 0);'
 splice(engine,wall,'let prev_lane=car.lane;\n        '+wall+'\n        if prev_lane!=car.lane {probe_step(i*8,2);}')
 # i==j is never used for a car pair. Use the 8 diagonal bits for the
 # rail projection, so each pair and each car has its own lifetime.
 js=trial/'tests/laps.cjs'
 splice(js,' if(full)for(let i=0;i<8;i++){',""" const [pairStarts,pairSteps,railStarts,railSteps,speedExchanges]=Array.from({length:5},(_,i)=>w.probe_count(i));
 fs.writeFileSync(path.resolve(__dirname,'../logs/probe-'+mixed+'-'+id+'.json'),JSON.stringify({models:grid,pairStarts,pairSteps,railStarts,railSteps,speedExchanges}));
 if(full)for(let i=0;i<8;i++){""")
