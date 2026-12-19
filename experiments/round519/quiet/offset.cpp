#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),S=atof(argv[3]),D=atof(argv[7]),coeff=atof(argv[4]),R=atof(argv[5]);
 int T=2*S+240,N=round(600/h),M=(N+1)*25;
 vector<double>x(M),p(M),chi(N);
 if(fread(x.data(),8,M,stdin)!=M||fread(p.data(),8,M,stdin)!=M)return 2;
 for(int i=0;i<N;i++)chi[i]=pow(cos(M_PI/2*fmin(1.,fmax(0.,(i*h-R)/30))),2.);
 const int stride=round(.5/dt);
 vector<double> damp(N,1.);
 for(int i=0;i<N;i++)damp[i]=exp(-dt*.25*pow(fmax(0.,(i*h-400)/200),3));
 for(int n=0;n<=round(T/dt);n++){
    if(!(n%stride))fwrite(x.data(),8,5,stdout);
    double F=0.,G=0.;
    for(int a=11;a<argc;a++){
      double u=n*dt-atof(argv[a]);
      if(u<0||u>2*atof(argv[6])+D)continue;
      for(int j=0;j<3;j++){
         double t=u-j*atof(argv[6]),b=2*M_PI/D,c=j==1?-2:1;
         if(t>0&&t<D)F+=c*2*pow(sin(M_PI*t/D),2.)/D;
         if(t>0)G+=c*(t>=D?t-D/2:(.5*t*t+(cos(b*t)-1)/(b*b))/D);
      }
    }
    for(int i=0;i<N-1;i++){
      const double force=-coeff*F*G*chi[i],inv=i?1./i:0.;
      double y[25];
      double*a=x.data()+i*25;
      for(int j=0;j<25;j++)y[j]=a[j]*(2+a[j]);
      for(int u=0;u<5;u++){
        double avg=0.;
        for(int k=0;k<5;k++)avg+=a[5*u+k]*.2;
        for(int k=0;k<5;k++){
          int j=5*u+k;
          double pot=(1+a[j])*(4*y[j]-y[(j+5)%25]-y[(j+20)%25]-y[5*u+(k+u)%5]-y[5*u+(k+5-u)%5])/16;
          double d=i?a[j-25]:a[j+25],e=i>=2?a[j-50]:a[j+50-50*i];
          double lap=(16*(d+a[j+25])-30*a[j]-e-a[j+50])*(i?1:3)+2*inv*(8*(a[j+25]-d)-a[j+50]+e);
          p[i*25+j]=damp[i]*(p[i*25+j]+(n?dt:.5*dt)*(lap/(12*h*h)-pot+force*(a[j]-avg)));
        }
      }
    }
    for(int j=0;j<M;j++)x[j]+=dt*p[j];
 }
}
