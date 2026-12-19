#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
#include <algorithm>
int wt[N];
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row F;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 if(fread(wt,4,N,stdin)!=N)return 3;
 V u(N*L),m(N*L);
 int stride=lround(.4/dt);
 for(int n=0;n<=lround(T/dt);n++){
  for(int j=0;j<N*L;j++)u[j]=F.f[j]*(2+F.f[j]);
  graph(u,m);
  bool obs=n%stride==0 && n;
  V data(obs?10*L:0);
  for(int k=0;k<N;k++){
   double w=wt[k]/125.;
   auto p=F.f.data()+k*L;
   for(int i=0;i<L;i++){
    int j=k*L+i;
    double v=u[j]*m[j]/8;
    u[j]=.5*(1+p[i])*m[j];
    if(!obs || !i || i>=L-2)continue;
    double r=(8*(p[i+1]-p[i-1])-p[i+2]+p[abs(i-2)])/(12*h);
    double t=(p[i]-F.v[j])/dt+.5*dt*(lap(p,i)-u[j]);
    double z[]={u[j],v,t*t,r*r,t*r,t,r,p[i]*p[i],p[i]*t,p[i]*r};
    for(int l=0;l<10;l++)data[l*L+i]+=w*z[l];
   }
  }
  if(obs)fwrite(data.data(),8,data.size(),stdout);
  F.step(u,n);
 }
}
