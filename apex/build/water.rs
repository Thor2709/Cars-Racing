// Reduced drainage and tyre-water model. All film depths in mm. These
// are synthetic surfaces. The camera survey and AHN height returns cannot
// identify a water film or the tyre-specific rubber friction loss.
#[derive(Default,Clone,Copy)]
struct WetState {
    depth:f32, grains:f32, tread:f32, float:f32, loss:f32, splash:f32
}
// Film depth mm, macrotexture proxy mm, groove depth mm, contact relief
// fraction, wet grip loss fraction, displacement resistance N,
// track marking fraction and rubber influence respectively.
static mut SURFACE_DATA:[[[f32;8];4];8]=[[[0.;8];4];8];
#[no_mangle]
pub unsafe extern "C" fn surface_data()->*const f32{SURFACE_DATA.as_ptr().cast()}
impl Footprint {
    fn wet(self,fit:Fitment,cs:&CornerState,speed:f32,c:Conditions)->WetState{
        let v=speed.abs().min(106.);
        let offset=if fit.race {6.25} else if fit.sport{7.2}else{8.0};
        let remaining=offset-(offset-1.6)*cs.wear;
        let m=(0.96+0.29*self.aggregate-0.145*self.clean-0.46*self.paint+
            0.103*self.paved+0.113*self.kerb).clamp(0.29,1.64);
        let wet=c.moisture;
        let mut a=WetState{grains:m,tread:remaining,..Default::default()};
        if wet<=0.{return a;}
        let depth=self.film_depth(wet);
        a.depth=depth;
        let film=(depth-0.23*m).max(0.);
        // Onset scale only. This is a progressive loss of load-bearing
        // rubber area. Deep-pool test velocities are inappropriate for
        // the shallow film. Keep a separate squeeze-out term for that.
        let pressure=(cs.kpa(fit)/265.).clamp(0.58,1.54);
        let width=(fit.width/0.225).clamp(0.7,1.64);
        let worn=edge_fade((5.6-remaining)/4.);
        let gate=(1.-0.196*worn-0.029*cs.wear).max(0.65);
        let velocity=22.48*pressure.sqrt()*gate*(1.+0.115*(m-0.96))/
            (1.+0.115*(width-1.));
        let ratio=v/velocity.max(11.);
        let flood=edge_fade((film-1.20)/5.0);
        let float=flood*edge_fade((ratio-0.67)/0.69)*0.96;
        let wetting=(0.24*edge_fade(depth/0.12)+0.76*edge_fade(depth/0.88)).min(1.);
        let stiff=edge_fade((0.615-fit.sidewall/fit.width)/0.221);
        let compound=if fit.race {0.235} else {0.316-0.105*stiff};
        let viscous=(0.095+0.036*width+0.019*worn)*film.min(1.35)*ratio.powi(2)/
            (ratio.powi(2)+0.78);
        let residual=(compound+0.067*self.clean-0.06*(m-0.96)+0.051*worn)*wetting;
        a.float=float;
        a.loss=1.-(1.-(residual+viscous).clamp(0.,0.673))*(1.-float);
        // Water swept out of the footprint. Dynamic pressure times the
        // immersed leading area, reduced by drainage and tyre grooves.
        a.splash=0.5*1000.*v.powi(2)*fit.width*(film*0.001)*
            (0.137+0.113*flood+0.086*worn)*(1.-self.loose()).max(0.);
        a
    }
    fn friction(self,base:f32,race:bool,c:Conditions,state:WetState)->f32{
        let w=c.moisture;
        let plain=(1.-self.loose()-self.paved-self.paint-self.kerb).max(0.);
        let line=if race {0.067}else{0.046};
        let road=(base+line*self.clean+0.016*self.aggregate)*(1.-state.loss);
        let edge=(1.-state.loss)*(1.-w*0.093);
        let result=road*plain+base*0.893*(1.-state.loss)*(1.-0.237*w)*self.paint+
           0.955*base.sqrt()*edge*self.kerb+0.923*base.sqrt()*(1.-state.loss)*self.paved+
           (0.567-0.308*w)*self.grass+(0.491-0.034*w)*self.gravel;
        result.clamp(0.024,1.7)*(1.+self.adjustment)
    }
    #[cfg(test)]
    fn grip(self,base:f32,race:bool,speed:f32,c:Conditions)->f32{
        self.friction(base,race,c,self.wet(fitment(15,0),&CornerState::start(),speed,c))
    }
}
#[cfg(test)]
mod film_tests{
    use super::*;
    #[test]fn deep_water_wear_pressure_and_wet_marking(){
        let f=fitment(15,0);
        let fresh=CornerState::start();
        let cond=Conditions{moisture:1.,..BASE_AIR};
        let refp=Footprint{film_mm:Some(1.),..Default::default()};
        let pool=Footprint{film_mm:Some(7.),..refp};
        let marking=Footprint{paint:1.,..refp};
        let worn=CornerState{wear:0.95,..fresh};
        let soft=CornerState{inflation:-27.,..fresh};
        let test=|p:Footprint,s:&CornerState,v| p.wet(f,s,v,cond);
        assert!(test(refp,&fresh,60.).float==0.);
        assert!(test(pool,&fresh,22.).float<test(pool,&worn,22.).float);
        assert!(test(pool,&fresh,22.).float<test(pool,&soft,22.).float);
        assert!(test(marking,&fresh,22.).loss>test(refp,&fresh,22.).loss);
        for depth in [0.,0.1,0.5,1.,3.,5.,7.,9.]{
            let p=Footprint{film_mm:Some(depth),..refp};
            let mut last=0.;
            for k in 0..=80{
                let value=test(p,&fresh,k as f32);
                assert!(value.loss>=last-1.0e-5&&value.loss<1.&&value.splash>=0.);
                last=value.loss;
            }
        }
    }
}
// Browser visualisation of the exact road-film function. Each row is
// the next lidar cross-section, each column is 312.5 mm across. 0..2 mm
// maps to 0..255. A lookup table is generated on a race setup change,
// without loading a texture or sampling the contact physics in JavaScript.
const WATER_PITCH:usize=65;
static mut FILM_ROWS:[[u8;WATER_PITCH];N]=[[0;WATER_PITCH];N];
impl Footprint{
    // Fraction of the expected rubbered line, aggregate class, drainage
    // and local depressions. All vary continuously along the closed lap.
    fn material_at(&mut self,u:f32,y:f32,len:f32,r:&Section,wet:bool){
        let lane=y-r[11];
        self.clean=(-0.15*lane*lane).exp();
        self.aggregate=patch_noise(u,y/3.1,(len/28.6).round().max(3.)as i32,581);
        if wet {
            self.drain=edge_fade(bank_at(r,y).abs()/0.15);
            self.hollow=patch_noise(u,y/1.51,(len/18.95).round().max(1.)as i32,3927).max(0.);
        }
    }
    fn film_depth(self,wet:f32)->f32{
        self.film_mm.unwrap_or_else(||{
            wet*(0.30+wet*(0.74+0.18*self.clean-0.16*self.aggregate-
                0.28*self.drain+0.36*self.hollow))
        }).clamp(0.,12.)
    }
}
#[no_mangle]pub extern "C" fn water_pitch()->usize{WATER_PITCH}
#[no_mangle]pub unsafe extern "C" fn water_map()->*const u8{
    let wet=ATMOSPHERE.moisture;
    if wet>0.{
        for i in 0..N{
            let u=i as f32/N as f32;
            for j in 0..WATER_PITCH{
                let y=20.*j as f32/(WATER_PITCH-1)as f32-10.;
                let mut p=Footprint::default();
                p.material_at(u,y,LEN,&ROAD[i],true);
                FILM_ROWS[i][j]=(127.5*p.film_depth(wet)).round()as u8;
            }
        }
    }else{
        FILM_ROWS.fill([0;WATER_PITCH]);
    }
    FILM_ROWS.as_ptr().cast()
}
