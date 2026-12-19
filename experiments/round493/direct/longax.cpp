#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]);
 int nr=atoi(argv[3]),nz=atoi(argv[4]),count=nr*nz;
 vector<double>x(count*25),v(count*25);
 if(fread(x.data(),8,x.size(),stdin)!=x.size()||fread(v.data(),8,v.size(),stdin)!=v.size())return 3;
 int o[25],p[25],u[25],q[25];
 for(int k=0;k<25;k++){
  int i=k/5,j=k%5;
  o[k]=i*5+(j+i)%5;p[k]=i*5+(j+5-i)%5;u[k]=(k+5)%25;q[k]=(k+20)%25;
 }
 for(int step=0;step<=lround(200/dt);step++){
  if(step%lround(.5/dt)==0)fwrite(x.data(),8,25*nz,stdout);
  for(int i=0;i<nr-2;i++)for(int j=2;j<nz-2;j++){
   int c=(i*nz+j)*25;
   auto y=&x[c];double b[25];
   for(int k=0;k<25;k++)b[k]=y[k]*(2+y[k]);
   for(int k=0;k<25;k++){
    auto a=y+k;
    double grad=(1+*a)*(4*b[k]-b[o[k]]-b[p[k]]-b[u[k]]-b[q[k]])/16;
    double zz=16*(a[25]+a[-25])-30*(*a)-a[50]-a[-50];
    int s=25*nz;
    double rr=i==0?2*(32*a[s]-30*(*a)-2*a[2*s]):
       16*(a[s]+a[-s])-30*(*a)-a[2*s]-a[i==1?0:-2*s]+(8*(a[s]-a[-s])-a[2*s]+a[i==1?0:-2*s])/i;
    v[c+k]+=(step?dt:.5*dt)*((zz+rr)/(12*h*h)-grad);
   }
  }
  for(int k=0;k<count*25;k++)x[k]+=dt*v[k];
 }
}
