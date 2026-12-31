#include <algorithm>
#include <cmath>
#include <cstdint>
extern "C" void render(const double *xy,const int*faces,int n,int W,int H,unsigned char *out){
 for(int i=0;i<n;i++){
 auto a=xy+2*faces[3*i],b=xy+2*faces[3*i+1],c=xy+2*faces[3*i+2];
 int y0=std::max(0,(int)ceil(std::min({a[1],b[1],c[1]}))),y1=std::min(H-1,(int)floor(std::max({a[1],b[1],c[1]})));
 double x=b[0]-a[0],y=b[1]-a[1],u=c[0]-a[0],v=c[1]-a[1],det=x*v-y*u;
 if(fabs(det)<1e-10)continue;
 int x0=std::max(0,(int)ceil(std::min({a[0],b[0],c[0]}))),x1=std::min(W-1,(int)floor(std::max({a[0],b[0],c[0]})));
 for(int j=y0;j<=y1;j++){
 for(int k=x0;k<=x1;k++){
 double s=((k-a[0])*v-(j-a[1])*u)/det,t=(-y*(k-a[0])+x*(j-a[1]))/det;
 if(s>=0&&t>=0&&s+t<=1)out[j*W+k]=1;
 }}}
}
