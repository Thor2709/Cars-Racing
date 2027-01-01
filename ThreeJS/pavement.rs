// Road plane, kerb, paint, apron, grass and gravel are sampled by the
// footprint. AHN/PDOK control the larger shape. The remaining short-wave
// roughness is a synthetic, deterministic spectrum, not measured laser texture.
#[derive(Clone, Copy, Default)]
struct Footprint {
    place:PatchLocation, layer:TraceLayer,
    height: f32,
    film_mm: Option<f32>,
    drain:f32,hollow:f32,
    rough: f32,
    kerb: f32,
    paint: f32,
    paved: f32,
    grass: f32,
    gravel: f32,
    clean: f32,
    aggregate:f32,
    adjustment:f32,
}
fn cell_hash(i:i32,j:i32)->f32 {
    let mut n=(i as u32).wrapping_mul(0x2c1b3c6d)^(j as u32).wrapping_mul(0x297a2d39);
    n=(n^(n>>15)).wrapping_mul(0x2c1b3c6d);
    n=(n^(n>>12)).wrapping_mul(0x297a2d39);
    ((n^(n>>15))>>8) as f32*(2./16777216.)-1.
}
// The first coordinate wraps at the start/finish join. Adjacent tyres see
// correlated broad undulations and less correlated short-wave roughness.
fn patch_noise(u:f32,y:f32,n:i32,seed:i32)->f32 {
    let s=u*n as f32;
    let i=s.floor() as i32;let j=y.floor() as i32;
    let x=edge_fade(s-i as f32);
    let b=edge_fade(y-j as f32);
    let f=|p:i32|{
        let k=p.rem_euclid(n)+seed;
        let m=cell_hash(k,j); m+(cell_hash(k,j+1)-m)*b
    };
    let q=f(i);q+(f(i+1)-q)*x
}
fn texture(u:f32,y:f32,len:f32,speed:f32,loose:f32,kerb:f32)->f32{
    let spacing=speed.abs()*DT;
    let scale=(len/4256.51).clamp(0.12,10.);
    let band=|wave:f32,across:f32,n:i32,seed:i32|{
        // Suppress unresolved wavelengths above the wheel sample rate.
        let ratio=spacing/wave;
        let h=(1.-edge_fade((ratio-0.15)/0.42))/(1.+0.14*ratio*ratio);
        if h<=0.{0.}else{h*patch_noise(u,y/across,(n as f32*scale).round()as i32,seed)}
    };
    let swell=band(7.8,4.2,546,912);
    let small=band(2.61,1.25,1631,1011);
    let close=band(0.88,0.53,4837,4773);
    let fine=band(0.31,0.24,13731,9251);
    let t=0.00066*swell+0.00032*small+0.000125*close+0.000043*fine;
    t+loose*(0.007*small+0.008*close+0.005*fine)+kerb*(0.0011*small+0.0022*close)
}
impl Footprint {
    fn loose(self)->f32{self.grass+self.gravel}
    fn material(self)->u8 {
        if self.gravel>0.45{2}else if self.grass>0.45{1}else if self.kerb>0.35{3}else{0}
    }
    fn resistance(self,crr:f32,pressure:f32,velocity:f32,water:f32)->f32{
        let v=velocity.abs().min(99.);
        let c=crr*pressure.clamp(0.6,1.6).powf(-0.46);
        (c*(1.+0.09*self.paved+0.18*self.kerb+0.14*water)+self.grass*0.061+
            self.gravel*(0.196+0.0057*v.min(50.))).min(0.59)
    }
}
unsafe fn scan_patch(st:f32,y:f32,r:&Section,fit:Fitment,angle:f32,v:f32)->Footprint{
    // Five footprint strips near material boundaries. Interior asphalt
    // takes the uniform fast path. Longitudinal envelope follows each kerb.
    if let Some(test)=PAD{
        let mut sample=test.sample(r,y,fit.width);
        patch_transition(st,&mut sample,SURFACE_STEP);
        return sample;
    }
    let len=LEN.max(1.);
    let s=st.rem_euclid(len);let u=s/len;
    let mut p=Footprint::default();
    let base=ground_at(s,r,y);
    p.height=base;
    p.material_at(u,y,len,r,false);
    p.place=PatchLocation::from_track(u,y);
    p.layer=p.place.read(&mut p.film_mm);
    let (sin,cos)=angle.sin_cos();
    let wy=(fit.width*0.465*cos.abs()+0.078*sin.abs()).max(0.054);
    if y.abs()>r[5]-0.19-wy {
        let mut mean=0.;
        let mut maximum=f32::NEG_INFINITY;
        for n in -2i32..=2{
            let weight=[0.115,0.235,0.30,0.235,0.115][(n+2)as usize];
            let x=y+wy*0.465*n as f32;
            let (kerb,off,z)=shoulder(s,r,x);
            if kerb{p.kerb+=weight}
            else if off{match pavement(s,x){
                1=>p.grass+=weight,
                2=>p.gravel+=weight,
                _=>p.paved+=weight
            }}
            else if (x.abs()-r[5]).abs()<0.078{p.paint+=weight}
            let h=ground_at(s,r,x)+z;
            mean+=weight*h;maximum=maximum.max(h)
        }
        // A pneumatic tyre can ride a narrow edge higher than the mean.
        let rise=(maximum-mean-0.014).max(0.);
        p.height=mean+0.27*rise;
        if p.kerb>0. ||p.loose()>0.{
            let mut extra=0.;
            for sign in [-1.,1.]{
                let sx=(s+sign*0.082*cos).rem_euclid(len);
                let x=y+sign*0.082*sin;
                let section=road_at(sx);
                extra+=ground_at(sx,&section,x)+shoulder(sx,&section,x).2;
            }
            let centre=base+shoulder(s,r,y).2;
            p.height+=0.18*(extra-2.*centre).clamp(-0.058,0.058);
        }
    }
    let ink=paint_area(s,y,len,wy,v*DT*cos);
    let unmarked=(1.-p.loose()-p.paved-p.kerb-p.paint).max(0.);
    p.paint+=unmarked*ink;
    p.rough=texture(u,y,len,v,p.loose(),p.kerb);
    p
}
#[cfg(test)]
mod surface_verification{
    use super::*;
    #[test]
    fn continuous_periodic_pavement(){
        for w in [-2.,0.,2.]{
            for speed in [0.,10.,30.,68.,90.]{
                let s=|u|texture(u,w,4256.51,speed,0.,0.);
                assert!((s(1.)-s(0.)).abs()<1e-6);
                let mut square=0.;
                for q in 0..3000{let value=s(q as f32/3000.);square+=value*value;assert!(value.abs()<0.0014)}
                assert!(square>0.000003);
            }
        }
    }
    #[test]
    fn finite_dry_wet_and_mixed_material_grip(){
        let mut p=Footprint::default();
        let mut last=2.;
        for k in 0..=40{
            p.grass=k as f32/40.;
            let dry=p.grip(1.1,false,30.,BASE_AIR);
            let wet=p.grip(1.1,false,30.,Conditions{moisture:1.,..BASE_AIR});
            assert!(wet>0.2&&wet<dry&&dry<last);
            last=dry
        }
    }
}

