// Steady state, no camber, centered shifts, nominal warm pressure.
// Compiled alongside the engine by tests/rig.py. No game test API.
fn main(){
    let mut output=String::from("set,N,axis,argument,fx,fy,muX,muY,Kx,Ky,Lx,Ly,FzStiff\n");
    for set in 0..3 {
        let [width,sidewall,pressure]=match set{
            0=>[0.245,0.098,230.],
            1=>[0.255,0.14025,260.],
            _=>[0.205,0.13325,230.]
        };
        let fit=Fitment{width,sidewall,cold_kpa:pressure-40.,compound:1.,sport:false,race:false,..fitment(14,0)};
        let mut state=CornerState::start();
        state.core=(pressure+101.325)*293.15/(fit.cold_kpa+101.325)-273.15;
        let temp=(68.-0.16*state.core)/0.84;
        let (mux,muy)=match set{0=>(1.1739,1.0489),1=>(1.1632,1.0085),_=>(1.,1.)};
        for load in [2000.,3000.,4000.,5000.,6000.,6752.] {
            let c=TyreCurve::new(fit,&state,temp,load,60./3.6,muy,mux/muy,0.);
            for axis in 0..=3{
                for i in 0..=100{
                    let arg=match axis {0=>i as f32*0.01,1=>i as f32*0.005,_=>i as f32*0.003};
                    let sx=if axis==1{0.}else{arg};
                    let sy=match axis{0=>0.,1=>arg.tan(),2=>0.05241,_=>0.14054};
                    let (fx,fy,_)=c.response(sx*c.kx/c.peak_x,sy*c.ky/c.peak_y);
                    output.push_str(&format!("{},{},{},{},{},{},{},{},{},{},{},{},{}\n",set,load,axis,arg,fx,fy,c.peak_x/load,c.peak_y/load,c.kx,c.ky,c.len_x,c.len_y,fit.radial_rate(pressure)));
                }
            }
        }
    }
    print!("{}",output)
}
