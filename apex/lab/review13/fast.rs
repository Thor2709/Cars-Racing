//! Native inner loops for high-density registration. Same scoring, band,
//! strict (first-minimum) tie-breaking, cyclic seam and output as Python.
use std::slice;
/// # Safety
/// Arrays have the specified lengths, aligned, valid, contiguous, disjoint.
/// cost and offsets are n by m. step[i] is the preceding chord length.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn follow_path(
    cost:*const f64, offset:*const f64, step:*const f64, n:usize, m:usize,
    closed:bool, k:f64, result:*mut i32
) -> bool {
    if n<1||m==0||m>64||n>2_000_000{return false}
    let starts=if closed{m}else{1};
    let unary=unsafe{slice::from_raw_parts(cost,n*m)};
    let x=unsafe{slice::from_raw_parts(offset,n*m)};
    let len=unsafe{slice::from_raw_parts(step,n)};
    let out=unsafe{slice::from_raw_parts_mut(result,n)};
    let mut prev=vec![f64::INFINITY;starts*m];
    let mut next=prev.clone();
    let mut hist=vec![0u8;starts*m*n];
    let mut trans=vec![0.;m*m];
    if closed{for i in 0..m{prev[i*m+i]=unary[i]}}else{prev[..m].copy_from_slice(&unary[..m])}
    for j in 1..n {
        for from in 0..m{
            let src=x[(j-1)*m+from];
            for to in 0..m {
                let u=(x[j*m+to]-src)/len[j];
                trans[to*m+from]=k*((1.+12.*u*u).sqrt()-1.)
            }
        }
        for s in 0..starts {
            let e=&prev[s*m..(s+1)*m];
            for to in 0..m{
                let mut val=f64::INFINITY;
                let mut ix=0;
                for (from,(&loss,&v)) in trans[to*m..(to+1)*m].iter().zip(e).enumerate(){
                    let score=v+loss;
                    if score<val{ix=from;val=score}
                }
                hist[(j*starts+s)*m+to]=ix as u8;
                next[s*m+to]=val+unary[j*m+to];
            }
        }
        std::mem::swap(&mut prev,&mut next);
    }
    let (mut best,mut start,mut end)=(f64::INFINITY,0,0);
    for s in 0..starts{
        for last in 0..m {
            let mut score=prev[s*m+last];
            if closed{
                let u=(x[s]-x[(n-1)*m+last])/len[0];
                score+=k*((1.+12.*u*u).sqrt()-1.);
            }
            if score<best{best=score;start=s;end=last}
        }
    }
    for j in (0..n).rev(){
        out[j]=end as i32;
        end=hist[(j*starts+start)*m+end] as usize;
    }
    best.is_finite()
}

