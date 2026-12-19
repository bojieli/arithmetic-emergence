#define main original_main
#include "../../round843/response/wave.cpp"
#undef main
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row F;
 if(fread(idx,4,625,stdin)!=625)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=size_t(N*L))return 2;
 V u(N*L),m(N*L),s(N*L),y(L);
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(1./dt)==0){
   fill(y.begin(),y.end(),0);
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)y[i]+=F.f[k*L+i]/N;
   fwrite(y.data(),8,L,stdout);
  }
  for(int i=0;i<N*L;i++)u[i]=F.f[i]*(2+F.f[i]);
  graph(u,m);
  for(int i=0;i<N*L;i++)s[i]=.5*(1+F.f[i])*m[i];
  F.step(s,t);
 }
}
