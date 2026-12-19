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
 double Amp=atof(argv[3])*sqrt(.3006716653840582);
 // R194 coefficients from the transverse cell
 double c=1.0995090485081085,K=.20890894205034952,lambda=.21591825714206947,omega=.4646722054806382;
 double a2=1.0000092692679048,a3=1.0017763368134887,a5=1.0053291631808401;
 double m0=.032460250980864684,m1=.007978924408551311,m2=-.010261378095868384;
 int ref=atoi(argv[4]);
 double kr=0.;
 c=sqrt(a2*.04*(kr+25*(1+K-kr)));
 vector<Source> br(R+1),glap(R+1);
 Source mass={omega*omega,omega*omega,0.,0.,0.};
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
   double corr=0.;
   for(int k=0;k<4;k++){
    double l=x[j?j-1:1][k],u=x[j][k],r=x[j+1][k];
    double lap=(j?l-2*u+r+(r-l)/j:6*(r-u))/(dx*dx),grad=(r-l)/(2*dx);
    glap[j][k]=lap;br[j][k]=grad;
    if(k<2)corr+=u*lap+.5*grad*grad;
    double F=k<2?0.:a3*(.5*lambda*density-(k==2?(1+K)*corr:0.));
    double inc=dt*dt*(c*c*lap-mass[k]*u+F);
    xp[j][k]=tick==0?u+.5*inc-(k==1?omega*dt*x[j][0]:0.):2*u-xp[j][k]+inc;
   }
  }
  if(tick<start){x.swap(xp);continue;}
  double t=(tick-start)*dt;
  double tmax=40/c;
  double length=max(0.,min(tmax,t+.5*dt)-max(0.,t-.5*dt));
  if(length>0)for(int b=0;b<14;b++)for(int k=0;k<=edge;k++)if(weights[b][k]){
   double r=hypot(k,(-20+c*t)/dx);int ir=int(r);double a=r-ir;
   ray[b]+=length*weights[b][k]*.032*.032*a3/a2*((1-a)*x[ir][2]+a*x[ir+1][2]);
  }
  for(int j=0;j<W;j++){
   double w=(j-edge)*dx;
   analytic[j]=.5*(env(w+20-c*t,3)+env(w+20+c*t,3));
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
  #pragma omp parallel for schedule(static)
  for(int j=0;j<edge;j++){
   double radial=j?.5/j:0.;
   for(int w=1;w<W-1;w++){
    int i=j*W+w,r=radius[i];double a=frac[i];
    Source q,B,G;
    for(int k=0;k<4;k++){
      q[k]=(1-a)*x[r][k]+a*x[r+1][k];
      B[k]=(1-a)*glap[r][k]+a*glap[r+1][k];
      G[k]=r+a>0?((1-a)*br[r][k]+a*br[r+1][k])/(r+a):0.;
    }
    double u=analytic[w];
    double lapU=(analytic[w+1]-2*u+analytic[w-1])/(dx*dx);
    double dU=(analytic[w+1]-analytic[w-1])/(2*dx);
    auto D=[&](int k){return q[k]*lapU+u*B[k]+dU*G[k]*(w-edge);};
    Wave force={2*a3*(lambda*u*q[0]-(1+K)*D(0))-mass[0]*y[i][0],2*a3*(lambda*u*q[1]-(1+K)*D(1))-mass[1]*y[i][1],0.,-2*a3*(1+K)*D(3),-2*a3*(1+K)*D(2)};
    for(int k=0;k<5;k++){
     double f=y[i][k],above=y[i+W][k];
     double lap=y[i-1][k]+y[i+1][k]-2*f;
     if(j){
      double below=y[i-W][k];
      lap+=above+below-2*f+radial*(above-below);
     }else lap+=4*(above-f);
     if(k<2){
      double cross=G[k]*((w-edge)*(y[i+1][k]-y[i-1][k])+(j?j*(above-y[i-W][k]):0.))/(2*dx);
      force[2]+=a3*(lambda*q[k]*f-(1+K)*(q[k]*lap/(dx*dx)+f*B[k]+cross));
     }
     double inc=.25*c*c*lap+dt*dt*force[k];
     yp[i][k]=tick==start?.5*inc:2*f-yp[i][k]+inc;
    }
   }
  }
  y.swap(yp);x.swap(xp);
 }
 for(double v:ray)fprintf(stderr,"%.17g\n",v);
}
