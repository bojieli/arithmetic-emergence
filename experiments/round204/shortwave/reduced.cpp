#include <algorithm>
#include <array>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Source=array<double,5>;
using Wave=array<double,4>;
double env(double x,double width){
 double r=abs(x)/width;
 return r>=3?0.:exp(-.5*r*r)*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 double dx=atof(argv[1]),dt=.5*dx;
 int edge=round(atof(argv[2])/dx),R=round(180./dx),W=2*edge+1,sz=(edge+1)*W;
 int start=round(40/dt),stop=round(88/dt);
 double Amp=atof(argv[3]),carrier=atof(argv[4]);
 // R194 coefficients from the transverse cell
 double c=1.0995090485081085,K=.20890894205034952,lambda=.21591825714206947,omega=.4646722054806382;
 double a2=1.0000092692679048,a3=1.0017763368134887,a5=1.0053291631808401;
 double m0=.032460250980864684,m1=.007978924408551311,m2=-.010261378095868384;
 Source mass={omega*omega,omega*omega,0.,a2*2*K*(1-cos(2*M_PI/5)),a2*2*K*(1-cos(4*M_PI/5))};
 vector<Source> x(R+2),xp(R+2);
 vector<array<double,2>> y(sz+W),yp(sz+W);
 vector<double> freeW(W),freeP(W),analytic(W),frac(sz);
 vector<int> radius(sz);
 for(int i=0;i<=R;i++)x[i][0]=Amp*env(i*dx,12.);
 for(int i=0;i<sz;i++){
  double r=hypot(i/W,i%W-edge+int(round(20/dx)));
  radius[i]=int(r);frac[i]=r-radius[i];
 }
 int nt=stop-start,det=edge;
 struct Node {int i;double r,w,axial;};
 vector<vector<Node>> shell[3];
 vector<Wave> integral[3];
 vector<double> source(sz);
 for(int q=0;q<1;q++){
  int nmu=atoi(argv[5]);
  shell[q].resize(nt+1);integral[q].resize(nt+1);
  for(int d=1;d<=nt;d++){
   double rad=c*dt*d;
   for(int m=0;m<nmu;m++){
    double mu=(2*m+1.)/nmu-1.;
    double b=rad*sqrt(1-mu*mu)/dx;
    double w=rad*mu/dx+det;
    shell[q][d].push_back(Node{int(b)*W+int(w),b-int(b),w-int(w),rad*mu+20});
   }
  }
 }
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
  if(tick<start){x.swap(xp);continue;}
  double t=(tick-start)*dt;
  for(int j=0;j<W;j++){
   double w=(j-edge+int(round(20/dx)))*dx;
   analytic[j]=.5*(env(w+20-c*t,3)*cos(carrier*(w+20-c*t))+env(w+20+c*t,3)*cos(carrier*(w+20+c*t)));
   if(tick==start)freeW[j]=analytic[j];
  }
  printf("%.12g %.17g %.17g",t,analytic[det],integral[0][tick-start][0]);
  if(t>40/c+6){putchar(10);break;}
  putchar('\n');
  for(int j=1;j<W-1;j++){
   double inc=.25*c*c*(freeW[j-1]+freeW[j+1]-2*freeW[j]);
   freeP[j]=tick==start?freeW[j]+.5*inc:2*freeW[j]-freeP[j]+inc;
  }
  freeW.swap(freeP);
  int extent=min(edge,int(ceil((40/c+6-t)/dt))+3);
  for(int j=0;j<extent;j++){
   double radial=j?.5/j:0.;
   for(int w=edge-extent+1;w<edge+extent;w++){
    int i=j*W+w,r=radius[i];double a=frac[i];
    double xr=(1-a)*x[r][0]+a*x[r+1][0],xi=(1-a)*x[r][1]+a*x[r+1][1];
    double u=analytic[w];
    double force[2]={2*a3*lambda*u*xr-mass[0]*y[i][0],2*a3*lambda*u*xi-mass[1]*y[i][1]};
    source[i]=2*a3*m0*(xr*y[i][0]+xi*y[i][1]);
    for(int k=0;k<2;k++){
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
  for(int q=0;q<1;q++){
   for(int d=max(1,int((40/c-6)/dt)-(tick-start));d<=min(stop-tick,int((40/c+6)/dt)-(tick-start));d++){
    Wave sum={};
    for(auto &u:shell[q][d]){
     int i=u.i;
     double val=(1-u.r)*((1-u.w)*source[i]+u.w*source[i+1])+u.r*((1-u.w)*source[i+W]+u.w*source[i+W+1]);
     sum[0]+=val;
    }
    double factor=(tick==start?.5:1.)*dt*dt*d/atoi(argv[5]);
    integral[q][tick-start+d][0]+=factor*sum[0];
   }
  }
  y.swap(yp);x.swap(xp);
 }
}
