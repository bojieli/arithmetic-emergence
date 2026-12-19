#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <complex>
using namespace std;
constexpr int B=25;
using Cell=array<double,B>;
struct Pair{Cell x={},y={};};
using Vec=vector<Pair>;
int leftn[B],rightn[B];
double degreePower,alpha,m;
Pair grad(const Pair& f){
  double R=0,dR=0,v=0,dv=0;
  Cell b,c;
  for(int j=0;j<B;j++){
     b[j]=f.x[j]*f.x[j];c[j]=2*f.x[j]*f.y[j];
     R+=b[j];dR+=c[j];
  }
  R/=B;dR/=B;
  Pair g;
  auto M=[](const Cell& b,int j){
     return (4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[leftn[j]]-b[rightn[j]])/(8*m*m);
  };
  for(int j=0;j<B;j++){
     double Mb=M(b,j),Mc=M(c,j);
     v+=b[j]*Mb;dv+=2*c[j]*Mb;
     g.x[j]=.5*f.x[j]*Mb;g.y[j]=.5*(f.y[j]*Mb+f.x[j]*Mc);
  }
  v/=8*B;dv/=8*B;
  double scale=pow(R,degreePower);
  double a=2*degreePower/R;
  for(int j=0;j<B;j++){
     g.x[j]=scale*(g.x[j]+a*v*f.x[j]);
     g.y[j]=scale*(g.y[j]+a*(v*f.y[j]+(dv-dR/R*v)*f.x[j]))+.5*a*dR*g.x[j];
  }
  return g;
}
int main(int argc,char**argv){
  int d=atoi(argv[1]),k=atoi(argv[2]);
  double q=atof(argv[3]),h=atof(argv[4]),dt=atof(argv[5]),A=atof(argv[6]),eps=atof(argv[7]);
  double u[5];
  if(scanf("%lf",&m)!=1)return 1;
  for(int i=0;i<5;i++)if(scanf("%lf",u+i)!=1)return 1;
  alpha=.5*(d-1);degreePower=.5*(q-4);
  for(int j=0;j<B;j++){
    int x=j/5,z=j%5;leftn[j]=x*5+(z+x)%5;rightn[j]=x*5+(5+z-x)%5;
  }
  int L=lround(80/h);
  Vec F(L+2),P(L+2),G(L+2);
  auto deriv=[&](int i,int j,bool y){
    auto v=[&](int idx){return y?F[abs(idx)].y[j]:F[abs(idx)].x[j];};
    return (v(i-2)-v(i+2)+8*(v(i+1)-v(i-1)))/(12*h);
  };
  auto lap=[&](int i,int j,bool y){
    auto v=[&](int idx){return y?F[abs(idx)].y[j]:F[abs(idx)].x[j];};
    double l=(-v(i-2)-v(i+2)+16*(v(i+1)+v(i-1))-30*v(i))/(12*h*h);
    return i?l+(d-1)*deriv(i,j,y)/(i*h):d*l;
  };
  auto acc=[&](){
   for(int i=0;i<L;i++){
     auto f=grad(F[i]);
     for(int j=0;j<B;j++){
        G[i].x[j]=lap(i,j,false)-f.x[j];
        G[i].y[j]=lap(i,j,true)-f.y[j];
     }
   }
  };
  complex<double> e[B];
  for(int i=0;i<L+2;i++)for(int j=0;j<B;j++){
      double r=i*h,phase=2*M_PI*k*(j%5)/5;
      e[j]=u[j/5]*polar(1.,-phase)/double(B);
      double a=A*exp(-.5*r*r/64)*u[j/5];
      F[i].x[j]=1+a*cos(phase);
      P[i].x[j]=a*sin(phase);
      F[i].y[j]=r*r*P[i].x[j]/2;
  }
  acc();
  for(int i=0;i<L;i++)for(int j=0;j<B;j++){
      double r=i*h;
      P[i].y[j]=alpha*F[i].x[j]+r*deriv(i,j,false)+r*r*G[i].x[j]/2;
  }
  if(eps!=0){
    for(int i=0;i<L+2;i++)for(int j=0;j<B;j++){
       F[i].x[j]+=eps*F[i].y[j];P[i].x[j]+=eps*P[i].y[j];
    }
    acc();
  }
  for(int step=0;step<=lround(32/dt);step++){
    double t=step*dt;
    if(step%lround(.5/dt)==0){
      double err=0,den=0;
      complex<double> c={},z={},w={};
      for(int j=0;j<B;j++){
          double pred=t*alpha*F[0].x[j]+.5*t*t*P[0].x[j];
          err+=pow(pred-F[0].y[j],2);den+=pred*pred;
          c+=F[0].x[j]*e[j];z+=P[0].x[j]*e[j];w+=F[0].y[j]*e[j];
      }
      printf("%.8g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",t,c.real(),c.imag(),abs(c),imag(w/c),.5*t*t*imag(z/c),sqrt(err/B),sqrt(den/B));
    }
    for(int i=0;i<L;i++)for(int j=0;j<B;j++){
       P[i].x[j]+=.5*dt*G[i].x[j];P[i].y[j]+=.5*dt*G[i].y[j];
       F[i].x[j]+=dt*P[i].x[j];F[i].y[j]+=dt*P[i].y[j];
    }
    for(int i=L;i<L+2;i++)for(int j=0;j<B;j++){
       F[i].x[j]=1+eps*(t+dt)*alpha;
       F[i].y[j]=(t+dt)*alpha;
    }
    acc();
    for(int i=0;i<L;i++)for(int j=0;j<B;j++){
       P[i].x[j]+=.5*dt*G[i].x[j];P[i].y[j]+=.5*dt*G[i].y[j];
    }
  }
  double worst=0;
  for(int i=0;i<L;i++){
     Pair f=F[i],l=f,r=f;
     for(int j=0;j<B;j++){
       l.x[j]-=1.e-6*f.y[j];r.x[j]+=1.e-6*f.y[j];
     }
     auto gl=grad(l),gr=grad(r),g=grad(f);
     for(int j=0;j<B;j++)worst=max(worst,abs((gr.x[j]-gl.x[j])/2.e-6-g.y[j]));
  }
  fprintf(stderr,"%.12g\n",worst);
}
