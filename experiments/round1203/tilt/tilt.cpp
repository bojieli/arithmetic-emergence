#include <array>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
const double B=.95,C=sqrt(B),V=C/sqrt(5.),G=sqrt(1.25),A=.009208151015845567,W=12,Q=1/sqrt(8.);
using Cell=array<double,5>;
using Arr=vector<Cell>;
struct State { Arr u,v,z,p; State(int n):u(n),v(n),z(n),p(n){} };
double mass(int k){return sqrt((2-2*cos(2*M_PI*k/5))/8);}
void gaussian(State& s,int k,double h,bool moving){
 double m=mass(k),g=moving?G:1,v=moving?V:0;
 for(int i=0;i<(int)s.u.size();i++){
  double x=(i-int(s.u.size())/2)*h,a=A*exp(-.5*g*g*x*x/(W*W));
  for(int j=0;j<5;j++){
   double angle=2*M_PI*j*k/5+g*v*m*x/B;
   s.u[i][j]=a*cos(angle);s.v[i][j]=a*g*m*sin(angle)+v*g*g*x/(W*W)*s.u[i][j];
  }
 }
}
Cell force(const Cell &u){
 Cell w,d;
 for(int j=0;j<5;j++)w[j]=u[j]*(2+u[j]);
 for(int j=0;j<5;j++)d[j]=(1+u[j])*(2*w[j]-w[(j+1)%5]-w[(j+4)%5])/16;
 return d;
}
void weights(double x,double *w,double *d){
 for(int i=0;i<8;i++){
  double a=1,b=0;
  for(int j=0;j<8;j++)if(i!=j){
   b=(b*(x-j)+a)/(i-j);
   a*=(x-j)/(i-j);
  }
  w[i]=a;d[i]=b;
 }
}
// Precompute the tilted samples x>=0 using label reflection for negative time.
// At x<0 the same field is label-reflected and the velocity also changes sign.
void prepare(int k,int quality){
 double h=.25/quality,dt=.025/quality,dx=1./32;
 int n=lround(640/h),m=lround(160/dx);
 State a(n),tmp(n),sum(n),d(n);gaussian(a,k,h,false);
 Arr U(m+1),P(m+1);
 for(int it=0;it<=ceil(160/(2*C*dt))+5;it++){
  int low=max(0,int(floor((it-8)*2*C*dt/dx)));
  int high=min(m,int(ceil((it+5)*2*C*dt/dx)));
  for(int l=low;l<=high;l++){
   double x=l*dx,t=x/(2*C*dt),r=x*G/h;
   int t0=max(0,int(floor(t))-3),i0=int(floor(r))-3,jt=it-t0;
   if(jt<0||jt>7)continue;
   double w[8],dw[8],wt[8],dwt[8];
   weights(r-i0,w,dw);weights(t-t0,wt,dwt);
   for(int j=0;j<5;j++){
    int b=(5-j)%5;
    double u=0,v=0,g=0;
    for(int i=0;i<8;i++){
      int ix=n/2+i0+i;
      u+=a.u[ix][b]*w[i];v+=a.v[ix][b]*w[i];g+=a.u[ix][b]*dw[i]/h;
    }
    U[l][j]+=wt[jt]*u;P[l][j]+=wt[jt]*G*(-v-V*g);
   }
  }
  // Eighth-order centered Laplacian on the larger reference box.
  for(int r=0;r<4;r++){
   State& x=r?tmp:a;
   double wt=dt*(r==0||r==3?1.:2.)/6,alpha=r==2?dt:dt/2;
   for(int i=4;i<n-4;i++){
    Cell f=force(x.u[i]);
    for(int j=0;j<5;j++){
     auto y=[&](int b){return x.u[i+b][j]+x.u[i-b][j];};
     double lap=-205./72*x.u[i][j]+8./5*y(1)-.2*y(2)+8./315*y(3)-y(4)/560;
     d.u[i][j]=x.v[i][j];d.v[i][j]=B/(h*h)*lap-f[j];
    }
   }
   for(int i=4;i<n-4;i++)for(int j=0;j<5;j++){
    sum.u[i][j]=(r?sum.u[i][j]:a.u[i][j])+wt*d.u[i][j];
    sum.v[i][j]=(r?sum.v[i][j]:a.v[i][j])+wt*d.v[i][j];
    if(r!=3){tmp.u[i][j]=a.u[i][j]+alpha*d.u[i][j];tmp.v[i][j]=a.v[i][j]+alpha*d.v[i][j];}
   }
  }
  a.u.swap(sum.u);a.v.swap(sum.v);
 }
 fwrite(U.data(),sizeof(Cell),m+1,stdout);fwrite(P.data(),sizeof(Cell),m+1,stdout);
}
void launch(State& x,int k,double h,int mode,const char* file){
 int n=x.u.size();
 if(mode!=1){gaussian(x,k,h,mode==2);return;}
 FILE *fp=fopen(file,"rb");Arr u(5121),v(5121);
 if(!fp||fread(u.data(),sizeof(Cell),5121,fp)!=5121||fread(v.data(),sizeof(Cell),5121,fp)!=5121)abort();
 fclose(fp);
 for(int i=0;i<n;i++)for(int j=0;j<5;j++){
  int b=i<n/2?(5-j)%5:j,ix=abs(i-n/2)*lround(32*h);
  x.u[i][j]=u[ix][b];x.v[i][j]=i<n/2?-v[ix][b]:v[ix][b];
 }
}
template<bool edge> void run(int k,double h,double dt,int mode,const char* file){
 int n=lround(320/h),stride=lround(.125/dt);
 double Om=.8/h;
 State a(n),d(n),out(n),tmp(n);
 launch(a,k,h,mode,file);
 Arr flux(n);
 for(int it=0;it<=60*8*stride;it++){
  bool rec=it%stride==0;
  double t=it*dt,center=mode?V*t:0;
  if(rec){
   double pos=center/h,q=0,w=0,weights8[8],dw[8];int i0=int(floor(pos))-3;
   weights(pos-i0,weights8,dw);
   for(int i=0;i<8;i++)for(int j=0;j<5;j++){
    double coeff=a.u[n/2+i0+i][j]*weights8[i]/5;
    q+=coeff*cos(2*M_PI*j*k/5);w-=coeff*sin(2*M_PI*j*k/5);
   }
   printf("%.12g %.17g %.17g ",t,q,w);
  }
  for(int r=0;r<4;r++){
   State& x=r?tmp:a;
   double wt=dt*(r==0||r==3?1.:2.)/6,alpha=r==2?dt:dt/2;
   double E=0,H=0,Y=0;
   for(int i=0;i<n;i++){
    Cell g,gv;int l=i+1==n?0:i+1;
    for(int j=0;j<5;j++){
     g[j]=(x.u[l][j]-x.u[i][j])/h;
     if(edge)gv[j]=(x.v[l][j]-x.v[i][j])/h;
    }
    for(int j=0;j<5;j++){
     int b=(j+1)%5;
     double stress=B;
     if(edge){
      stress+=Q*(x.z[i][(j+4)%5]-x.z[i][j]);
      // z stores the completed y, p the canonical momentum.
      d.z[i][j]=Om*x.p[i][j]+Q*(g[b]*gv[b]-g[j]*gv[j]);
      d.p[i][j]=-Om*x.z[i][j];
     }
     flux[i][j]=stress*g[j];
     if(rec&&!r){
      double DU=Q*(x.u[i][j]-x.u[i][b])*(2+x.u[i][j]+x.u[i][b]);
      double y=x.z[i][j],p=x.p[i][j];
      double e=.5*(x.v[i][j]*x.v[i][j]+B*g[j]*g[j]+y*y+p*p)+.125*DU*DU;
      E+=e;if(abs((i-n/2)*h-center)<=36)H+=e;Y=max(Y,abs(y));
     }
    }
   }
   if(rec&&!r)printf("%.17g %.17g %.17g\n",E*h/5,H/E,Y);
   for(int i=0;i<n;i++){
    Cell f=force(x.u[i]);
    for(int j=0;j<5;j++){
     d.u[i][j]=x.v[i][j];
     d.v[i][j]=(flux[i][j]-flux[i?i-1:n-1][j])/h-f[j];
    }
   }
   auto add=[&](Arr& orig,Arr& delta,Arr& ans,Arr& mid){
    for(int i=0;i<n;i++)for(int j=0;j<5;j++){
     ans[i][j]=(r?ans[i][j]:orig[i][j])+wt*delta[i][j];
     if(r!=3)mid[i][j]=orig[i][j]+alpha*delta[i][j];
    }
   };
   add(a.u,d.u,out.u,tmp.u);add(a.v,d.v,out.v,tmp.v);
   if(edge){add(a.z,d.z,out.z,tmp.z);add(a.p,d.p,out.p,tmp.p);}
  }
  swap(out,a);
 }
}
int main(int argc,char**argv){
 int k=atoi(argv[1]);
 if(argc==3){prepare(k,atoi(argv[2]));return 0;}
 double h=atof(argv[2]),dt=atof(argv[3]);int mode=atoi(argv[4]);
 if(atoi(argv[5]))run<true>(k,h,dt,mode,argv[6]);else run<false>(k,h,dt,mode,argv[6]);
 return 0;
}
