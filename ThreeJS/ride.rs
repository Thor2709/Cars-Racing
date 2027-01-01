const RIDE_STEPS:usize=5;
// Seven coupled vertical DOFs. Body coordinates are downward heave,
// nose-up pitch, left-side-down roll. Each unsprung displacement is up.
// Linearisation is about the static loaded state with preloaded springs.
// All wheel inputs for one substep are evaluated before changing the body.
#[derive(Clone, Copy, Default)]
struct Running {
    x:f32,y:f32,delta:f32,radius:f32,gamma:f32,
    road:Footprint, rough:f32,
}
#[derive(Clone,Copy,Default)]
struct LinkForce{
    mass:f32, mu:f32, kt:f32, cd:f32, spring:f32,   
    bump:f32, droop:f32, bar:f32, direct:f32, damping_compression:f32,damping_return:f32,
}
fn resilient_stop(over:f32,rate:f32)->f32{
    let u=over.max(0.);
    rate*u*u/(u+0.013)
}
fn shock_force(velocity:f32,coefficient:f32,digression:f32)->f32{
    // Two-slope, continuously differentiable digressive damper. Sign
    // follows compression speed, hence dissipated power is non-negative.
    coefficient*velocity*(0.365+0.635/(1.+velocity.abs()/digression))
}
fn rolling_dof(u:&[f32;4],wb:f32,tracks:[f32;2],s:f32)->(f32,f32,f32){
    let f=0.5*(u[0]+u[1]);let r=0.5*(u[2]+u[3]);
    let roll=((u[0]-u[1])*tracks[0]+(u[2]-u[3])*tracks[1])/
             (tracks[0]*tracks[0]+tracks[1]*tracks[1]);
    (f*s+r*(1.-s),(r-f)/wb,roll)
}
struct RideInput {
    mass:f32,front:f32,cg:f32,g:f32,model:usize, down_f:f32,down_r:f32,drag:f32,
    grade:f32,aero_side:f32,aero_roll:f32,drag_height:f32,
}
fn ride_step(
    data:RideInput, c:&mut State, wheels:&mut [Contact;4],modes:&[CornerState;4],
    log:&mut [[f32;CORNER_SIZE];4],point:&[Running;4],
    hardware:&mut [Cylinder;4],sensors:&mut [[f32;SHOCK_STRIDE];4],mode:usize,air:f32
)->[f32;4]{
    const SUB:usize=RIDE_STEPS;
    const H:f32=DT/SUB as f32;
    let RideInput{mass,front,cg,g,model,down_f,down_r,drag,grade,aero_side,aero_roll,drag_height}=data;
    let dim=DIMS[model];let wb=dim[0];let tracks=[dim[1],dim[2]];
    let spec=factory(model);
    let sport=model<8||model==12||model==13;
    let installation=HARDPOINTS[model];
    let mut links=[LinkForce::default();4];
    let mut xs=[0.;4];let mut ys=[0.;4];
    let mut sprung=mass;
    let mut front_sprung=mass*front;
    let mut rc=0.;
    let mut initial=[0.;4];
    let mut newton=[0.;4];
    let mut iv=[0.;4];
    let mut damp_heat=[0.;4];
    let mut flex_heat=[0.;4];
    let mut power=[0.;4];
    // Tangential force at the contact patches excludes grade. Aerodynamic
    // drag acts above the road and must not pitch the chassis like braking.
    let drag_accel=drag/mass;
    let tyre_ax=clamp(c.ax+grade*9.81+drag_accel,20.);
    let ay=clamp(c.ay,22.);
    let tyre_ay=clamp(ay-aero_side/mass,22.);
    let pitch_axis=installation.pitch_height(tyre_ax,fitment(model,0).brake_share,
             spec.map_or(0.5,|x|x.split),wheels,cg);
    let mut acc_pitch=mass*(cg-pitch_axis)*tyre_ax-
        drag*(cg-drag_height);
    let mut roll_transfer=0.;
    for j in 0..4{
        let f=j<2;
        let share=if f{front}else{1.-front};
        let m=0.5*share*mass;
        let fit=fitment(model,j);
        let axle=upright(model,j);
        let rigid=axle.is_some_and(|a|a.swing==0.);
        let u=(fit.suspension_mass(point[j].radius)+if rigid{9.4}else{0.}).min(0.26*m);
        let kt=fit.radial_rate(modes[j].kpa(fit));
        let ca=if rigid{0.222}else{axle.map_or(if f{0.079}else{0.115},|a|a.roll_axis)};
        let height=ca*(1.-u/m)+point[j].radius*u/m;
        rc+=height*m/mass;
        let side=sign_side(j);
        let direction=if f{1.}else{-1.};
        let longitudinal=-mass*pitch_axis*tyre_ax*direction/(2.*wb);
        let geometric= -mass*share*height*tyre_ay*side/tracks[j/2];
        roll_transfer+=geometric*(-side*tracks[j/2]*0.5);
        let nominal=spec.map_or_else(||[50100.,43000.,48400.,36600.,56400.,41300.,31800.,52800.][model],|v|v.rate(f)*(m-u)/m);
        // Effective ride rate includes the compliant tyre in series.
        let spring=if spec.is_some(){nominal/(1.-nominal/kt).max(0.65)}else{nominal};
        let mut stiff=if f{0.203}else{0.157};
        if matches!(model,9|12|13|16){stiff+=if f{0.012}else{0.035}}
        let critical=2.*(spring*(m-u)).sqrt();
        let damping=|b|spec.map_or(if b{0.355}else{0.528},|car|car.damping(f,b)*(if f{car.freq_f}else{car.freq_r})*std::f32::consts::PI);
        let cz=damping(true);let rz=damping(false);
        
        links[j]=LinkForce{mass:m,mu:u,kt,cd:(0.083*(u*kt).sqrt()).clamp(164.,440.),spring,
            bump:if sport{0.054}else{0.07},droop:if sport{0.078}else{0.099},
            bar:spring*stiff,direct:geometric+longitudinal,
            damping_compression:critical*cz,damping_return:critical*rz};
        if f{front_sprung-=u} sprung-=u;
        initial[j]=wheels[j].road;
        iv[j]=clamp((point[j].rough-initial[j])/DT,3.1);
        log[j][29]=kt;
    }
    let share=front_sprung/sprung;
    for j in 0..4{
        xs[j]=(if j<2 {1.-share}else{-share})*wb;
        ys[j]=sign_side(j)*tracks[j/2]*0.5;
    }
    // Downward loads ahead of the CG generate nose-down moment.
    acc_pitch-=down_f*xs[0]+down_r*xs[2];
    let roll_moment=mass*cg*ay+aero_roll-roll_transfer;
    let pitch_inertia=sprung*(0.430*wb).powi(2);
    let roll_inertia=sprung*((0.373*(tracks[0]*share+tracks[1]*(1.-share))).powi(2)+0.24*(cg-rc).powi(2));
    let (mut heave,mut pitch,mut roll)=rolling_dof(&c.travel,wb,tracks,share);
    let (mut dz,mut dp,mut dr)=rolling_dof(&c.rate,wb,tracks,share);
    for n in 0..SUB{
        // Predict midpoint velocities, then evaluate the whole chassis
        // again from the same initial state. Advance the fluid, controller
        // and heat store exactly once. Road and tyre deflection refer to
        // the same instant on the 120 Hz linearly sampled profile.
        let mut hub=std::array::from_fn::<_,4,_>(|w|wheels[w].dz);
        let mut rate=c.rate;
        let mut down=0.;
        let mut nose=0.;
        let mut side=0.;
        for pass in 0..2{
            let z=std::array::from_fn::<_,4,_>(|w|
                c.travel[w]+wheels[w].z+0.5*H*(rate[w]+hub[w]));
            down=sprung*(g-9.81)+down_f+down_r;
            nose=acc_pitch;
            side=roll_moment;
            for w in 0..4{
                let link=links[w];
                let p=&mut wheels[w];
                let h=initial[w]+(point[w].rough-initial[w])*(n as f32+0.5)/(SUB as f32);
                let rel=rate[w]+hub[w];
                let mut leg=hardware[w];leg.init(air,mode);
                let scale=if model==15{
                    leg.four_c(c.rate[w],p.dz,tyre_ax.hypot(ay),mode)
                }else{1.};
                let shock=leg.stroke(installation,w/2,c.travel[w]+p.z,rel,
                      [link.damping_compression,link.damping_return],if sport{0.25}else{0.17},
                      scale,air,c.v,H);
                let spring=installation.spring_force(w/2,z[w],link.spring);
                let damper=shock.wheel;
                let jounce=resilient_stop(z[w]-link.bump,241000.);
                let rebound=resilient_stop(-z[w]-link.droop,152000.);
                let bar=(z[w]-z[w^1])*link.bar;
                let reaction=spring+bar+damper+jounce-rebound;
                let deflect=h-(p.z+0.5*H*hub[w])+link.mass*9.81/link.kt;
                let contact=if deflect<=0.{0.}else{(link.kt*deflect+link.cd*(iv[w]-hub[w])).max(0.)};
                let wheel_force=contact-link.mass*9.81-link.mu*(g-9.81)-reaction-link.direct;
                down-=reaction;nose+=xs[w]*reaction;side+=ys[w]*reaction;
                let next=clamp(p.dz+H*wheel_force/link.mu,7.);
                if pass==0{
                    hub[w]=0.5*(p.dz+next);
                    continue
                }
                hardware[w]=leg;
                p.z=clamp(p.z+0.5*H*(p.dz+next),0.19);
                p.dz=next;
                newton[w]+=contact/SUB as f32;
                // Actual dashpot force after the unilateral contact limit.
                // Only count the corrected midpoint, not both solver passes.
                if deflect>0.{
                    let rate=iv[w]-hub[w];
                    flex_heat[w]+=((contact-link.kt*deflect)*rate).max(0.)/SUB as f32;
                }
                damp_heat[w]+=shock.dissipation/SUB as f32;
                power[w]+=shock.power/SUB as f32;
                if n+1==SUB{
                    sensors[w]=[z[w],shock.shaft_travel,shock.shaft_velocity,shock.ratio,spring,
                        damper,if model==15{leg.spool}else{-1.},leg.temperature,shock.elastic,damp_heat[w],
                        power[w],pitch_axis/cg.max(0.05)];
                }
            }
            if pass==0{
                let mz=dz+0.5*H*down/sprung;
                let mp=dp+0.5*H*nose/pitch_inertia;
                let mr=dr+0.5*H*side/roll_inertia;
                for w in 0..4{rate[w]=mz-xs[w]*mp-ys[w]*mr;}
            }
        }
        let vz=clamp(dz+H*down/sprung,3.25);
        let vp=clamp(dp+H*nose/pitch_inertia,2.84);
        let vr=clamp(dr+H*side/roll_inertia,3.6);
        heave=clamp(heave+0.5*H*(dz+vz),0.154);
        pitch=clamp(pitch+0.5*H*(dp+vp),0.141);
        roll=clamp(roll+0.5*H*(dr+vr),0.211);
        dz=vz;dp=vp;dr=vr;
        for w in 0..4{
            c.travel[w]=heave-xs[w]*pitch-ys[w]*roll;
            c.rate[w]=dz-xs[w]*dp-ys[w]*dr;
        }
    }
    for w in 0..4{
        wheels[w].fz=newton[w];
        wheels[w].road=point[w].rough;
        wheels[w].sag=c.travel[w]+wheels[w].z;
        log[w][23]=damp_heat[w];
    }
    c.roll=roll;c.pitch=pitch;c.heave=heave;
    flex_heat
}
#[cfg(test)]
mod body_response{
    use super::*;
    #[test]fn damper_is_passive_and_digressive(){
        for i in -120..=120{
            let v=i as f32/40.;
            let w=shock_force(v,2600.,0.20);
            assert!(w*v>=0.&&w.abs()<=2600.*v.abs()+0.01);
        }
        assert!(shock_force(1.,2000.,0.2)<10.*shock_force(0.1,2000.,0.2));
    }
    #[test]fn static_load_and_transfer(){
        for id in 0..FLEET{
            let mut st=State::default();
            let mut wheels=[Contact::default();4];
            let modes=[CornerState::start();4];
            let mut log=[[0.;CORNER_SIZE];4];
            let mut hardware=[Cylinder::default();4];
            let mut sensors=[[0.;SHOCK_STRIDE];4];
            let mut wheelpath=[Running::default();4];
            for w in 0..4{wheelpath[w].radius=DIMS[id][3+w]}
            let f=factory(id).map_or(0.5, |c|c.balance);
            let m=vehicle_mass(id);
            let cg=factory(id).map_or(0.48,|c|c.h_cg);
            let input=||RideInput{mass:m,front:f,cg,g:9.81,model:id,down_f:0.,down_r:0.,drag:0.,grade:0.,aero_side:0.,aero_roll:0.,drag_height:0.44};
            for n in 0..660{
                if n==0{wheelpath[0].rough=0.032;}
                if n==9{wheelpath[0].rough=0.;}
                ride_step(input(),&mut st,&mut wheels,&modes,&mut log,&wheelpath,&mut hardware,&mut sensors,1,20.);
                assert!(wheels.iter().all(|q|q.fz.is_finite()&&q.fz>=0.));
            }
            assert!(st.heave.abs()<0.0001&&st.roll.abs()<0.0001&&st.pitch.abs()<0.0001);
            let total=||wheels.iter().map(|q|q.fz).sum::<f32>();
            assert!((total()-m*9.81).abs()<2.);
            st.ax= -6.;st.ay=4.;
            for _ in 0..720{ride_step(input(),&mut st,&mut wheels,&modes,&mut log,&wheelpath,&mut hardware,&mut sensors,1,20.);}
            let error=wheels[0].fz+wheels[1].fz-m*(9.81*f+6.*cg/DIMS[id][0]);
            let roll=(wheels[0].fz-wheels[1].fz)*DIMS[id][1]*0.5+
                     (wheels[2].fz-wheels[3].fz)*DIMS[id][2]*0.5;
            assert!(error.abs()<3.,"{} front load residual {}",id,error);
            assert!((roll-m*4.*cg).abs()<3.);
            assert!(st.roll>0.&&st.pitch<0.);
        }
    }
}
