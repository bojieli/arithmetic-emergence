#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D,width,mid,endtime;
int wt[N];
int main(int argc,char**argv){
 width=atof(argv[5]);mid=225+width/2;endtime=225+width;
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),nr=ceil(64/h)+1;
 Row F,P;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 if(fread(wt,4,N,stdin)!=N)return 3;
 V u(N*L),v(N*L),w(N*L),m(N*L),b(N*L),e(N*L),inc(L);
 for(int n=0;n<=lround(T/dt);n++){

  for(int j=0;j<N*L;j++)u[j]=F.f[j]*(2+F.f[j]);
  graph(u,m);
  for(int j=0;j<N*L;j++)u[j]=.5*(1+F.f[j])*m[j];
  if(n%lround(.2/dt)==0){
    double a[4]={};
    for(int k=0;k<N;k++)for(int i=0;i<4;i++)a[i]-=wt[k]/125.*(150+50*i)*F.f[k*L+lround((150+50*i)/h)];
    fwrite(a,8,4,stdout);
  }
  if(n%lround(1./dt)==0){
   for(int i=0;i<L;i++)inc[i]=0;
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)inc[i]+=wt[k]/125.*u[k*L+i];
   fwrite(inc.data(),8,L,stdout);
  }
  F.step(u,n);
 }
}
