#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using V=std::vector<double>;
int n,m;
double h,C[5],dt;
int main(int argc,char**argv){
 n=atoi(argv[1]);m=n*25;h=256./n;dt=atof(argv[2]);
 double c1=atof(argv[3]),c2=atof(argv[4]);
 for(int k=0;k<5;k++)C[k]=(1+2*c1*c1*cos(2*M_PI*k/5)+2*c2*c2*cos(4*M_PI*k/5))/5;
 int stride=lround(1/dt), warm=lround(atof(argv[5])/dt);
 V x(3*m),p(3*m),a(3*m),s(3*m),d(3*m),basis(50);
 std::fill(x.begin(),x.begin()+m,1);
 if(fread(p.data(),8,3*m,stdin)!=3*m||fread(basis.data(),8,50,stdin)!=50)return 1;
 int columns[]={1,2,3,4,6,8,10};
 V shape(n*7);
 for(int j=0;j<7;j++)for(int i=0;i<n;i++)shape[j*n+i]=cos(2*M_PI*columns[j]*i/n)*2/n;
 int nf=1;
 auto acc=[&](){
 for(int f=0;f<nf;f++)for(int i=0;i<n;i++)for(int k=0;k<25;k++){
   int r=i*25+k, o=f*m;
   s[r+o]=(-x[(r+50)%m+o]-x[(r+m-50)%m+o]+16*(x[(r+25)%m+o]+x[(r+m-25)%m+o])-30*x[r+o])/(12*h*h);
   d[r+o]=x[r+o]*x[r]*(f?2.:1.);
 }
 for(int i=0;i<n;i++) for(int q=0;q<5;q++)for(int z=0;z<5;z++){
    int j=25*i+q*5+z,l=25*i+(q+1)%5*5+z,r=25*i+(q+4)%5*5+z,b=j-z+(z+q)%5,u=j-z+(z+5-q)%5;
    double g=0;
    for(int f=0;f<nf;f++){
      int o=f*m;double v=(4*d[j+o]-d[l+o]-d[r+o]-d[b+o]-d[u+o])/16;
      if(f==0)g=v;
      double y=-v*x[j]-(f?g*x[j+o]:0);
      for(int k=0;k<5;k++)y+=C[(z+5-k)%5]*s[j-z+k+o];
      a[j+o]=y;
    }
 }
 for(int f=0;f<nf;f++){
   double total=0;for(int j=f*m;j<(f+1)*m;j++)total+=a[j];
   for(int j=f*m;j<(f+1)*m;j++)a[j]-=total/m;
 }};
 auto step=[&](){
 for(int j=0;j<nf*m;j++){p[j]+=.5*dt*a[j];x[j]+=dt*p[j];}
 acc();for(int j=0;j<nf*m;j++)p[j]+=.5*dt*a[j];
 };
 auto save=[&](){fwrite(x.data(),8,m,stdout);fwrite(p.data(),8,m,stdout);};
 save();acc();
 for(int t=0;t<warm;t++){step();if((t+1)%(20*stride)==0)save();}
 if(argc>6)return 0;
 nf=3;acc();
 for(int t=0;t<=200*stride;t++){
   if(t%stride==0){
      double v[14]={};
      for(int f=1;f<3;f++)for(int i=0;i<n;i++){
         double val=0; for(int k=0;k<25;k++)val+=basis[(f-1)*25+k]*x[f*m+i*25+k];
         for(int j=0;j<7;j++)v[(f-1)*7+j]+=val*shape[j*n+i];
      }
      fwrite(v,8,14,stdout);
   }
   if(t==200*stride)break;
   step();
 }
 save();
}