/// # Safety
/// points and tangents are contiguous pairs, lengths n and m. base is
/// a strictly increasing n+1 sequence from zero to m. out has n entries.
/// Each sample must advance by at least one station, including the seam.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn walk_rim(
    a:*const [f64;2],ta:*const [f64;2],n:usize,
    b:*const [f64;2],tb:*const [f64;2],m:usize,
    base:*const i64,phase:i64,half:usize,result:*mut i64
)->bool {
    if n<3||m<n||m>100_000_000||half==0||half>m/2||n.saturating_mul(half)>50_000_000{return false}
    let a=unsafe{slice::from_raw_parts(a,n)};
    let ta=unsafe{slice::from_raw_parts(ta,n)};
    let b=unsafe{slice::from_raw_parts(b,m)};
    let tb=unsafe{slice::from_raw_parts(tb,m)};
    let base=unsafe{slice::from_raw_parts(base,n+1)};
    let out=unsafe{slice::from_raw_parts_mut(result,n)};
    if base[0]!=0||base[n]!=m as i64||phase<0||phase>3*m as i64{return false}
    let width=2*half+1;
    let mut prev=vec![f64::INFINITY;width];prev[half]=0.;
    let mut next=prev.clone();
    let mut back=vec![0u32;n*width];
    let mut penalties=Vec::new();
    let mut old=0;
    let norm=|[x,y]:[f64;2],[p,q]:[f64;2]|((x-p)*(x-p)+(y-q)*(y-q)).sqrt();
    for j in 1..=n{
        let stride=base[j]-base[j-1];
        if stride<1||stride>m as i64{return false}
        if stride!=old {
            old=stride;
            penalties.clear();
            let low=-(stride-1).min((stride as f64*0.78).round_ties_even() as i64);
            let high=1.max((stride as f64*1.3).round_ties_even() as i64);
            for shift in low.max(1-width as i64)..=high.min(width as i64-1){
                let s=(shift as f64/stride as f64).ln_1p();
                penalties.push((shift,2.3*(s*s)));
            }
        }
        let at=(phase+base[j]+m as i64-half as i64) as usize;
        let row=&mut back[(j-1)*width..j*width];
        let i=if j==n{0}else{j};
        for (u,v) in next.iter_mut().enumerate(){
            let mut best=f64::INFINITY;
            for &(shift,c) in &penalties{
                let q=(u as i64-shift) as usize;
                if q<width{
                    let x=prev[q]+c;
                    if x<best{best=x;row[u]=q as u32}
                }
            }
            let l=(at+u)%m;
            let d=norm(a[i],b[l]);let t=norm(ta[i],tb[l]);
            *v=best+((16.+d*d).sqrt()-4.+1.65*(t*t))
        }
        std::mem::swap(&mut prev,&mut next);
    }
    let mut u=half;
    for j in (0..n).rev(){
        u=back[j*width+u] as usize;
        out[j]=phase+base[j]+u as i64-half as i64;
    }
    prev[half].is_finite()&&u==half&&out.windows(2).all(|p|p[0]<p[1])&&out[n-1]<out[0]+m as i64
}

/// # Safety
/// Valid pixel and material buffers. Normals are perspective-correct.
/// The striped preview is for visual checks only. Measurement uses group IDs.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn bands(
    input:*const [f32;6],n:usize,mats:*const [f32;5],count:usize,cos:f32,sin:f32,pixels:*mut [u8;3]
)->bool{
    let frame=unsafe{slice::from_raw_parts(input,n)};
    let mat=unsafe{slice::from_raw_parts(mats,count)};
    let out=unsafe{slice::from_raw_parts_mut(pixels,n)};
    let gamma=|v:f32|(255.*v.sqrt()) as u8;
    if mat.is_empty(){return false}
    let bg=[gamma(mat[0][2]),gamma(mat[0][1]),gamma(mat[0][0])];
    for (&[_,id,x,y,z,occ],col) in frame.iter().zip(out.iter_mut()) {
        if id==0.{*col=bg;continue}
        if id as usize>=count{return false}
        let [r,g,b,rough,metal]=mat[id as usize];
        let norm=(x*x+y*y+z*z).sqrt().max(0.01);
        let (x,y,z)=(x/norm,y/norm,z/norm);
        let f=2.*z*(y*cos+x*sin);
        let v=z.abs();
        let diff=(0.32+0.69*(0.65*v-0.55*y-0.4*x).max(0.)+0.32*(-y).max(0.))*occ;
        let band=|mid:f32,width:f32|{let z=(f-mid)/(width+0.32*rough);(-(z*z)).exp()};
        let reflection=band(-0.55,0.058)*1.2+band(0.14,0.019)*0.62+band(-0.95,0.12)*0.47+band(0.74,0.079)*0.3;
        let t=1.-v;
        let amount=(0.13+0.78*metal+0.82*(t*t)*(t*t))*(1.-0.77*rough);
        let light=|albedo:f32|gamma(albedo*(diff+0.25*reflection)+amount*reflection);
        *col=[light(b),light(g),light(r)]
    }
    true
}
