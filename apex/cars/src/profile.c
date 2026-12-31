// Render perspective-correct surface correspondences for tracing a reference.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
void visible(const double *projected,const int32_t *faces,int nf,
             int32_t *ix,float *coord,float *depth,int width,int height){
 for(int i=0;i<nf;i++,faces+=3){
  const double *a=projected+3*faces[0];
  const double *b=projected+3*faces[1];
  const double *c=projected+3*faces[2];
  double x=a[0],y=a[1],z=a[2],dx=b[0]-x,dy=b[1]-y,dz=b[2]-z;
  double du=c[0]-x,dv=c[1]-y,dw=c[2]-z,den=dx*dv-dy*du;
  if(fabs(den)<1e-11) continue;
  int x0=fmax(0,ceil(fmin(x,fmin(b[0],c[0])))), x1=fmin(width-1,floor(fmax(x,fmax(b[0],c[0]))));
  int y0=fmax(0,ceil(fmin(y,fmin(b[1],c[1])))), y1=fmin(height-1,floor(fmax(y,fmax(b[1],c[1]))));
  for(int v=y0;v<=y1;v++)for(int u=x0;u<=x1;u++){
   double f=((u-x)*dv-(v-y)*du)/den,g=((v-y)*dx-(u-x)*dy)/den;
   if(f<-.0000001||g<-.0000001||f+g>1.0000001)continue;
   int k=v*width+u;
   double r=z+f*dz+g*dw;
   if(r>depth[k]){
      ix[k]=i;
      coord[2*k]=(float)(b[2]*f/r);
      coord[2*k+1]=(float)(c[2]*g/r);
      depth[k]=r;
   }
  }
 }
}
