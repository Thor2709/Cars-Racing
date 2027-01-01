// Uniform and split-friction test surfaces for the public regression suite.
// The caller supplies the synthetic road sections through track(). The
// same tyre, wheel, brake, steering and body integrator always runs. There
// is no steering correction or lateral recentering here or in bench.cjs.
// reset() always returns to the surveyed circuit for the next race.
#[derive(Clone,Copy)]
struct TestPad{ film:Option<f32>,left:f32, right:f32, boundary:f32, line:f32 }
static mut PAD:Option<TestPad>=None;
#[no_mangle]
pub unsafe extern "C" fn test_surface(left:f32,right:f32,boundary:f32,line:f32){
    SURFACE_STEP=None;
    PAD=if left.is_finite()&&right.is_finite()&&boundary.is_finite()&&line.is_finite(){
        Some(TestPad{film:None,left:left.clamp(0.1,1.2),right:right.clamp(0.1,1.2),boundary,line:line.clamp(0.,1.)})
    }else{None};
}
impl TestPad{
    fn sample(self,r:&Section,y:f32,width:f32)->Footprint{
        let share=((y-self.boundary)/width.max(0.04)+0.5).clamp(0.,1.);
        Footprint{film_mm:self.film,height:surface(r,y),clean:self.line,adjustment:self.left+(self.right-self.left)*share-1.,..Footprint::default()}
    }
}
#[cfg(test)]
mod samples_check{
    use super::*;
    #[test]fn split_patch_continuous(){
        let pad=TestPad{film:None,left:0.28,right:1.,boundary:0.,line:0.};
        let mut r=[0.;13];r[5]=7.;
        for w in [0.145,0.255,0.365]{
            for (q,f)in [(-0.7,0.28),(-0.25,0.46),(0.,0.64),(0.25,0.82),(0.7,1.)]{
                let p=pad.sample(&r,w*q,w);
                assert!((p.adjustment+1.-f).abs()<1.0e-6);
            }
        }
    }
}
#[no_mangle]
pub unsafe extern "C" fn test_film(depth:f32,wear:f32){
    if let Some(mut pad)=PAD {
       if depth.is_finite()&&wear.is_finite(){
           pad.film=if depth<0.{None}else{Some(depth.clamp(0.,12.))};
           PAD=Some(pad);
           for s in &mut CORNER[0]{
               let percent=wear.clamp(0.,1.);
               s.wear=percent;
               s.test_wear=percent;
           }
       }
    }
}
// Step between two surfaces on the laboratory straight. The caller
// locates one boundary in metres. Each footprint crosses it at its own
// wheel station. The controller receives no location or friction data.
static mut SURFACE_STEP:Option<[f32;3]>=None;
#[no_mangle]pub unsafe extern "C" fn test_transition(station:f32,post:f32,width:f32)->u32{
    if PAD.is_none()||!station.is_finite()||!post.is_finite()||!width.is_finite(){return 0}
    SURFACE_STEP=Some([station,post.clamp(0.1,1.2),width.clamp(0.02,6.)]);
    1
}
fn patch_transition(st:f32,p:&mut Footprint,change:Option<[f32;3]>){
    if let Some([line,after,length])=change{
        let mix=((st-line)/length+0.5).clamp(0.,1.);
        p.adjustment+=mix*(after-1.-p.adjustment);
    }
}
#[cfg(test)]mod test_surface_step{
    use super::*;
    #[test]fn ends_and_centre(){
        for (x,g)in [(99.6,1.),(100.,0.6),(100.4,0.2)]{
            let mut p=Footprint::default();
            patch_transition(x,&mut p,Some([100.,0.2,0.16]));
            assert!((1.+p.adjustment-g).abs()<0.00001);
        }
    }
}
