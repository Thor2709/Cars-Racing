//! Radius-limited ambient visibility for the painted body, running gear and trim.
//! Compute before glTF packing. All distances here are metres. Pure Rust, no GPU required.
use std::ops::{Add,Sub,Mul,Index};
use std::{slice,thread};
use std::f32::consts::TAU;

#[repr(C)]
#[derive(Clone, Copy, Debug,Default)]
struct V(f32,f32,f32);
impl V {
    #[inline(always)]
    fn dot(self,q:Self)->f32{ self.0*q.0+self.1*q.1+self.2*q.2 }
    fn length(self)->f32{self.dot(self).sqrt()}
    #[inline(always)]
    fn cross(self,q:Self)->Self{ V(self.1*q.2-self.2*q.1,self.2*q.0-self.0*q.2,self.0*q.1-self.1*q.0) }
    fn normalized(self)->Self{self*(1./self.length().max(1e-20))}
    fn lo(self,q:Self)->Self{V(self.0.min(q.0),self.1.min(q.1),self.2.min(q.2))}
    fn hi(self,q:Self)->Self{V(self.0.max(q.0),self.1.max(q.1),self.2.max(q.2))}
    fn reciprocal(self)->Self{V(1./self.0,1./self.1,1./self.2)}
}
impl Add for V{type Output=V;fn add(self,o:V)->V{V(self.0+o.0,self.1+o.1,self.2+o.2)}}
impl Sub for V{type Output=V;fn sub(self,o:V)->V{V(self.0-o.0,self.1-o.1,self.2-o.2)}}
impl Mul<f32> for V{type Output=V;fn mul(self,k:f32)->V{V(self.0*k,self.1*k,self.2*k)}}
impl Mul<V> for V{type Output=V;fn mul(self,k:V)->V{V(self.0*k.0,self.1*k.1,self.2*k.2)}}
impl Index<usize> for V{type Output=f32;fn index(&self,k:usize)->&f32{match k{0=>&self.0,1=>&self.1,_=>&self.2}}}
#[derive(Clone,Copy)]
struct Bounds{lo:V,hi:V}
impl Default for Bounds{fn default()->Self{Self{lo:V(1e15,1e15,1e15),hi:V(-1e15,-1e15,-1e15)}}}
impl Bounds{
    fn point(&mut self,v:V){self.lo=self.lo.lo(v);self.hi=self.hi.hi(v);}
    fn grow(&mut self,o:Self){self.lo=self.lo.lo(o.lo);self.hi=self.hi.hi(o.hi);}
    fn area(self)->f32{
        let q=self.hi-self.lo;
        q.0*q.1+q.1*q.2+q.2*q.0
    }
    #[inline(always)]
    fn hit(&self,p:V,iv:V,end:f32)->bool{
        let a=(self.lo-p)*iv;
        let b=(self.hi-p)*iv;
        let m=a.lo(b);
        let n=a.hi(b);
        m.0.max(m.1).max(m.2).max(0.) <= n.0.min(n.1).min(n.2).min(end)
    }
}
#[derive(Clone,Copy)]
struct Triangle{a:V,e:V,f:V,normal:V}
impl Triangle{
    fn init(a:V,b:V,c:V)->Self{
        let e=b-a;let f=c-a;
        Self{a,e,f,normal:e.cross(f)}
    }
    fn bounds(&self)->Bounds{
        let a=self.a;let b=a+self.e;let c=a+self.f;
        Bounds{lo:a.lo(b).lo(c),hi:a.hi(b).hi(c)}
    }
    fn centre(&self)->V{self.a+(self.e+self.f)*(1./3.)}
    #[inline(always)]
    fn occludes(&self,p:V,d:V,r:f32)->bool{
        let dist=self.a-p;
        let k=self.normal.dot(d);
        let t=dist.dot(self.normal)/k;
        if !(t>0.00021 && t<r){return false}
        let v=dist.cross(d);
        let x=v.dot(self.f)/k;
        let y=-v.dot(self.e)/k;
        x>=0.&&y>=0.&&x+y<=1.
    }
}
#[derive(Default,Clone,Copy)]
struct Node{b:Bounds,lo:u32,hi:u32,axis:u16,leaf:bool}
struct Scene{tri:Vec<Triangle>,nodes:Vec<Node>}
const BINS:usize=10;
impl Scene{
    fn branch(&mut self,s:usize,end:usize)->usize{
      let mut bounds=Bounds::default();
      let mut group=Bounds::default();
      for t in &self.tri[s..end]{bounds.grow(t.bounds());group.point(t.centre())}
      let id=self.nodes.len();
      self.nodes.push(Node{b:bounds,lo:s as u32,hi:end as u32,axis:0,leaf:true});
      if end-s<=5{return id}
      let mut best=f32::MAX;
      let mut axis=3;let mut cutoff=0.;
      for k in 0..3{
       let l=group.lo[k];let width=group.hi[k]-l;
       if width<0.00001{continue}
       let mult=BINS as f32/width;
       let mut ar=[Bounds::default();BINS];
       let mut count=[0usize;BINS];
       for t in &self.tri[s..end]{
          let k1=(((t.centre()[k]-l)*mult) as usize).min(BINS-1);
          count[k1]+=1;ar[k1].grow(t.bounds());
       }
       let mut right=[0f32;BINS];
       let mut box0=Bounds::default();let mut a=0;
       for j in (1..BINS).rev(){
          a+=count[j];box0.grow(ar[j]);right[j]=a as f32*box0.area();
       }
       a=0;box0=Bounds::default();
       for j in 0..BINS-1{
          a+=count[j];box0.grow(ar[j]);
          let cost=a as f32*box0.area()+right[j+1];
          if cost<best{best=cost;axis=k;cutoff=l+(j+1)as f32/mult;}
       }
      }
      if axis>2{return id}
      let mut mid=s;
      for j in s..end{
       if self.tri[j].centre()[axis]<cutoff{self.tri.swap(mid,j);mid+=1}
      }
      if mid==s||mid==end {mid=(s+end)>>1}
      let lo=self.branch(s,mid);
      let hi=self.branch(mid,end);
      self.nodes[id]=Node{b:bounds,lo:lo as u32,hi:hi as u32,axis:axis as u16,leaf:false};
      id
    }
    fn trace(&self,p:V,d:V,r:f32)->bool{
        let mut stack=[0u32;80];
        let mut it=1;
        let inv=d.reciprocal();
        while it>0{
            it-=1;
            let n=&self.nodes[stack[it] as usize];
            if !n.b.hit(p,inv,r){continue}
            if n.leaf{
                for face in &self.tri[n.lo as usize..n.hi as usize]{
                    if face.occludes(p,d,r){return true}
                }
            }else{
                if inv[n.axis as usize]>=0.{
                    stack[it]=n.hi;stack[it+1]=n.lo;
                }else{
                    stack[it]=n.lo;stack[it+1]=n.hi;
                }
                it+=2;
            }
        }
        false
    }
    fn solve(&self,pts:&[V],normals:&[V],samples:&[(V,f32)],output:&mut[f32]){
        let up=V(0.,1.,0.);let east=V(1.,0.,0.);
        for ((p,n),dst) in pts.iter().zip(normals).zip(output.iter_mut()){
            let v=n.normalized();
            let u=if v.1.abs()<0.85{up.cross(v)}else{east.cross(v)}.normalized();
            let w=v.cross(u);
            // Some two-sided lathed parts in the source face into the shell.
            // Take the more exposed hemisphere. A fully unblocked side is final.
            let mut blocked=samples.len();
            for sign in [1.,-1.]{
                if blocked==0{break}
                let source=*p+v*(0.00268*sign);
                let mut dark=0;
                for &(q,reach) in samples{
                   let dir=u*q.0+w*q.1+v*(q.2*sign);
                   if self.trace(source,dir,reach){
                       dark+=1;
                       if dark>=blocked{break}
                   }
                }
                blocked=blocked.min(dark);
            }
            *dst=1.-(blocked as f32)/(samples.len() as f32);
        }
    }
}
/// Caller passes contiguous float32 positions and normals, and uint32 triangle indices.
/// All arrays live for the duration of the call and output has room for n float32 values.
#[no_mangle]
pub unsafe extern "C" fn visibility(data:*const f32,normals:*const f32,n:usize,faces:*const u32,
                   nf:usize,num:usize,threads:usize,result:*mut f32){
    let vs=slice::from_raw_parts(data as *const V,n);
    let fs=slice::from_raw_parts(faces as *const [u32;3],nf);
    let ns=slice::from_raw_parts(normals as *const V,n);
    let out=slice::from_raw_parts_mut(result,n);
    let tri=fs.iter().map(|x|Triangle::init(vs[x[0] as usize],vs[x[1]as usize],vs[x[2]as usize]))
      .filter(|t|t.normal.dot(t.normal)>1e-22).collect::<Vec<_>>();
    let mut scene=Scene{tri,nodes:Vec::with_capacity(nf)};
    scene.branch(0,scene.tri.len());
    // Interleaved low discrepancy distances integrate the falloff without separate
    // queries for tiny recesses and larger occluders. Cosine-weighted hemisphere.
    let samples=(0..num).map(|i|{
        let t=(i as f32+0.33)*TAU*0.61803399;
        let f=(i as f32+0.5)/(num as f32);
        let reach=0.015+0.417*((i as f32+0.217)*0.403071).fract().powf(1.7);
        (V(f.sqrt()*t.cos(),f.sqrt()*t.sin(),(1.-f).sqrt()),reach)
    }).collect::<Vec<_>>();
    let size=n.div_ceil(threads.clamp(1,16));
    thread::scope(|scope|{
        for ((p,q),res) in vs.chunks(size).zip(ns.chunks(size)).zip(out.chunks_mut(size)){
            let s=&scene;let seq=&samples;
            scope.spawn(move||s.solve(p,q,seq,res));
        }
    });
}
#[cfg(test)]
mod check {
 use super::*;
 #[test] fn single_triangle(){
     let a=V(0.,0.,2.);
     let tri=Triangle::init(a,a+V(1.,0.,0.),a+V(0.,1.,0.));
     let dir=V(0.,0.,1.);
     assert!(tri.occludes(V(0.3,0.4,0.),dir,3.));
     assert!(!tri.occludes(V(0.7,0.5,0.),dir,3.));
     assert!(!tri.occludes(V(0.4,0.5,0.),dir,1.));
     assert!(tri.occludes(V(0.3,0.3,4.),dir*(-1.),3.));
 }
}

