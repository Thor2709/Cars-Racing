//! Tiny depth rasterizer for the inspection bench. The authoring GLBs have
//! metre coordinates, one material per primitive and translation-only nodes.
//! The camera is fixed for the entire comparison. No outline is fitted here.
use std::slice;
#[derive(Copy,Clone)]
struct Vertex {
    x:f32, y:f32, z:f32, attr:[f32;4],
}
/// # Safety
/// Caller owns separate, contiguous arrays for the duration of the call.
/// Vertices are rows [x,y,z,nx,ny,nz,occlusion] in camera space, indices
/// are triangles. Output is height × width × [z,group,nx,ny,nz,occlusion].
#[unsafe(no_mangle)]
pub unsafe extern "C" fn project(data:*const [f32;7], count:usize, faces:*const [u32;3], num:usize,
    camera:*const [f32;4], group:u32, width:usize, height:usize, output:*mut [f32;6]) -> bool {
    unsafe { project_window(data,count,faces,num,camera,group,width,height,output,0,0) }
}

/// Project the same pixel centres into a smaller output tile. Never
/// re-centre or round the camera when a local part is requested.
/// # Safety
/// Same contracts as project. The output only covers the selected tile.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn project_window(data:*const [f32;7], count:usize, faces:*const [u32;3], num:usize,
    camera:*const [f32;4], group:u32, width:usize, height:usize, output:*mut [f32;6],
    x0:usize,y0:usize) -> bool {
    let [cx,cy,scale,inv_d]=unsafe{*camera};
    let mut v=Vec::with_capacity(count);
    for &[x,y,z,nx,ny,nz,occ] in unsafe{slice::from_raw_parts(data,count)} {
        let w=1.-inv_d*z;
        if w<0.01 || !w.is_finite() {return false}
        let f=scale/w;
        v.push(Vertex{x:cx+x*f,y:cy+y*f,z:z/w,attr:[nx/w,ny/w,nz/w,occ/w]});
    }
    let frame=unsafe{slice::from_raw_parts_mut(output,width*height)};
    for &[i,j,k] in unsafe{slice::from_raw_parts(faces,num)} {
        if i.max(j).max(k) as usize>=count {return false}
        let (a,b,c)=(v[i as usize],v[j as usize],v[k as usize]);
        let (dx,dy)=(b.x-a.x,b.y-a.y);
        let (ex,ey)=(c.x-a.x,c.y-a.y);
        let det=dx*ey-dy*ex;
        if det.abs()<1e-7 {continue}
        let l=a.x.min(b.x).min(c.x).floor() as usize;
        let r=(a.x.max(b.x).max(c.x).ceil() as usize).min(width+x0);
        let l=l.max(x0);
        if l>=r{continue}
        let top=a.y.min(b.y).min(c.y).floor() as usize;
        let end=(a.y.max(b.y).max(c.y).ceil() as usize).min(height+y0);
        let top=top.max(y0);
        if top>=end{continue}
        let inv=1./det;
        for row in top..end {
            let y=(row as f32+0.5)-a.y;
            for col in l..r {
                let x=(col as f32+0.5)-a.x;
                let s=(ey*x-ex*y)*inv;
                let t=(dx*y-dy*x)*inv;
                let u=1.-s-t;
                if s.min(t).min(u)< -0.00001 {continue}
                let z=u*a.z+s*b.z+t*c.z;
                let p=&mut frame[(row-y0)*width+(col-x0)];
                if z<=p[0]{continue}
                p[0]=z;
                p[1]=group as f32;
                let norm=1./(1.+z*inv_d);
                for d in 0..4{
                    p[d+2]=(u*a.attr[d]+s*b.attr[d]+t*c.attr[d])*norm;
                }
            }
        }
    }
    true
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn depth_and_order() {
        let mut frame=[[-100.;6];16];
        let mut data=[[0.;7],[0.;7],[0.;7]];
        data[1][0]=4.; data[2][1]=4.;
        let view=[0.,0.,1.,0.];
        for (group,z,face) in [(1,1.,[0,1,2]),(2,0.,[1,0,2]),(3,2.,[2,0,1])] {
            for v in &mut data {v[2]=z;v[6]=1.;}
            assert!(unsafe{project(data.as_ptr(),3,&face,1,&view,group,4,4,frame.as_mut_ptr())});
            assert_eq!(frame[0][1],if group==2{1.}else{group as f32});
            assert_eq!(frame[0][5],1.);
            assert_eq!(frame[15][0],-100.);
        }
    }
}
