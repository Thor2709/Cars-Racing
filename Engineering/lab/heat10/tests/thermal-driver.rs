// Include at the end of engine.rs in a throwaway build. This is a separate
// test instrument, not a new selectable car. Run with the two figure traces.
// Compiling with --cfg previous is supported on the unmodified 09 A solver.
fn main(){
    let file=std::env::args().nth(1).expect("Specify points.csv");
    let txt=std::fs::read_to_string(file).unwrap();
    let point:Vec<[f32;7]>=txt.lines().skip(1).map(|s|{
        let ys:Vec<f32>=s.split(',').map(|x|x.parse().unwrap()).collect();
        std::array::from_fn(|i|ys[i])
    }).collect();
    assert_eq!(point.len(),185);
    let t0=point[0];
    let size=0.205;
    let soil=Footprint::default();
    let r=0.313;
    let fz=4000.;
    let v=60./3.6;
    let theta=8.0_f32.to_radians();
    let speed=v*theta.cos();
    let slide=v*theta.sin();
    let mut args=std::env::args().skip(2);
    let env:f32=args.next().map(|x|x.parse().unwrap()).unwrap_or(25.);
    let bulk:f32=args.next().map(|x|x.parse().unwrap()).unwrap_or(36.);
    let surface:f32=args.next().map(|x|x.parse().unwrap()).unwrap_or(1.13);
    let rolling:f32=args.next().map(|x|x.parse().unwrap()).unwrap_or(0.011);
    let gauge=230.;
    let fill=(gauge+101.325)*293.15/(273.15+bulk)-101.325;
    let fit=Fitment{width:size,sidewall:0.13325,diameter:0.304,cold_kpa:fill,brake_share:0.62,compound:1.,sport:false,race:false,period:false};
    println!("mode,t,light,middle,heavy,core,gas,rim,pressure,effective,mu,work,reference_heat");
    for mode in 0..2{
        let mut s=CornerState::start();
        s.core=bulk;s.rotor=env;s.hot_pad=env;
        let mut tread=(t0[1]+t0[2]+t0[3]+t0[4]+t0[5])*0.2;
        #[cfg(not(previous))]{
            let init=[0.5*(t0[1]+t0[2]),t0[3],0.5*(t0[4]+t0[5]),bulk,bulk,bulk,env,env];
            s.thermal.node=init.map(|x|x as f64);
            s.thermal.load=ThermalState::bands(0.,-t0[6],gauge/(fill+40.));
            tread=s.thermal.tread();
        }
        for tick in 0..=184*120{
            let j=tick/120;
            let t=tick as f32/120.;
            let measured=point[j][6]+(point[(j+1).min(184)][6]-point[j][6])*(t-j as f32);
            let curve=TyreCurve::new(fit,&s,tread,fz,speed,surface,1.,0.);
            let fy=curve.response(0.,theta.tan()*curve.ky/curve.peak_y).1;
            let mu=fy/fz;
            let input=if mode==0{measured}else{mu};
            let slip=input*fz*slide;
            let roll=rolling*fz*speed;
            if tick%120==0{
                #[cfg(previous)]
                let temps=[tread,tread,tread,s.core,s.core,s.core];
                #[cfg(not(previous))]
                let temps=s.thermal.node.map(|v|v as f32);
                println!("{},{},{:.4},{:.4},{:.4},{:.4},{:.4},{:.4},{:.4},{:.4},{:.6},{:.3},{:.3}",mode,j,temps[0],temps[1],temps[2],s.core,temps[4],temps[5],s.kpa(fit),tread,mu,slip,measured*fz*slide);
            }
            #[cfg(previous)]
            s.heat(fit,&mut tread,slip,roll,speed,Conditions{moisture:0.,road:env,air:env},soil,fz);
            #[cfg(not(previous))]{
                let mut out=[0.;HEAT_BAND];
                let h=HeatInput{slip,roll,speed,air_speed:v,gamma:0.,shear:-input,load:fz,radius:r,
                    foot:curve.foot,road:env,air:env,..HeatInput::default()};
                s.heat(fit,&mut tread,h,soil,&mut out);
                assert!(out[10].abs()<0.1,"limit exceeded");
            }
        }
    }
}
