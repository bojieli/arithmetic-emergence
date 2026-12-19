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
 if(argc!=5)return 1;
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
 vector<Wave> y(sz+W),yp(sz+W);
 vector<double> freeW(W),freeP(W),analytic(W),frac(sz);
 vector<int> radius(sz);
 for(int i=0;i<=R;i++)x[i][0]=Amp*env(i*dx,12.);
 for(int i=0;i<sz;i++){
  double r=hypot(i/W,i%W-edge);
  radius[i]=int(r);frac[i]=r-radius[i];
 }
 int nt=stop-start,det=edge+int(round(20/dx));
 struct Node {int i;double r,w,axial;};
 vector<vector<Node>> shell[3];
 vector<Wave> integral[3];
 vector<array<double,2>> source(sz);
 for(int q=0;q<1;q++){
  int nmu=512<<q;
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
   double w=(j-edge)*dx;
   analytic[j]=.5*(env(w+20-c*t,3)*cos(carrier*(w+20-c*t))+env(w+20+c*t,3)*cos(carrier*(w+20+c*t)));
   if(tick==start)freeW[j]=analytic[j];
  }
  printf("%.12g %.17g %.17g %.17g",t,analytic[det],y[det][2],y[det][3]);
  for(int q=0;q<1;q++)for(double a:integral[q][tick-start])printf(" %.17g",a);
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
    source[i]={force[2],force[3]};
    for(int k=0;k<4;k++){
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
     bool allowed=abs(u.axial+20)<=9+c*t;
     for(int k=0;k<2;k++){
      int i=u.i;
      double val=(1-u.r)*((1-u.w)*source[i][k]+u.w*source[i+1][k])+u.r*((1-u.w)*source[i+W][k]+u.w*source[i+W+1][k]);
      sum[k]+=val;
      if(allowed)sum[k+2]+=val;
     }
    }
    double factor=(tick==start?.5:1.)*dt*dt*d/(512<<q);
    for(int j=0;j<4;j++)integral[q][tick-start+d][j]+=factor*sum[j];
   }
  }
  y.swap(yp);x.swap(xp);
 }
}
