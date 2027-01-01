// Read-only coupling from 120 Hz vehicles to the stereo renderer.
// The control frame lives in engine memory until it is copied to the
// isolated worklet. No allocations, file reads or writes to the physics.
const CONTROL_WIDTH:usize=112;
static mut ACOUSTIC_FRAME:[f32;CONTROL_WIDTH]=[0.;CONTROL_WIDTH];
#[allow(dead_code)]
mod voices {
    include!("motor_spec.rs");
    pub(crate) fn limits(slot:usize)->(f32,f32,bool){
        let a=ENGINES[slot];
        (a.idle,a.red,a.boost>0.)
    }
}
fn engine_controls(k:usize,s:State,d:Drive,p:Shaft)->[f32;5]{
    let (idle,red,charged)=voices::limits(k);
    let mut pedal=d.pedal.clamp(0.,1.);
    let rpm=if k<FILM_COUNT{s.rev*red}else{p.rpm}.max(idle);
    let cut=if k<FILM_COUNT{
        if d.shift>0.||rpm>=red*1.03{0.}else{1.}
    }else if p.rpm==0.{1.}else{
        // The converter carries torque through an upshift. Distinguish
        // that partial intervention from a hard ignition cut.
        let retained=if d.shift>0.{p.engaged}else{1.};
        let at_limit=((rpm-red+70.)/100.).clamp(0.,1.);
        retained.min(1.-at_limit).min(1.-p.limiter)
    };
    if s.finish>0.{pedal=0.}
    let boost=if !charged{0.}else if k<FILM_COUNT{
        let fraction=((rpm-idle)/(0.43*red-idle)).clamp(0.,1.);
        (pedal*fraction+0.26*d.flow).clamp(0.,1.)
    }else{p.boost.clamp(0.,1.)};
    [k as f32,rpm,pedal,boost,cut]
}
fn io_corner(h:Contact,log:[f32;CORNER_SIZE],layer:[f32;8],temperature:f32)->[f32;8]{
    // log 16/17 are wheel-frame longitudinal and lateral speed in m/s.
    // log 2 already debits the recoverable deformation energy once.
    let loaded=h.fz>1.;
    let slip=if loaded{log[16].hypot(log[17])}else{0.};
    let loss=if loaded{log[2].max(0.)}else{0.};
    let wet=(layer[0]/1.2).clamp(0.,1.);
    let loose=(log[19]+log[20]+0.4*log[18]).clamp(0.,1.);
    [slip,loss,h.fz.max(0.),h.use_grip,log[8],temperature,wet,loose]
}
fn relative_pose(listener:State,rival:State,length:f32)->[f32;3]{
    // Local tangent approximation for near-field sources. Ignore tracks
    // separated by another corner even when close in the ground plane.
    let mut ds=rival.s-listener.s;
    if length>10.{ds-=(ds/length).round()*length;}
    let dy=rival.lane-listener.lane;
    let distance=(ds*ds+dy*dy+2.4*2.4).sqrt();
    let velocity=|s:State|{let (sn,co)=s.heading.sin_cos();(s.v*co-s.side*sn,s.v*sn+s.side*co)};
    let (u,v)=velocity(listener);let (x,y)=velocity(rival);
    let radial=((x-u)*ds+(y-v)*dy)/distance;
    let (sn,co)=listener.heading.sin_cos();
    [(dy*co-ds*sn)/distance,distance,radial.clamp(-105.,105.)]
}
#[no_mangle]pub unsafe extern "C" fn sound_frame(selected:usize)->*const f32{
    let f=&mut ACOUSTIC_FRAME;
    let me=CARS[0];
    f[..5].copy_from_slice(&engine_controls(grid_id(selected,0),me,DRIVE[0],SHAFT[0]));
    f[5]=273.15+ATMOSPHERE.air;
    f[6]=101325.; // coastal sea-level assumption
    f[7]=me.v.hypot(me.side);
    for w in 0..4{
        let i=12+8*w;
        f[i..i+8].copy_from_slice(&io_corner(PATCH[0][w],CORNER_LOG[0][w],SURFACE_DATA[0][w],DRIVE[0].surface[w]));
    }
    for i in 1..8{
        let n=48+8*(i-1);
        let v=engine_controls(grid_id(selected,i),CARS[i],DRIVE[i],SHAFT[i]);
        let [pan,dist,radial]=relative_pose(me,CARS[i],LEN);
        f[n..n+8].copy_from_slice(&[v[0],v[1],v[2],v[4],pan,if CARS[i].finish>0.{1000.}else{dist},radial,v[3]]);
    }
    f.as_ptr()
}

#[cfg(test)]
mod coupling_test{
    use super::*;
    #[test]fn tyre_input_is_local_mechanical_work(){
        let mut p=Contact::default();p.fz=3000.;p.use_grip=0.81;
        let mut log=[0.;CORNER_SIZE];log[2]=2701.;log[16]=-3.;log[17]=4.;log[8]=0.11;log[20]=0.3;
        let mut surface=[0.;8];surface[0]=0.6;
        assert_eq!(io_corner(p,log,surface,80.),[5.,2701.,3000.,0.81,0.11,80.,0.5,0.3]);
        p.fz=0.; assert_eq!(io_corner(p,log,surface,80.)[..3],[0.,0.,0.]);
    }
    #[test]fn seam_has_no_false_doppler(){
        let a=State{s:4256.,lane:2.,v:20.,..Default::default()};
        let b=State{s:3.,lane:2.,v:17.,..Default::default()};
        let p=relative_pose(a,b,4259.);
        assert!(p[0]==0. && (p[1]-6.462).abs()<0.01 && p[2]< -2.7);
        assert_eq!(relative_pose(a,State{v:20.,..b},4259.)[2],0.);
    }
    #[test]fn charged_and_naturally_aspirated(){
        let mut sh=Shaft::default();sh.rpm=4000.;sh.boost=0.7;
        let mut d=Drive::fresh();d.pedal=0.9;
        let c=State::default();
        assert_eq!(engine_controls(15,c,d,sh),[15.,4000.,0.9,0.7,1.]);
        assert_eq!(engine_controls(16,c,d,sh)[3],0.);
        sh.engaged=0.39;d.shift=0.04;
        assert_eq!(engine_controls(15,c,d,sh)[4],0.39);
        assert_eq!(engine_controls(0,c,d,sh)[4],0.);
    }
}
