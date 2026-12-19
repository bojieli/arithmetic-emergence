#include <cstdlib>
#include <cstdio>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
using Vec=std::vector<double>;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),amp=atof(argv[3]),width=atof(argv[4]);
 int n=round(160/h),M=n*5,steps=round(82/dt),every=round(.025/dt),length=steps/every+1;
 Vec output(54*length);
 std::atomic<int> next(0); auto task=[&](){ for(int l=next++;l<54;l=next++){
   int m=l/18,j=l/6%3;
   double k=1.5+.5*(l%6),a=m==0?1:.75,b=m==2?.125:0;
   Vec x(M),old(M),lap(M),sq(M),cs(5);
   for(int w=0;w<5;++w){
     cs[w]=cos(2*M_PI*j*w/5);
     for(int i=0;i<n;++i){
        double r=(i-n/2)*h;
        x[w*n+i]=amp*cs[w]*cos(k*r)*exp(-r*r/(2*width*width));
     }
   }
   old=x;
   for(int s=0;s<=steps;s++){
     if(s%every==0){
       double z=0;for(int w=0;w<5;w++)z+=cs[w]*x[w*n+n/2+round(atof(argv[5])/h)];
       output[l*length+s/every]=z*(j==0?.2:.4);
     }
     if(s==steps)break;
     for(int w=0;w<5;w++){
       int d=w*n;
       for(int i=0;i<n;i++){
         int ii=d+i;
         lap[ii]=(x[ii+5-(i>=n-5?n:0)]+x[ii-5+(i<5?n:0)]-2*x[ii])/(25*h*h);
         sq[ii]=x[ii]*(x[ii]+2);
       }
     }
     for(int w=0;w<5;w++){
       int up=((w+1)%5)*n,dn=((w+4)%5)*n,d=w*n;

       for(int i=0;i<n;i++){
         int ii=d+i;
         double F=a*lap[ii]+b*(lap[up+i]+lap[dn+i])-(1+x[ii])*(4*sq[ii]-sq[up+i]-sq[dn+i]-sq[ii-1+(i==0?n:0)]-sq[ii+1-(i==n-1?n:0)])/16;
         old[ii]=2*x[ii]-old[ii]+(s==0?.5:1)*dt*dt*F;
       }
     }
     x.swap(old);
   }
 }
 }; std::vector<std::thread> pool; for(int i=0;i<6;++i)pool.emplace_back(task); for(auto& t:pool)t.join();
 fwrite(output.data(),sizeof(double),output.size(),stdout);
}
