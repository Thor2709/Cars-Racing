// Persistent contact history at the 4096 measured cross sections.
// The transverse sample pitch is 0.3125 m. One cell is deliberately
// coarser than a tyre. Linear distribution conserves area and energy.
// All 32 tyres read before any write. A test pad bypasses this field.
const CELL_COUNT:usize=N*WATER_PITCH;
const LANE_STEP:f32=20./(WATER_PITCH-1) as f32;
const HEAT_J_PER_M2_K:f32=8150.;
#[derive(Clone,Copy,Default,Debug)]
struct TraceLayer{
    removed:f32,    // fraction of undisturbed water removed
    rubber:f32,     // deposited tread compound g / m²
    dirt:f32,       // fractional area affected by carried grit
    excess:f32,     // surface skin temperature rise in K
}
impl TraceLayer{
    fn aged(self,dt:f32,moisture:f32,rate:f32)->Self{
        if dt<=0.{return self}
        // Simplified local recharge. Water recovery is much faster
        // than the loss of laid rubber. No water on a dry baseline.
        Self{
            removed:if self.removed>1e-6{self.removed*(-dt*rate).exp()}else{0.},
            rubber:self.rubber*(-dt*(0.000013+0.00019*moisture)).exp(),
            dirt:if self.dirt>1e-6{self.dirt*(-dt*(0.0028+0.006*moisture)).exp()}else{0.},
            excess:self.excess*(-dt*(0.031+0.071*moisture)).exp()
        }
    }
    fn density(self)->f32{
        self.rubber/(self.rubber+1.6)
    }
    fn effect(self,wet:f32)->f32{
        // A conditioned dry surface gains adhesion. In the wet,
        // rubber filling the surface voids loses the advantage.
        (1.+(0.045-0.118*wet)*self.density())*(1.-0.29*self.dirt)
    }
    fn integrate(&mut self,w:f32,z:WheelPass){
        if z.dose>0.{
            let lifted=(w*z.dose).min(0.91);
            self.removed+=lifted*(1.-self.removed);
            self.removed=self.removed.min(0.92);
        }
        self.rubber=(self.rubber+w*z.material).min(124.);
        let transport=(z.swept*w).min(0.95);
        self.dirt=(self.dirt+transport*(0.27*z.grit*(1.-self.dirt)-0.34*self.dirt)).clamp(0.,0.77);
        self.excess=(self.excess+w*z.delta).clamp(-18.,59.);
    }
    fn add(&mut self,other:Self,w:f32){
        self.removed+=other.removed*w;
        self.rubber+=other.rubber*w;
        self.dirt+=other.dirt*w;
        self.excess+=other.excess*w;
    }
}
#[derive(Clone,Copy,Default)]
struct Storage {last:u32, layer:TraceLayer}
#[derive(Clone,Copy,Default)]
struct PatchLocation{
    row:f32,col:f32,
}
impl PatchLocation{
    fn from_track(u:f32,y:f32)->Self{
        Self{row:u*N as f32,col:(y+10.)/LANE_STEP}
    }
    fn available(self)->bool{
        self.col>0.&&self.col<(WATER_PITCH-1) as f32
    }
    fn weights(self)->[(usize,f32);4]{
        let r=self.row.floor();let c=self.col.clamp(0.,WATER_PITCH as f32-1.001);
        let j=c as usize;let x=self.row-r;let y=c-j as f32;
        let front=((r as i32 as usize)&(N-1))*WATER_PITCH+j;
        let rear=((r as i32).wrapping_add(1)as usize&(N-1))*WATER_PITCH+j;
        [(front,(1.-x)*(1.-y)),(front+1,(1.-x)*y),(rear,x*(1.-y)),(rear+1,x*y)]
    }
    unsafe fn read(self,film:&mut Option<f32>)->TraceLayer{
        let wet=ATMOSPHERE.moisture;
        if wet<=0.&&(ACTIVE_COUNT==0||!self.available()){return TraceLayer::default()}
        let mut p=TraceLayer::default();
        let (mut depth,mut lost)=(0.,0.);
        for (k,w)in self.weights(){
            let s=TRACK_FIELD[k];
            let water=if wet>0.{DRAINAGE[k]}else{EMPTY_RUNOFF};
            depth+=water.mm*w;
            if s.last>0{
                let v=s.layer.aged(STEPS.saturating_sub(s.last) as f32*DT,wet,water.recharge);
                p.add(v,w);
                lost+=w*water.mm*v.removed;
            }
        }
        // Interpolate the remaining volume, not independent fractions.
        if wet>0.{*film=Some(depth);}
        p.removed=if depth>1e-7{lost/depth}else{0.};
        p
    }
}
#[derive(Clone,Copy,Default)]
struct WheelPass {
    at:PatchLocation,swept:f32,dose:f32,delta:f32,material:f32,grit:f32
}
const EMPTY_LAYER:TraceLayer=TraceLayer{removed:0.,rubber:0.,dirt:0.,excess:0.};
const EMPTY_CELL:Storage=Storage{last:0,layer:EMPTY_LAYER};
const EMPTY_PASS:WheelPass=WheelPass{at:PatchLocation{row:0.,col:0.},swept:0.,dose:0.,delta:0.,material:0.,grit:0.};
static mut TRACK_FIELD:[Storage;CELL_COUNT]=[EMPTY_CELL;CELL_COUNT];
static mut ACTIVE_CELLS:[u32;CELL_COUNT]=[0;CELL_COUNT];
static mut ACTIVE_COUNT:usize=0;
static mut MARKS:[WheelPass;32]=[EMPTY_PASS;32];
static mut MARK_COUNT:usize=0;
// Disturbed water fraction, rubber loading, grit, asphalt temperature.
// Cross-section row, transverse column, unaltered water depth, grip factor.
const TRACE_SIZE:usize=8;
static mut TRACE_DATA:[[[f32;TRACE_SIZE];4];8]=[[[0.;TRACE_SIZE];4];8];
#[no_mangle] pub extern "C" fn trace_stride()->usize{TRACE_SIZE}
#[no_mangle] pub unsafe extern "C" fn trace_data()->*const f32{TRACE_DATA.as_ptr().cast()}
#[no_mangle] pub unsafe extern "C" fn trace_count()->usize{ACTIVE_COUNT}
unsafe fn clear_traces(){
    for n in 0..ACTIVE_COUNT{TRACK_FIELD[ACTIVE_CELLS[n]as usize]=EMPTY_CELL;}
    MARK_COUNT=0;ACTIVE_COUNT=0;
    TRACE_DATA=[[[0.;TRACE_SIZE];4];8];
}

