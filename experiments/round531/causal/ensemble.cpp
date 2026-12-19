#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using V=std::vector<double>;
int main(int argc,char**argv){
 int n=atoi(argv[1]),m=25*n;
 double h=atof(argv[2]),dt=atof(argv[3]),c1=atof(argv[4]),c2=atof(argv[5]),C[5];
 bool linear=atoi(argv[6]); int warm=atoi(argv[7]),record=atoi(argv[8]),stride=lround(1/dt);
 for(int k=0;k<5;k++)C[k]=(1+2*c1*c1*cos(2*M_PI*k/5)+2*c2*c2*cos(4*M_PI*k/5))/5;
 V x(m,1),p(m),s(m),d(m),a(m),basis(100),sample(4*n);
 if(fread(p.data(),8,m,stdin)!=m||fread(basis.data(),8,100,stdin)!=100)return 1;
 auto acc=[&](){
 for(int r=0;r<m;r++){
    s[r]=(-x[(r+50)%m]-x[(r+m-50)%m]+16*(x[(r+25)%m]+x[(r+m-25)%m])-30*x[r])/(12*h*h);
    d[r]=linear?2*(x[r]-1):x[r]*x[r];
 }
 double total=0;
 for(int i=0;i<n;i++)for(int q=0;q<5;q++)for(int z=0;z<5;z++){
   int j=25*i+q*5+z;
   double y=-(linear?1:x[j])*(4*d[j]-d[25*i+(q+1)%5*5+z]-d[25*i+(q+4)%5*5+z]-d[j-z+(z+q)%5]-d[j-z+(z+5-q)%5])/16;
   for(int k=0;k<5;k++)y+=C[(z+5-k)%5]*s[j-z+k];
   a[j]=y;total+=y;
 }
 for(double& v:a)v-=total/m;
 };
 acc();
 for(int t=0;t<stride*(warm+record);t++){
   if(t%stride==0&&t>=warm*stride){
      for(int f=0;f<4;f++)for(int i=0;i<n;i++){
         double v=0;for(int k=0;k<25;k++)v+=basis[f*25+k]*x[i*25+k];sample[f*n+i]=v;
      }
      fwrite(sample.data(),8,4*n,stdout);
   }
   for(int i=0;i<m;i++){p[i]+=.5*dt*a[i];x[i]+=dt*p[i];}
   acc();
   for(int i=0;i<m;i++)p[i]+=.5*dt*a[i];
 }
 fwrite(x.data(),8,m,stdout);fwrite(p.data(),8,m,stdout);
}
