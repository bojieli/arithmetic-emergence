// Real field values include the unit vacuum. Cell index runs fastest.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
constexpr int M=125;
int main(int argc,char **argv){
 if(argc!=3)return 1;
 int n=atoi(argv[1]),nt=atoi(argv[2]);
 size_t size=n*M;
 const double dt=1./nt,r2=(dt*n/8)*(dt*n/8),f=dt*dt/16;
 std::vector<double> a(size),b(size),d(size);
 for(auto p:{d.data(),a.data(),b.data()})if(fread(p,sizeof(double),size,stdin)!=size)return 2;
 for(int j=0;j<=nt;j++){
   if(j==nt)fwrite(a.data(),sizeof(double),size,stdout);
   for(int q=0;q<M;q++){
     int x=q/5,y=q%5;
     const auto u=a.data()+q*n,r=d.data()+q*n;
     const auto xp=a.data()+((x+1)%25*5+y)*n,xm=a.data()+((x+24)%25*5+y)*n;
     const auto yp=a.data()+(x*5+(y+1)%5)*n,ym=a.data()+(x*5+(y+4)%5)*n;
     auto v=b.data()+q*n;
     auto update=[&](int i,int left,int right){
       double z=u[i];
       double spring=r[i]*(u[right]-z)-r[left]*(z-u[left]);
       double force=z*(4*z*z-xp[i]*xp[i]-xm[i]*xm[i]-yp[i]*yp[i]-ym[i]*ym[i]);
       double diff=r2*spring-f*force,old=v[i];
       if(j==0)v[i]=z+dt*old+.5*diff;
       else if(j==nt)v[i]=(z-old+.5*diff)/dt;
       else v[i]=2*z-old+diff;
     };
     update(0,n-1,1);
     for(int i=1;i<n-1;i++)update(i,i-1,i+1);
     update(n-1,n-2,0);
   }
   std::swap(a,b);
 }
 fwrite(a.data(),sizeof(double),size,stdout);
}
