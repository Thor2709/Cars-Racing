#include <math.h>
void scan(const double* q,int n,float* depth,int w,int h){
 for(int i=0;i<n;i++,q+=9){
  double x=q[0],y=q[1],z=q[2],dx=q[3]-x,dy=q[4]-y,dz=q[5]-z,ex=q[6]-x,ey=q[7]-y,ez=q[8]-z,k=dx*ey-dy*ex;
  if(fabs(k)<1e-10) continue;
  int p0=fmax(0,fmin(x,fmin(q[3],q[6]))),p1=fmin(w-1,fmax(x,fmax(q[3],q[6])));
  int r0=fmax(0,fmin(y,fmin(q[4],q[7]))),r1=fmin(h-1,fmax(y,fmax(q[4],q[7])));
  for(int j=r0;j<=r1;j++)for(int b=p0;b<=p1;b++){
   double s=((b-x)*ey-(j-y)*ex)/k,t=((j-y)*dx-(b-x)*dy)/k;
   if(s>=-1e-7 && t>=-1e-7 && s+t<=1.0000001){
    float a=z+s*dz+t*ez;int ind=j*w+b;
    if(a>depth[ind])depth[ind]=a;
   }
  }
 }
}
