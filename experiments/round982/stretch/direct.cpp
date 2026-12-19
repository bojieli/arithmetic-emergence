#define main fold_main
// Define the radial stencil and graph helper through the same base.
#include "../../round858/memory/foldbase.cpp"
#undef main
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row F;
 if(fread(idx,4,325,stdin)!=325)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=size_t(N*L))return 2;
 V u(N*L),m(N*L);
 double D=dt*dt;
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(.2/dt)==0)F.save();
  double t=n*dt;
  int active=min(L-2,int((1.16*(T-t)+150)/h));
  for(int k=0;k<N;k++)for(int i=k*L;i<k*L+active;i++){
   double x=F.f[i];u[i]=x*(2+x);
  }
  for(int k=0;k<N;k++){
   const double *a=u.data()+k*L,*b=u.data()+idx[k][1]*L,*c=u.data()+idx[k][2]*L,*d=u.data()+idx[k][3]*L,*e=u.data()+idx[k][4]*L;
   double *r=m.data()+k*L;
   for(int i=0;i<active;i++)r[i]=(4*a[i]-b[i]-c[i]-d[i]-e[i])*.125;
  }
  for(int k=0;k<N;k++){
   int o=k*L;
   double *f=F.f.data()+o,*p=F.v.data()+o;
   for(int i=0;i<active;i++){
    double af=lap(f,i)-.5*m[o+i]*(1+f[i]);
    p[i]=n?2*f[i]-p[i]+D*af:f[i]+dt*(p[i]+.5*dt*af);
   }
  }
  F.f.swap(F.v);
 }
}
