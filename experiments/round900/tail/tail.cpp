#define main pilot_main
#include "../../round858/memory/foldbase.cpp"
#undef main
int active;
void g(V&src,V&dst){
 for(int k=0;k<N;k++){
  const double *a=src.data()+k*L,*b=src.data()+idx[k][1]*L,*c=src.data()+idx[k][2]*L,*d=src.data()+idx[k][3]*L,*e=src.data()+idx[k][4]*L;
  double *r=dst.data()+k*L;
  for(int i=0;i<active;i++)r[i]=(4*a[i]-b[i]-c[i]-d[i]-e[i])*.125;
 }
}
inline double primitive(double x){
 if(x<=0)return 0.;
 if(x>=60)return x-30;
 double u=x/60;
 return 60*u*u*u*u*(2.5+u*(-3+u));
}
inline double step(double x){
 if(x<=0)return 0.;
 if(x>=60)return 1.;
 double u=x/60;
 return u*u*u*(10+u*(-15+6*u));
}
double stretch;
inline double b(double t){return -.0031655*(step((t-270)/stretch)-step((t-270)/stretch-120));}
inline double a(double t){return -.0031655*stretch*(primitive((t-270)/stretch)-primitive((t-270)/stretch-120));}
inline double drive(double t,double r){
 if(!r||t-r>=270+180*stretch||t+r<=270)return 0;
 return b(t+r)+b(t-r)-(a(t+r)-a(t-r))/r;
}
int main(int argc,char**argv){
 stretch=atof(argv[7]);L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);double gate=atof(argv[5]),margin=atof(argv[6]);
 Row F,Y;
 if(fread(idx,4,325,stdin)!=325)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=size_t(N*L))return 2;
 V u(N*L),v(N*L),m(N*L),w(N*L),q(L);
 double D=dt*dt;
 double radius=atof(argv[8]),width=atof(argv[9]);
 V mask(L);
 for(int i=0;i<L;i++){
   double z=step(60*((i*h-abs(radius))/width+.5));
   mask[i]=radius>0?z:1-z;
 }
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){F.save();Y.save();}
  double t=n*dt;
  active=min(L-2,int((min(1.16*t+135,1.16*(T-t))+margin)/h));
  for(int i=0;i<active;i++)q[i]=t<=gate?mask[i]*drive(t,i*h):0;
  for(int k=0;k<N;k++)for(int i=k*L;i<k*L+active;i++){
   double x=F.f[i];u[i]=x*(2+x);v[i]=(1+x)*Y.f[i];
  }
  g(u,m);g(v,w);
  for(int k=0;k<N;k++){
   int o=k*L;
   double *f=F.f.data()+o,*y=Y.f.data()+o,*p=F.v.data()+o,*z=Y.v.data()+o;
   for(int i=0;i<active;i++){
    double mf=.5*m[o+i],x=1+f[i];
    double af=lap(f,i)-mf*x;
    double ay=lap(y,i)-mf*(y[i]-q[i]*x)-x*w[o+i];
    p[i]=n?2*f[i]-p[i]+D*af:f[i]+dt*(p[i]+.5*dt*af);
    z[i]=n?2*y[i]-z[i]+D*ay:y[i]+dt*(z[i]+.5*dt*ay);
   }
  }
  F.f.swap(F.v);Y.f.swap(Y.v);
 }
}