// Match the footprints of the start stripe, control line, sensors,
// DRS lines, release lane and grid boxes to the markings in roads.js.
// Convolve each narrow stripe with the contact length AND distance
// travelled in this tick. A 60 m/s tyre cannot skip an 82 mm stripe.
fn paint_area(s:f32,x:f32,len:f32,half_width:f32,travel:f32)->f32{
    let y=if s>=0.5*len{s-len}else{s};
    let half=0.081f32.max(0.5*travel.abs());
    let at=y+0.5*travel;
    let span=|u:f32,width:f32,patch:f32|{
        ((width.min(u+patch)-(-width).max(u-patch))/(2.*patch)).clamp(0.,1.)
    };
    let mut amount=0f32;
    for (p,w) in [(0.,0.103),(-FINISH_GAP,0.375),(166.6,0.043),(1425.3,0.041),
             (2877.3-len,0.041),(2570.-len,0.109),(3560.8-len,0.109)]{
        if (at-p).abs()<half+w{amount=amount.max(span(at-p,w,half))}
    }
    if (-322.0..0.8).contains(&at){
        let row=((-at+1.47)/8.).floor().clamp(0.,39.)as i32;
        let side=if row&1==0{-1.}else{1.};
        let px=x+0.325-side*2.915;
        let py=at+2.53+8.*row as f32;
        let lateral=|u,w|span(u,w,half_width);
        let cross=lateral(px,1.39)*span(py,0.057,half);
        let wing=lateral(px.abs()-1.334,0.052)*span(py+1.126,1.158,half);
        let gold=lateral(px+side*1.871,1.691)*span(py+0.361,0.049,half);
        amount=amount.max(cross.max(wing).max(gold));
    }
    if x>0. && ((-275.0..-202.0).contains(&at)||(369.0..439.0).contains(&at)) {
        let loc=(at+270.).rem_euclid(3.33)-1.665;
        let on=span(loc,0.849,half);
        let dev=if at<0.{x-1.34-0.0942*(at+272.3)}else{x-6.34+0.031*(at-367.)};
        amount=amount.max(on*span(dev,if at<0.{0.085}else{0.078},half_width));
    }
    amount
}
#[cfg(test)]
mod paint_sampling{
    use super::*;
    #[test] fn integrated_crossing_area(){
        let len=4256.513;
        for size in [0.024f32,0.212,0.32,0.5,0.768]{
            for phase in [0.,0.079,0.33,0.72,0.93]{
                let mut sum=0.;
                for k in -32..32{
                    let s=1425.3+size*(k as f32+phase);
                    sum+=paint_area(s,0.,len,0.11,size)*size;
                }
                assert!((sum-0.082).abs()<0.004,"{} {}",sum,size);
            }
        }
    }
}
