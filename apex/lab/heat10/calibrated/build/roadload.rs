// Neutral road load. A, B, C are the EPA target coefficients in lbf,
// lbf/mph and lbf/mph². Do not confuse these with dynamometer settings.
// "Equivalent weight" is a test class, not an update to vehicle mass.
// Only the non-aero residual is assigned to the rolling contact patches.
// Tyres, bearings and driveline losses are not separately identifiable
// from a coast-down polynomial. See docs/Dynamics07.md for limitations.
#[derive(Clone, Copy)]
struct RoadLoad {weight_lb:f32, a:f32,b:f32,c:f32}
const MPH:f32=0.44704;
const LBF:f32=4.4482216;
const REF_DENSITY:f32=98210./(287.05*293.15);
const MAX_COAST:f32=115./3.6;
fn load_reference(id:usize)->Option<RoadLoad>{
    let [weight_lb,a,b,c]=match id{
        // Early 4.3 L V8 Vantage 380 hp M6, MY06. US calibration proxy.
        12=>[3750.,44.510,0.00080,0.021000],
        // Vantage A8, repeated record in MY25 and MY26.
        13=>[4250.,52.07,0.2623,0.0224],
        // V70 R AWD 2.5 T 300 L5, MY04.
        15=>[4250.,55.720,0.40950,0.015910],
        _=>return None
    };
    Some(RoadLoad{weight_lb,a,b,c})
}
impl RoadLoad{
    fn residual(self,v:f32,area:f32)->f32{
        let m=v/MPH;
        (self.a+m*(self.b+m*self.c))*LBF - 0.5*REF_DENSITY*area*v*v
    }
    fn rolling(self,speed:f32,area:f32,fallback:f32)->f32{
        let v=speed.abs();
        let weight=self.weight_lb*0.45359237*9.81;
        // Coast-down fits only constrain the normal speed range. Transition
        // into the independent high-speed tyre model without extending the
        // polynomial to a negative rolling resistance or counting drag twice.
        let edge=(v-MAX_COAST).max(0.);
        let taper=1.-edge_fade(edge/23.);
        let scaled=if v<=MAX_COAST{v}else{MAX_COAST+edge/(1.+edge*0.32)};
        let low=self.residual(scaled,area)/weight;
        fallback+(low.clamp(0.0075,0.0295)-fallback)*taper
    }
}
fn rolling_drag(model:usize,v:f32)->f32{
    let car=factory(model);
    let cr=car.map_or(0.0154,|c|c.roll);
    let base=cr*(1.+0.000117*v.abs().min(99.).powi(2));
    if let (Some(refit),Some(car))=(load_reference(model),car){
        refit.rolling(v,car.cd_area,base)
    }else{base}
}
// Expose the independent rolling estimate for dynamometer validation.
// API speed in m/s, axle load in N, SI output [N].
#[no_mangle]
pub extern "C" fn rolling_neutral(id:usize,v:f32,load:f32)->f32{
    if id>=FLEET||!v.is_finite()||!load.is_finite(){return 0.}
    rolling_drag(id,v)*load.max(0.)
}
#[cfg(test)]
mod resist_checks{
    use super::*;
    #[test]
    fn neutral_estimate_and_continuation(){
        for id in 0..FLEET{
            let mut prev=rolling_drag(id,0.);
            for n in 1..1150 {
                let v=n as f32/10.;
                let c=rolling_drag(id,v);
                assert!(c>=0.007&&c<=0.044);
                assert_eq!(c,rolling_drag(id,-v));
                assert!((c-prev).abs()<0.000064);
                prev=c;
            }
            if let Some(spec)=load_reference(id){
                let car=factory(id).unwrap();
                for n in [15.,30.,45.,60.,75.,90.,105.,115.]{
                    let f=rolling_neutral(id,n/3.6,spec.weight_lb*0.45359237*9.81);
                    let residual=spec.residual(n/3.6,car.cd_area);
                    assert!((f-residual).abs()<0.002);
                }
            }
        }
    }
}
