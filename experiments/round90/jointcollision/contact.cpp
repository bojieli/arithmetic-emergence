#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
double nonlinear(double s,double v){
 // Cubic and higher terms only. Linear and quadratic vanish after the paired neutral sum.
 double x=-v/s;
 if(abs(x)>.025)abort();
 double h=0;
 for(int n=12;n>=3;n--)h=h*x+1./(n*(n-1));
 return .2*s*h*x*x*x;
}
int main(int argc,char**argv){
 int L=atoi(argv[1]),q=atoi(argv[2]),M=atoi(argv[4]),p=atoi(argv[5]),P=5*L;
 double e=atof(argv[3]),K=.20890894205034952;
 vector<double>S(4*M*P),out(25*P),c(P);
 if(fread(S.data(),sizeof(double),S.size(),stdin)!=S.size())return 1;
 for(int i=0;i<P;i++)c[i]=cos(2*acos(-1.)*i/P);
 int d[5]={10,6,2,-2,-6},r[4]={-5,-1,1,5};
 for(int a=0;a<5;a++)for(int b=0;b<5;b++){
  for(int j=0;j<4;j++){
   int u=r[j],v=d[b]-u;
   if(abs(v)!=1&&abs(v)!=5)continue;
   double E=.04*e*(abs(u)==1?K:1),F=.04*e*(abs(v)==1?K:1);
   for(int w=0;w<P;w++){
    double pos[5],neg[5];
    for(int z=0;z<5;z++){
     int t=4*w+L*(z-q*a*u+500);
     double B=F*c[(3*w+2*L*(z+q*a*v+500))%P];
     pos[z]=E*c[t%P]+B;
     neg[z]=E*c[(t+L*p)%P]+B;
    }
    double v0=0;
    for(int x=a;x<M;x+=5){
     double s=S[4*(w*M+x)+j];
     for(int z=0;z<5;z++)v0+=nonlinear(s,pos[z])-nonlinear(s,neg[z]);
    }
    out[(5*a+b)*P+w]+=.008*v0;
   }
  }
 }
 fwrite(out.data(),sizeof(double),out.size(),stdout);
}
