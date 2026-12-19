#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
int main(){
 for(int n:{600,3000,6000}) for(int ppm:{-1000,0,1000}){
  vector<double> a(2*n),b(2*n),z(n);
  double h=.19671567867310397,amp=1e-7,A=84.7944954564049*(1+ppm/1e6);
  for(int j=0;j<2*n;j++){
   int x=j%n;
   z[x]=sin(2*acos(-1.)*x/n);
   b[j]=a[j]=((j/n+x)%2?-A:A)+amp*z[x];
  }
  double gain=0,drift=0;
  for(int t=0;t<12288;t++){
   double u=0,d=0;
   for(int j=0;j<2*n;j++){
    int x=j%n,p=j-x;
    double v=a[j],w=a[(j+n)%(2*n)];
    double f=v*(.2*log(fabs(v))-1);
    for(int step:{1,5}){
     double k=step==1?.25:1.;
     f+=k*((a[p+(x+step)%n]-v)+(a[p+(x+n-step)%n]-v)+4*(w-v));
    }
    b[j]=a[j]+(a[j]-b[j])+h*h*f;
   }
   for(int x=0;x<n;x++){double y=b[x]+b[x+n];u+=y*z[x];d+=y;}
   gain=fmax(gain,fabs(u/n/amp));drift=fmax(drift,fabs(d/2/n));
   a.swap(b);
  }
  printf("%d %d %.15g %.15g\n",n,ppm,gain,drift);fflush(stdout);
 }
}
