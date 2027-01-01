// A stationary, distributed drainage model in the road coordinates.
// Units are m, s, m² and m³/s, with millimetres only at the boundary.
// The geometry is from the cross sections. Neither rainfall nor surface
// roughness nor the location of an inlet is a Zandvoort measurement.
//
// Following the wide-plane Manning law q = h^(5/3) sqrt(S) / n:
// q per unit width = rain intensity times contributing area / flow width.
// A finite-volume split transfers to lower neighbours in decreasing
// elevation order. The lap wraps. Open shoulders are free outfalls.
// Individual sags stand in for an unresolved local inlet or infiltration.
// We do not simulate an underground sewer or the transient rain front.
const MANNING_ASPHALT:f32=0.016;
const FULL_RAIN_MMH:f32=42.;
const LOW_GRADIENT:f32=0.004;
const MAX_CATCHMENT_M:f32=26.;
const MAX_FILM_MM:f32=4.;
const WATER_COUNTS:f32=255./MAX_FILM_MM;
#[no_mangle]pub extern "C" fn water_range_mm()->f32{MAX_FILM_MM}
fn rainfall(wet:f32)->f32{
    let x=wet.clamp(0.,1.);
    FULL_RAIN_MMH*x*x*x.sqrt()
}
fn wide_sheet_mm(rain_mmh:f32,length:f32,slope:f32,n:f32)->f32{
    if rain_mmh<=0.||length<=0.{return 0.;}
    let q=(rain_mmh/3_600_000.)*length;
    1000.*(q*n/slope.max(LOW_GRADIENT).sqrt()).powf(0.6)
}
#[derive(Clone,Copy)]
#[repr(C)]
struct Runoff{
    // Full depth in millimetres, recovery rate s^-1, local gradient,
    // and contributing length before saturation (m).
    mm:f32,recharge:f32,slope:f32,length:f32,
}
const EMPTY_RUNOFF:Runoff=Runoff{mm:0.,recharge:0.,slope:0.,length:0.};
static mut DRAINAGE:[Runoff;CELL_COUNT]=[EMPTY_RUNOFF;CELL_COUNT];
static mut HEIGHT_M:[f32;CELL_COUNT]=[0.;CELL_COUNT];
static mut SORTED:[u32;CELL_COUNT]=[0;CELL_COUNT];
static mut CONTRIBUTION:[f32;CELL_COUNT]=[0.;CELL_COUNT];
static mut RAIN_LOG:[f32;16]=[0.;16];
#[no_mangle]pub unsafe extern "C" fn drainage_grid()->*const f32{DRAINAGE.as_ptr().cast()}
#[no_mangle]pub unsafe extern "C" fn drainage_stats()->*const f32{RAIN_LOG.as_ptr()}
fn flow_cell(k:usize)->(usize,f32){
    let i=k/WATER_PITCH;
    (i,(k%WATER_PITCH) as f32*LANE_STEP-10.)
}
#[derive(Clone,Copy)]
struct Tributary{
    to:[usize;4], flux:[f32;4], span:f32, slope:f32, pond:bool
}
fn downhill(k:usize,z:f32,ds:f32,heights:&[f32],low:usize,high:usize)->Tributary{
    // A face carries the projection of the unit downslope vector on
    // its normal times face width. Use a non-negative one-sided gradient
    // at each face to preserve split flow across a road crown.
    const A:usize=WATER_PITCH;
    let to=[if k<A{k+(N-1)*A}else{k-A},if k>=CELL_COUNT-A{k-(N-1)*A}else{k+A},
            if k>low{k-1}else{k},if k<high{k+1}else{k}];
    let mut d=[0.;4];
    for j in 0..4{
        let stride=if j<2{ds}else{LANE_STEP};
        let h=heights[to[j]];
        d[j]=if h.is_finite(){((z-h)/stride).clamp(0.,0.62)}else{0.};
    }
    // Open edges extrapolate the inward cell's slope. A small outlet
    // slope when flat lets sheet flow leave at the pavement boundary.
    for (edge,opposite,p)in [(low,2,3),(high,3,2)]{
        if k==edge {
            let inward=heights[to[p]];
            if inward.is_finite()&&inward>=z{
                d[opposite]=((inward-z)/LANE_STEP).clamp(LOW_GRADIENT,0.62);
            }
        }
    }
    let slope=d.iter().map(|v|v*v).sum::<f32>().sqrt();
    if slope<1.0e-6{return Tributary{to,flux:[0.;4],slope:0.,span:ds,pond:true}}
    let mut flux=[d[0]*LANE_STEP,d[1]*LANE_STEP,d[2]*ds,d[3]*ds];
    let weight=flux.iter().sum::<f32>();
    for f in &mut flux{*f/=weight;}
    Tributary{to,flux,slope,span:weight/slope,pond:false}
}
unsafe fn bounds(i:usize)->(usize,usize){
    let centre=i*WATER_PITCH+WATER_PITCH/2;
    let width=(ROAD[i][5]/LANE_STEP).round().clamp(1.,(WATER_PITCH/2)as f32) as usize;
    (centre-width,centre+width)
}
// A cell is larger than a tyre. At small differences in pavement
// height, a deep strip can spread across a neighbouring cell. For
// this subgrid correction only transfer excess depth in the direction
// of falling hydraulic head. Do not diffuse water up a bank. Each
// horizontal transfer is equal and opposite and uses old values.
// Units in millimetres. The rate is a numerical smoothing parameter.
fn local_spread(a:f32,b:f32,dz:f32)->f32{
    let diff=a-b;
    let cap=a.max(b);
    if diff.abs()<=0.00001||cap<=0.05||dz.abs()>=cap{return 0.}
    let bias=(diff+dz)*diff.signum();
    let live=1.-dz.abs()/cap;
    diff.signum()*bias.clamp(0.,diff.abs())*live
}
unsafe fn spread_sheet(ds:f32,count:usize)->(f32,f32){
    let mut change=0.;
    let mut net=0f64;
    let along=(LANE_STEP/ds).min(1.);
    for _ in 0..5{
        for p in 0..count{CONTRIBUTION[SORTED[p]as usize]=0.;}
        for p in 0..count{
            let k=SORTED[p] as usize;
            let z=HEIGHT_M[k];let h=DRAINAGE[k].mm;
            for next in [(k+WATER_PITCH)%CELL_COUNT,k+1]{
                if next==k+1&&next%WATER_PITCH==0{continue;}
                if !HEIGHT_M[next].is_finite(){continue}
                let w=if next==k+1{0.207}else{0.207*along};
                let dv=w*local_spread(h,DRAINAGE[next].mm,1000.*(z-HEIGHT_M[next]));
                CONTRIBUTION[k]-=dv;CONTRIBUTION[next]+=dv;
            }
        }
        for p in 0..count{
            let k=SORTED[p]as usize;
            let d=CONTRIBUTION[k];
            if d!=0.{
                let v=&mut DRAINAGE[k];let old=v.mm;
                v.mm=old+d;
                v.recharge=(v.recharge*(old/v.mm.max(0.01))).clamp(0.023*ATMOSPHERE.moisture,0.421);
                change+=d.abs()*0.5;net+=(v.mm-old)as f64;
            }
        }
    }
    let litres=ds*LANE_STEP;
    (change*litres,net as f32*litres)
}
unsafe fn prepare_flow(){
    let wet=ATMOSPHERE.moisture;
    let rain=rainfall(wet);
    let ds=LEN.max(1.)/N as f32;
    let area=ds*LANE_STEP;
    let mut count=0;
    RAIN_LOG=[0.;16];
    DRAINAGE.fill(EMPTY_RUNOFF);
    if rain<=0.||LEN<=0.{return;}
    HEIGHT_M.fill(f32::NEG_INFINITY);
    for i in 0..N{
        let (lo,hi)=bounds(i);
        let section=&ROAD[i];
        if !section[5].is_finite()||section[5]<0.1{continue}
        for k in lo..=hi{
            let (_,y)=flow_cell(k);
            let height=surveyed_surface(i as f32*ds,section,y);
            if !height.is_finite(){continue}
            HEIGHT_M[k]=height;
            CONTRIBUTION[k]=area;
            SORTED[count]=k as u32;
            count+=1;
        }
    }
    SORTED[..count].sort_unstable_by(|a,b|HEIGHT_M[*b as usize].total_cmp(&HEIGHT_M[*a as usize]));
    let (mut drains,mut edges,mut water,mut transit)=(0f64,0f64,0f64,0f64);
    let (mut pits,mut saturated,mut peak)=(0,0,0f32);
    for step in 0..count{
        let k=SORTED[step]as usize;
        let (i,y)=flow_cell(k);
        let (lo,hi)=bounds(i);
        let t=downhill(k,HEIGHT_M[k],ds,&HEIGHT_M,lo,hi);
        let a=CONTRIBUTION[k];
        if t.pond{drains+=a as f64;pits+=1;}
        for j in 0..4{
            let other=t.to[j];
            let rate=t.flux[j]*a;
            if k==other{edges+=rate as f64}
            else if rate>0.{CONTRIBUTION[other]+=rate}
        }
        // Evaluate the sheet at the centre, before adding the last
        // half cell of rain. Full discharge continues to the next cell.
        let length=(a-0.5*area).max(0.)/t.span;
        let reach=length.min(MAX_CATCHMENT_M);
        let u=i as f32/N as f32;
        let mut surface=Footprint::default();
        surface.material_at(u,y,LEN,&ROAD[i],true);
        let texture=surface.aggregate;
        let rough=MANNING_ASPHALT*(1.+0.10*texture);
        let moving=wide_sheet_mm(rain,reach,t.slope,rough);
        let storage=wet*(0.128+0.092*surface.clean+0.196*surface.hollow
                 +if t.pond{0.228}else{0.}-0.037*texture);
        let raw=moving+storage;
        if raw>MAX_FILM_MM{saturated+=1}
        let mm=raw.min(MAX_FILM_MM);
        let velocity=rain/3_600.*reach/moving.max(0.01);
        // Mix rain replenishment with water advected across a disturbed
        // strip. The relaxation is local and has no feedback into runoff.
        let source=rain/3600./mm.max(0.04);
        let recharge=(source+velocity/0.86).clamp(0.023*wet,0.421);
        DRAINAGE[k]=Runoff{mm,recharge,length,slope:t.slope};
        peak=peak.max(raw);
        water+=mm as f64;
        transit+=a as f64;
    }
    let raw_peak=peak;
    let (spread,net)=spread_sheet(ds,count);
    peak=0.;
    for p in 0..count{peak=peak.max(DRAINAGE[SORTED[p]as usize].mm);}
    // Hold the shoulder's boundary value just outside the surveyed
    // racing surface so a tyre does not see a sudden dry edge.
    for i in 0..N{
        let (lo,hi)=bounds(i);
        for k in i*WATER_PITCH..lo{DRAINAGE[k]=DRAINAGE[lo];}
        for k in hi+1..(i+1)*WATER_PITCH{DRAINAGE[k]=DRAINAGE[hi];}
    }
    let total=area as f64*count as f64;
    let m=count.max(1)as f64;
    RAIN_LOG=[rain,count as f32,total as f32,edges as f32,drains as f32,
        (total-edges-drains)as f32,pits as f32,saturated as f32,peak,
        (water/m)as f32,(transit/m)as f32,MAX_FILM_MM,raw_peak,spread,net,ds*LANE_STEP*water as f32];
}
#[cfg(test)]
mod flow_checks{
    use super::*;
    #[test]fn exchange_conserves_and_respects_head(){
        for i in 0..25{
            let a=i as f32*0.16;
            for j in 0..25{
                let b=j as f32*0.16;
                for k in -18..=18{
                    let dz=k as f32*0.25;
                    let transfer=local_spread(a,b,dz);
                    assert!((transfer+local_spread(b,a,-dz)).abs()<1.0e-6);
                    assert!(transfer*(a-b+dz)>=0.);
                    assert!(transfer*(a-b)>=0.);
                    assert!(transfer.abs()<=(a-b).abs()+1.0e-6);
                    assert!(dz.abs()<a.max(b)||transfer==0.);
                }
            }
        }
    }
    #[test]fn manning_units_and_scaling(){
        let annual=wide_sheet_mm(36.,10.,0.01,0.016);
        assert!((annual-1.32578).abs()<0.001,"{}",annual);
        assert_eq!(wide_sheet_mm(0.,50.,0.02,0.016),0.);
        for i in 1..100{
            let k=i as f32/20.;
            assert!((wide_sheet_mm(36.*k,10.,0.01,0.016)/annual-k.powf(0.6)).abs()<1.0e-5);
            assert!((wide_sheet_mm(36.,10./k,0.01,0.016)/annual-k.powf(-0.6)).abs()<1.0e-5);
            assert!((wide_sheet_mm(36.,10.,0.01*k.max(0.4),0.016)/annual-k.max(0.4).powf(-0.3)).abs()<1.0e-5);
        }
    }
    #[test]fn conservative_crown_mirror_and_grid(){
        let mut h=vec![0.;CELL_COUNT];
        let k=2*WATER_PITCH+32;
        let ds=1.074;
        for x in [-0.19f32,-0.024,0.,0.024,0.19]{
            for s in [-0.17f32,-0.043,0.,0.043,0.17]{
                h[k+1]=x*LANE_STEP;h[k-1]=-h[k+1];
                h[k-WATER_PITCH]=-s*ds;h[k+WATER_PITCH]=s*ds;
                let a=downhill(k,0.,ds,&h,k-24,k+24);
                let total=a.flux.iter().sum::<f32>();
                assert!(a.flux.iter().all(|v|*v>=0.));
                for j in 0..4{assert!(a.flux[j]==0.||h[a.to[j]]<0.)}
                if x==0.&&s==0.{assert!(a.pond&&total==0.);continue;}
                assert!((total-1.).abs()<1.0e-6);
                assert!((a.slope-x.hypot(s)).abs()<1.0e-6);
                assert!((a.span*a.slope-(x.abs()*ds+s.abs()*LANE_STEP)).abs()<1.0e-6);
            }
        }
        h[k-1]=-0.01;h[k+1]=-0.01;
        h[k-WATER_PITCH]=0.;h[k+WATER_PITCH]=0.;
        let a=downhill(k,0.,ds,&h,k-24,k+24);
        assert_eq!(a.flux,[0.,0.,0.5,0.5]);
    }
}
