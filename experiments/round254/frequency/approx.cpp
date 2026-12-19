#include <algorithm>
#include <array>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Source=array<double,5>;
using Wave=array<double,5>;
double env(double x,double width){
 double r=abs(x)/width;
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 double dx=atof(argv[1]),dt=.5*dx;
 int edge=round(atof(argv[2])/dx),R=round(180./dx),W=2*edge+1,sz=(edge+1)*W;
 int start=round(40/dt),stop=round(88/dt);
 double Amp=atof(argv[3]);
 // R194 coefficients from the transverse cell
 double c=1.0995090485081085,K=.20890894205034952,lambda=.21591825714206947,omega=.4646722054806382;
 double a2=1.0000092692679048,a3=1.0017763368134887,a5=1.0053291631808401;
 double m0=.032460250980864684,m1=.007978924408551311,m2=-.010261378095868384;
 int ref=atoi(argv[4]);
 double kr=0.;double carrier=.5*ref;
 c=sqrt(a2*.04*(kr+25*(1+K-kr)));
 vector<double>br(R+1),lap(R+1);
 Source mass={omega*omega,omega*omega,0.,a2*2*K*(1-cos(2*M_PI/5)),a2*2*K*(1-cos(4*M_PI/5))};
 vector<Source> x(R+2),xp(R+2);
 vector<Wave> y(sz+W),yp(sz+W);
 vector<double> freeW(W),freeP(W),analytic(W),frac(sz);
 vector<int> radius(sz);
 for(int i=0;i<=R;i++)x[i][0]=Amp*env(i*dx,12.);
 for(int i=0;i<sz;i++){
  double r=hypot(i/W,i%W-edge);
  radius[i]=int(r);frac[i]=r-radius[i];
 }
 // Integrate the receiver disks by precomputed interpolation weights.
 vector<vector<double>> weights(14,vector<double>(edge+1));
 for(int b=0;b<14;b++)for(int i=-10;i<=10;i++)for(int j=-10;j<=10;j++){
  if(i*i+j*j>100)continue;
  double r=hypot(2*b+.2*i,.2*j)/dx;
  weights[b][int(r)]+=(1.-(r-int(r)))/317.;
  weights[b][int(r)+1]+=(r-int(r))/317.;
 }
 vector<double> ray(14);
 for(int tick=0;tick<=stop;tick++){
  for(int j=0;j<R;j++){
   double density=x[j][0]*x[j][0]+x[j][1]*x[j][1];
   for(int k=0;k<5;k++){
    double l=x[j?j-1:1][k],u=x[j][k],r=x[j+1][k];
    double lap=(j?l-2*u+r+(r-l)/j:6*(r-u))/(dx*dx);
    double inc=dt*dt*(c*c*lap-mass[k]*u+(k>=2?a3*density:0.));
    xp[j][k]=tick==0?u+.5*inc-(k==1?omega*dt*x[j][0]:0.):2*u-xp[j][k]+inc;
   }
  }
  for(int i=0;i<R;i++){
   double a=x[i?i-1:1][2],b=x[i][2],r=x[i+1][2];
   br[i]=(r-a)/(2*dx);
   lap[i]=(i?r-2*b+a+(r-a)/i:6*(r-b))/(dx*dx);
  }
  if(tick<start){x.swap(xp);continue;}
  double t=(tick-start)*dt;
  double tmax=40/c;
  double length=max(0.,min(tmax,t+.5*dt)-max(0.,t-.5*dt));
  if(length>0)for(int b=0;b<14;b++)for(int k=0;k<=edge;k++)if(weights[b][k]){
   double r=hypot(k,(-20+c*t)/dx);int ir=int(r);double a=r-ir;
   ray[b]+=length*weights[b][k]*.032*.032*a3/a2*m0*((1-a)*x[ir][2]+a*x[ir+1][2]);
  }
  for(int j=0;j<W;j++){
   double w=(j-edge)*dx;
   analytic[j]=.5*(env(w+20-c*t,3)*cos(carrier*(w+20-c*t))+env(w+20+c*t,3)*cos(carrier*(w+20+c*t)));
   if(tick==start)freeW[j]=analytic[j];
  }
  printf("%.12g",t);
  for(int z:{18,20,22}){
   int j=edge+int(round(z/dx));
   printf(" %.17g %.17g",analytic[j],freeW[j]);
   for(int b=0;b<14;b++){
    double Z=0,J=0,D=0;
    for(int k=0;k<=edge;k++)if(weights[b][k]){
     Z+=weights[b][k]*y[k*W+j][2];
     J+=weights[b][k]*y[k*W+j][3];D+=weights[b][k]*y[k*W+j][4];
    }
    printf(" %.17g %.17g %.17g",Z,J,D);
   }
  }
  putchar('\n');
  for(int j=1;j<W-1;j++){
   double inc=.25*c*c*(freeW[j-1]+freeW[j+1]-2*freeW[j]);
   freeP[j]=tick==start?freeW[j]+.5*inc:2*freeW[j]-freeP[j]+inc;
  }
  freeW.swap(freeP);
  for(int j=0;j<edge;j++){
   double radial=j?.5/j:0.;
   for(int w=1;w<W-1;w++){
    int i=j*W+w,r=radius[i];double a=frac[i];
    Source q;
    for(int k=0;k<5;k++)q[k]=(1-a)*x[r][k]+a*x[r+1][k];
    double u=analytic[w],density=q[0]*q[0]+q[1]*q[1];
    double weighted=m0*m0*q[2]+2*(m1*m1*q[3]+m2*m2*q[4]);
    Wave force={2*a3*lambda*u*q[0]-mass[0]*y[i][0],2*a3*lambda*u*q[1]-mass[1]*y[i][1],
      2*a3*m0*(q[0]*y[i][0]+q[1]*y[i][1]),-3*a5*u*density*weighted};
    double lapU=(analytic[w+1]-2*u+analytic[w-1])/(dx*dx);
    double dU=(analytic[w+1]-analytic[w-1])/(2*dx);
    double dB=(r+a)>0?((1-a)*br[r]+a*br[r+1])*(w-edge)/(r+a):0.;
    double lapB=(1-a)*lap[r]+a*lap[r+1];
    force[4]=-2*25*(1+K)*.04*a3*m0*(q[2]*lapU+u*lapB+dU*dB);
    for(int k=0;k<5;k++){
     double f=y[i][k],above=y[i+W][k];
     double lap=y[i-1][k]+y[i+1][k]-2*f;
     if(j){
      double below=y[i-W][k];
      lap+=above+below-2*f+radial*(above-below);
     }else lap+=4*(above-f);
     double inc=.25*c*c*lap+dt*dt*force[k];
     yp[i][k]=tick==start?.5*inc:2*f-yp[i][k]+inc;
    }
   }
  }
  y.swap(yp);x.swap(xp);
 }
 for(double v:ray)fprintf(stderr,"%.17g\n",v);
}
