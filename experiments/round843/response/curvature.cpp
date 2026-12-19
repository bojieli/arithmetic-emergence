#define main pilot_main
#include "wave.cpp"
#undef main
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),n=atoi(argv[5]);
 vector<Row> fields(2+2*n);
 if(fread(idx,4,625,stdin)!=625)return 1;
 for(int j=0;j<2;j++)for(auto a:{&fields[j].f,&fields[j].v})if(fread(a->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),v(N*L),m(N*L),s(N*L),drive(n*L);
 for(int t=0;t<=lround(T/dt);t++){
  if(fread(drive.data(),8,n*L,stdin)!=size_t(n*L))return 3;
  if(t%lround(1./dt)==0)for(auto &field:fields)field.save();
  for(int j=0;j<2;j++){
   auto&f=fields[j].f;
   for(int i=0;i<N*L;i++)u[i]=f[i]*(2+f[i]);
   graph(u,m);
   for(int d=0;d<n;d++){
    Row&r=fields[2+j*n+d];auto&Y=r.f;auto B=drive.data()+d*L;
    if(d==0){
     for(int k=0;k<N;k++)for(int i=0;i<L;i++){
      int l=i+k*L;u[l]=(1+f[l])*(Y[l]+B[i]);
     }
    }else for(int i=0;i<N*L;i++)u[i]=(1+f[i])*Y[i];
    graph(u,v);
    for(int k=0;k<N;k++)for(int i=0;i<L;i++){
     int l=i+k*L;
     s[l]=.5*m[l]*(Y[l]+(d==0?B[i]:-B[i]*(1+f[l])))+(1+f[l])*v[l];
    }
    r.step(s,t);
   }
   for(int i=0;i<N*L;i++)s[i]=.5*(1+f[i])*m[i];
   fields[j].step(s,t);
  }
 }
}