unsafe fn mark_surface(i:usize,j:usize,road:Footprint,fit:Fitment,p:&Contact,
        cs:&CornerState,wet:WetState){
    let sample=road.layer;
    TRACE_DATA[i][j]=[sample.removed,sample.rubber,sample.dirt,ATMOSPHERE.road+sample.excess,
        road.place.row,road.place.col,road.film_depth(ATMOSPHERE.moisture),sample.effect(edge_fade(wet.depth/0.75))];
    let area=1.-road.loose();
    if !road.place.available()||area<0.01||p.fz<25.||MARK_COUNT>=MARKS.len(){return}
    let distance=DT*p.speed.abs().min(140.);
    let load=(p.fz/1660.).clamp(0.,1.);
    let work=cs.dissipated*DT;
    if distance<0.000015&&work<0.001&&cs.thermal.road_w.abs()<0.1{return}
    let inverse_area=N as f32/(LEN*LANE_STEP);
    let swept=(distance*fit.width*load*area*inverse_area).min(1.7);
    let clearing=if wet.depth>0.01{
        (0.53+0.034*wet.tread)*(1.-0.58*wet.float)
    }else{0.};
    // About 2.5 kg of consumable tread per road tyre for the central
    // section. Only a share of the abraded mass remains in the wheel path.
    let abrasion=if fit.race{0.000044}else{0.000023};
    let retained=(0.61-0.39*ATMOSPHERE.moisture)*area;
    let laid=work*abrasion*retained*inverse_area;
    // Signed heat flux includes conduction between tread and road.
    // The opposing side of this exchange has already left the wheel.
    let q=cs.thermal.road_w*DT*area;
    MARKS[MARK_COUNT]=WheelPass{at:road.place,swept,dose:swept*clearing,
        delta:q*inverse_area/HEAT_J_PER_M2_K,material:laid,grit:cs.pickup};
    MARK_COUNT+=1;
}
unsafe fn commit_traces(){
    for n in 0..MARK_COUNT{
        let z=MARKS[n];
        for (k,w) in z.at.weights(){
            if w<=0.000001{continue}
            let slot=&mut TRACK_FIELD[k];
            if slot.last==0 {
                ACTIVE_CELLS[ACTIVE_COUNT]=k as u32;
                ACTIVE_COUNT+=1;
            }else if slot.last!=STEPS{
                slot.layer=slot.layer.aged(STEPS.saturating_sub(slot.last)as f32*DT,ATMOSPHERE.moisture,DRAINAGE[k].recharge);
            }
            slot.layer.integrate(w,z);
            slot.last=STEPS.max(1);
        }
    }
    MARK_COUNT=0;
}
// Browser texture, R water depth (0–4 mm), G rubber coverage,
// B loose dirt, A excess skin temperature (0–32 K). The texture is
// a read-only observation and cannot alter the physical state.
static mut MATERIAL_MAP:[[u8;4];CELL_COUNT]=[[0;4];CELL_COUNT];
static mut FIELD_CURRENT:bool=false;
static mut FILM_CURRENT:bool=false;
unsafe fn invalidate_map(){FIELD_CURRENT=false;FILM_CURRENT=false;}
#[no_mangle] pub unsafe extern "C" fn surface_map()->*const u8{
    if !FILM_CURRENT{water_map();}
    if !FIELD_CURRENT{
        for (k,px)in MATERIAL_MAP.iter_mut().enumerate(){
            *px=[FILM_ROWS[k/WATER_PITCH][k%WATER_PITCH],0,0,0];
        }
        FIELD_CURRENT=true;
    }
    for n in 0..ACTIVE_COUNT{
        let k=ACTIVE_CELLS[n]as usize;
        let cell=TRACK_FIELD[k];
        let v=cell.layer.aged(STEPS.saturating_sub(cell.last)as f32*DT,ATMOSPHERE.moisture,DRAINAGE[k].recharge);
        let f=if ATMOSPHERE.moisture>0.{WATER_COUNTS*DRAINAGE[k].mm}else{0.};
        MATERIAL_MAP[k]=[(f*(1.-v.removed)).round()as u8,(v.density()*255.).round()as u8,
            (v.dirt*255.).round()as u8,(v.excess.max(0.)*7.969).round()as u8];
    }
    MATERIAL_MAP.as_ptr().cast()
}
#[no_mangle] pub unsafe extern "C" fn surface_epoch()->u32{STEPS}
#[cfg(test)]
mod trace_tests {
    use super::*;
    #[test]fn mass_energy_and_wrap(){
        for i in 0..1500{
            let p=PatchLocation::from_track((i as f32-17.)/1480.,(i as f32/71.).sin()*9.8);
            let w=p.weights();
            assert!(w.iter().all(|(k,q)| *k<CELL_COUNT&&*q>=0.));
            assert!((w.iter().map(|x|x.1).sum::<f32>()-1.).abs()<1.0e-6);
            let pass=WheelPass{at:p,swept:0.32,dose:0.21,material:0.028,grit:0.014,delta:0.53};
            let mut all=EMPTY_LAYER;
            for (_,q)in w{
                let mut a=EMPTY_LAYER;
                a.integrate(q,pass);all.add(a,1.);
            }
            assert!((all.rubber-pass.material).abs()<1e-6);
            assert!((all.excess-pass.delta).abs()<1e-6);
            assert!((all.removed-pass.dose).abs()<1e-6);
        }
        assert_eq!(PatchLocation::from_track(0.,0.).weights(),PatchLocation::from_track(1.,0.).weights());
    }
    #[test]fn dewatering_recovery_and_surface_effect(){
        let mut a=EMPTY_LAYER;
        let pass=WheelPass{swept:0.4,dose:0.34,material:0.21,delta:0.056,grit:0.,..Default::default()};
        for _ in 0..80{a.integrate(0.44,pass);}
        let b=a.aged(13.,1.,0.11);
        let d=b.aged(13.,1.,0.11);
        assert!(a.removed<1.&&b.removed<a.removed&&d.removed<b.removed);
        assert!(b.excess<a.excess&&b.rubber>6.);
        assert!(b.effect(0.)>1.&&b.effect(1.)<1.);
        let mut o=b;
        for _ in 0..100{o.integrate(1.,WheelPass{grit:0.92,..pass});}
        assert!(o.dirt>0.24&&o.effect(0.)<1.);
        for _ in 0..100{o.integrate(1.,pass);}
        assert!(o.dirt<0.0001);
    }
}
