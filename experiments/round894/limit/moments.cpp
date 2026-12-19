#define main pilot
#include "../../round858/memory/foldbase.cpp"
#undef main
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row F;
 if(fread(idx,4,325,stdin)!=325)return 1;
 for(auto a:{&F.f,&F.v})if(fread(a->data(),8,N*L,stdin)!=size_t(N*L))return 2;
 int weights[N];
 if(fread(weights,4,N,stdin)!=N)return 3;
 V u(N*L),m(N*L),pot(L);
 for(int n=0;n<=lround(T/dt);n++){
  bool obs=n%lround(90./dt)==0;
  double t=n*dt;
  int active=min(L-2,int((1.16*t+220)/h));
  for(int k=0;k<N;k++)for(int i=k*L;i<k*L+active;i++){
   double x=F.f[i];u[i]=x*(2+x);
  }
  if(obs)fill(pot.begin(),pot.end(),0.);
  for(int k=0;k<N;k++){
   int o=k*L;
   auto a=u.data()+o,b=u.data()+idx[k][1]*L,c=u.data()+idx[k][2]*L,d=u.data()+idx[k][3]*L,e=u.data()+idx[k][4]*L;
   auto f=F.f.data()+o,p=F.v.data()+o;
   for(int i=0;i<active;i++)m[o+i]=(4*a[i]-b[i]-c[i]-d[i]-e[i])*.125;
   if(obs)for(int i=0;i<active;i++)pot[i]+=weights[k]*a[i]*m[o+i]/(8.*125.);
   for(int i=0;i<active;i++){
    double af=lap(f,i)-.5*m[o+i]*(1+f[i]);
    p[i]=n?2*f[i]-p[i]+dt*dt*af:f[i]+dt*(p[i]+.5*dt*af);
   }
  }
  if(obs){
    double a=0,b=0,c=0,d=0,e=0,g=0;
    for(int i=0;i<active;i++){
      double r=i*h,x=r*r*h*pot[i];a+=x;b+=x*r;c+=x*r*r;
      if(r>=160){d+=x;e+=x*r*r;}
      if(r>t*.1)g+=x;
    }
    printf("%.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",t,a,b,c,d,e,g);
  }
  F.f.swap(F.v);
 }
}
