// Synthetic virtual tyre rack. Built outside the shipping engine.
// The caller supplies the specification of a public reference family.
// No rights to 3rd-party data files are conveyed by this fixture.
fn main(){
    let mut file=String::from("section,press,load,slipangle,slipratio,X,Y,Kx,Ky,Xcap,Ycap,Lx,Ly,trail,kr\n");
    let cases=[
      // width, aspect, radius, warm pressure, small slip friction XY.
      [0.245,0.40,0.344,230.,1.1739,1.0489],
      [0.255,0.55,0.3943,260.,1.1632,1.0085],
      [0.205,0.65,0.32375,230.,1.,1.],
      [0.185,0.80,0.376,230.,1.09,0.94002],
      [0.265,0.70,0.409,240.,1.1387,1.0141],
    ];
    for (family,[w,a,r,nominal,mx,my])in cases.iter().copied().enumerate(){
        let fit=Fitment{width:w,sidewall:w*a,cold_kpa:nominal-40.,compound:1.,sport:false,race:false,..fitment(14,0)};
        for p in [0.85,1.,1.15]{
            let mut cs=CornerState::start();
            // Set the exact pressure at a common core and skin temperature.
            cs.core=68.;
            cs.inflation=(nominal*p+101.325)*293.15/(273.15+cs.core)-101.325-fit.cold_kpa;
            for n in [1800.,2500.,3250.,4000.,4750.,5500.,6250.,7000.,7750.]{
                let c=TyreCurve::new(fit,&cs,68.,n,60./3.6,my,mx/my,0.);
                for degrees in [0.0_f32,0.25,0.5,1.,2.,3.,4.,5.,7.,9.,11.,13.,16.,20.]{
                    let angle=degrees.to_radians();
                    for k in [0.,0.012,0.028,0.045,0.06,0.08,0.10,0.12,0.15,0.18,0.225,0.26,0.35,0.55,0.8,1.]{
                        let x=k*c.kx/c.peak_x;
                        let y=angle.tan()*c.ky/c.peak_y;
                        let (fx,fy,_)=c.response(x,y);
                        let _=r;
                        let t=TRAIL;
                        file.push_str(&format!("{},{},{},{},{},{},{},{},{},{},{},{},{},{},{}\n",family,p,n,degrees,k,fx,fy,c.kx,c.ky,c.peak_x,c.peak_y,c.len_x,c.len_y,t,fit.radial_rate(c.pressure)));
                    }
                }
            }
        }
    }
    print!("{}",file);
}
