// Exercise the production ride_step on four independently driven posts.
// Synthetic smooth inputs are specified at the contact patches. This
// isolates the vertical dynamics from speed and steering controllers.
fn main(){
    let sine=|x:f32|(x*std::f32::consts::TAU).sin();
    let mut out=String::new();
    use std::fmt::Write;
    writeln!(&mut out,"id,mode,test,hz,peak,avg,load_cv,lo_ratio,hi_ratio,stroke,roll,pitch,joules,oil,storage,max_spool,min_spool,balance,active,returned,loss,anti,settle").unwrap();
    for id in 0..FLEET{
        let f=factory(id).map_or(0.5, |c|c.balance);
        let m=vehicle_mass(id);
        let cg=factory(id).map_or(0.48,|c|c.h_cg);
        let dim=DIMS[id];
        let input=||RideInput{mass:m,front:f,cg,g:9.81,model:id,down_f:0.,down_r:0.,drag:0.,grade:0.,aero_side:0.,aero_roll:0.,drag_height:0.44};
        for mode in 0..=2{
            if mode!=1&&id!=15{continue}
            for run in 0..29{
                let mut st=State::default();
                st.v=20.;
                let mut wheels=[Contact::default();4];
                let modes=[CornerState::start();4];
                let mut log=[[0.;CORNER_SIZE];4];
                let mut point=[Running::default();4];
                let mut leg=[Cylinder::default();4];
                let mut reading=[[0.;12];4];
                for j in 0..4{point[j].radius=dim[3+j]}
                let freq=if run>=4{[0.50,0.75,1.,1.25,1.5,1.75,2.,2.25,2.5,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,14.,15.,16.,18.,20.][run-4]}else{0.};
                let mut peak=0f32;
                let (mut sq,mut force,mut work,mut q,mut ret)=(0f64,0f64,0f64,0f64,0f64);
                let (mut stroke,mut roll,mut pitch,mut low,mut high,mut storage,mut off)=(0f32,0f32,0f32,2f32,0f32,0f32,0);
                let (mut min_spool,mut max_spool,mut oil,mut guess)=(1f32,-1f32,0f32,0f32);
                let (mut temp,mut heat)=(0f32,0f64);
                let (mut response,mut prev,mut settling)=(0usize,0f32,0f32);
                let ticks=if run>=4{1440}else if run==3{3600}else{720};
                let mut last_force=0.;
                for i in 0..ticks{
                    let t=(i+1)as f32*DT;
                    let pulse=|t:f32,width:f32|if t>0.&&t<width{sine(t*0.5/width).powi(2)}else{0.};
                    st.ax=if run==1&&t>0.50&&t<=3.50{-7.5}else{0.};
                    st.ay=if run==2{7.2*sine((t-0.25).clamp(0.,4.)*0.5)}else{0.};
                    for j in 0..4{
                        let dt=if j<2{t}else{t-dim[0]/20.};
                        point[j].rough=match run{
                            0=>if j%2==0{0.032*pulse(dt-0.45,0.100)}else{0.},
                            1|2=>0.,
                            3=>{
                                let ph=0.041*(j%2)as f32;
                                0.005*sine(1.37*dt)+0.003*sine(5.37*dt+ph)
                                  +0.002*sine(8.35*dt-2.*ph)+0.0015*sine(12.1*dt+ph)
                                  +0.0012*sine(17.7*dt+2.3*ph)
                            },
                            _=>0.002*sine(freq*t)
                        };
                    }
                    ride_step(input(),&mut st,&mut wheels,&modes,&mut log,&point,&mut leg,&mut reading,mode,20.);
                    let mean=0.25*st.rate.iter().sum::<f32>();
                    let acc=(mean-prev)/DT;prev=mean;
                    let u=reading[0];
                    assert!(u.iter().all(|v|v.is_finite())&&log[0][23]>=0.);
                    let p=wheels[0];
                    let num=p.fz/(m*9.81*f*0.5);
                    if num<0.001{off+=1}
                    work+=u[10]as f64*DT as f64;
                    q+=u[9]as f64*DT as f64;
                    ret+=(-u[10]).max(0.)as f64*DT as f64;
                    heat+=log[0][23]as f64*DT as f64;
                    storage=storage.max(u[8]);temp=u[7];oil=oil.max(temp);
                    if i>=if run>=4{480}else{0}{
                        low=low.min(num);high=high.max(num);
                        response+=1;
                        peak=peak.max(acc.abs());sq+=acc.powi(2)as f64;
                        force+=(num-1.).powi(2)as f64;
                        stroke=stroke.max(p.sag.abs());
                        pitch=pitch.max(st.pitch.abs().to_degrees());
                        roll=roll.max(st.roll.abs().to_degrees());
                        last_force=p.fz;
                        min_spool=min_spool.min(u[6]);max_spool=max_spool.max(u[6]);
                        guess=guess.max(u[11]);
                        if run==0&&t>0.55&&(num-1.).abs()>0.02{settling=t-0.55;}
                    }
                    if (run==0&&t>0.38&&t<1.82)||(run==1&&t>0.30&&t<2.75)||(run==2&&i%4==0)||
                            (run==3&&i%30==0)||(run>=4&&((freq-2.).abs()<0.001||(freq-10.).abs()<0.001)&&t>11.0){
                        println!("@,{},{},{},{},{:.6},{:.6},{:.6},{:.6},{:.5},{:.6},{:.6},{:.5},{:.6},{:.7},{:.7},{:.7},{:.6},{:.6},{:.6},{:.6}",id,mode,run,freq,t,
                            point[0].rough,st.heave,acc,p.fz,p.sag,st.roll.to_degrees(),st.pitch.to_degrees(),u[2],u[5],u[6],u[7],u[8],u[9],u[10],u[11]);
                    }
                }
                let residual=(work-q-reading[0][8]as f64).abs();
                assert!(residual<0.015+work.abs()*0.00002,"damper balance {} {} {} {} {}",id,mode,run,residual,work);
                assert!(last_force.is_finite()&&temp.is_finite()&&high<4.);
                if id==15{cycle_test(&leg[0],ticks);}
                writeln!(&mut out,"{},{},{},{},{:.6},{:.6},{:.6},{:.6},{:.6},{:.6},{:.6},{:.6},{:.5},{:.6},{:.6},{:.6},{:.6},{:.7},{},{:.6},{:.5},{:.6},{:.5}",
                  id,mode,run,freq,peak,(sq/response as f64).sqrt(),(force/response as f64).sqrt(),low,high,1000.*stroke,
                  roll,pitch,heat,oil,storage,max_spool,min_spool,residual,off,ret,q,guess,settling).unwrap();
            }
        }
    }
    print!("{}",out);
}
fn cycle_test(x:&Cylinder,n:i32){assert_eq!(x.pulses,n as u32*500/120);assert_eq!(x.body_samples,n as u32*100/120);}
