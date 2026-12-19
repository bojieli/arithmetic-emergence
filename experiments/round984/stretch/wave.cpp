#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
#include <algorithm>
const int J=4;
struct Mode {
 Row r;
 V a,b,inc,s,lo,hi,f;
 int l;
 Mode():a(N*L),b(N*L),inc(L),s(N*L),lo(L),hi(L),f(L){}
 void init(int k) {
    l=2*k;
    for(int i=0;i<L;i++){
        double ratio=max(0.,(i-.5)/(i+.5));
        hi[i]=(2*l+3)/((i+.5)*(1-pow(ratio,2*l+3))*h*h);
        lo[i]=hi[i]*pow(ratio,2*l+2);
        f[i]=pow(i*h,2*l)/(2*l+1);
    }
 }
 void step(int n){
    if(!l){r.step(s,n);return;}
    for(int k=0;k<N;k++){
      auto p=r.f.data()+k*L,q=r.v.data()+k*L;
      for(int i=0;i<L-2;i++){
        double d=hi[i]*(p[i+1]-p[i])+lo[i]*(p[abs(i-1)]-p[i]);
        double a=d-s[k*L+i];
        q[i]=n?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
      }
    }
    r.f.swap(r.v);
 }
};
inline double S(double u){return u*u*u*(10+u*(-15+6*u));}
inline double primitive(double u){return u*u*u*u*(2.5+u*(-3+u));}
const double nodes[]={-.932469514203152,-.661209386466265,-.238619186083197,.238619186083197,.661209386466265,.932469514203152};
const double weights[]={.171324492379170,.360761573048139,.467913934572691,.467913934572691,.360761573048139,.171324492379170};
void edge(double t,double r,double w,double sign,double *B){
    if(t+r<=0)return;
    if(t-r>=w){B[0]+=sign;return;}
    double a=t/w;
    if(t-r>=0&&t+r<=w){
      double f2=30*a*(1-a)*(1-2*a)/(w*w);
      double f4=(-15+30*a)/pow(w,4);
      B[0]+=sign*(S(a)+r*r*(f2/3+r*r*f4/5));
      B[1]+=sign*(2*f2/3+4*r*r*f4/7);
      B[2]+=sign*8*f4/35;
      return;
    }
    double lo=max(-1.,-t/r),hi=min(1.,(w-t)/r);
    // Project derivative using (2l+1) P_l = P'_{l+1} - P'_{l-1}
    double u0=(t+lo*r)/w,u1=(t+hi*r)/w;
    B[0]+=.5*sign*(1-hi+w/r*(primitive(u1)-primitive(u0)));
    double x=0,y=0,z=0;
    for(int j=0;j<6;j++){
       double mu=.5*(lo+hi+(hi-lo)*nodes[j]),m=mu*mu;
       double u=(t+mu*r)/w;
       double f=weights[j]*mu*(1-m)*u*u*(1-u)*(1-u);
       x+=f*2.5;
       y+=f*(63*m-27)/8.;
       z+=f*((429*m-390)*m+65)/16.;
    }
    double v=sign*.25*(hi-lo)*30/(w*r);
    B[1]+=v*x;
    B[2]+=v*y/(r*r);
    B[3]+=v*z/(r*r*r*r);
}
int main(int argc,char **argv){
    L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),count=atoi(argv[5]);
    double stretch=atof(argv[6]); double delay=argc>7?atof(argv[7]):0; Row F,Y;
    Mode p[J];
    for(int k=0;k<count;k++)p[k].init(k);
    if(fread(idx,4,N*5,stdin)!=N*5)return 1;
    for(auto a:{&F.f,&F.v})if(fread(a->data(),8,N*L,stdin)!=N*L)return 2;
    V u(N*L),m(N*L),v(N*L),s(N*L);
    for(int n=0;n<=lround(T/dt);n++){
      for(int i=0;i<L;i++){
        double B[J]={};
        double t=n*dt,r=i*h;
        edge(t-delay-155-(155-155)*stretch,r,70*stretch,-.6,B);edge(t-delay-155-(275-155)*stretch,r,70*stretch,.6,B);
        edge(t-delay-155-(332-155)*stretch,r,50*stretch,1,B);edge(t-delay-155-(452-155)*stretch,r,50*stretch,-1,B);
        edge(t-delay-155-(497-155)*stretch,r,90*stretch,-.4,B);edge(t-delay-155-(617-155)*stretch,r,90*stretch,.4,B);
        for(int k=0;k<count;k++)p[k].inc[i]=B[k];
      }
      if(n%lround(1./dt)==0){
        F.save();p[0].r.save();Y.save();fwrite(&p[0].inc[0],8,1,stdout);
      }
      for(int i=0;i<N*L;i++){
        double x=F.f[i];u[i]=x*(2+x);v[i]=(1+x)*Y.f[i];
      }
      graph(u,m);
      for(int k=0;k<count;k++){
        auto &z=p[k];
        for(int j=0;j<N;j++)for(int i=0;i<L;i++){
          int o=j*L+i;
          double b=z.r.f[o]+z.inc[i];
          z.a[o]=(1+F.f[o])*b;
          v[o]+=.5*z.f[i]*b*b;
        }
        graph(z.a,z.b);
      }
      graph(v,s);
      for(int i=0;i<N*L;i++){
        double x=1+F.f[i];u[i]=.5*x*m[i];v[i]=.5*Y.f[i]*m[i]+x*s[i];
      }
      for(int k=0;k<count;k++){
        auto &z=p[k];
        for(int j=0;j<N;j++)for(int i=0;i<L;i++){
          int o=j*L+i;
          double b=z.r.f[o]+z.inc[i];
          z.s[o]=.5*b*m[o]+(1+F.f[o])*z.b[o];
          v[o]+=z.f[i]*b*z.b[o];
        }
        z.step(n);
      }
      F.step(u,n);Y.step(v,n);
    }
}
