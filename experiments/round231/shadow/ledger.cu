#include "common.cuh"
#include "local.cuh"
#include "spectral.cuh"
#include "shadow.cuh"
template<class T>struct Buffer{
 T*temp,*device;vector<T> host;
 void alloc(int nb,int n){
  host.resize(n);OK(cudaMalloc(&temp,sizeof(T)*nb));OK(cudaMalloc(&device,sizeof(T)*n));
 }
 void finish(int nb,int j){collapse<<<1,256>>>(nb,temp,device+j);}
 void read(){
  OK(cudaMemcpy(host.data(),device,host.size()*sizeof(T),cudaMemcpyDeviceToHost));
  OK(cudaFree(temp));OK(cudaFree(device));
 }
};
int main(){
 int count;OK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 cout<<setprecision(17);
 Transfer f;double e[4];for(double&x:f.f)cin>>x;for(double&x:e)cin>>x;
 int id,T;Config c={};
 while(cin>>id>>c.n>>c.M>>c.W>>T>>c.full>>c.gamma>>c.width>>c.sx>>c.amp>>c.source>>c.bx){
  for(auto&r:c.modes){cin>>r.q>>r.v>>r.a>>r.b;for(double&t:r.cell)cin>>t;}
  int N=c.M*c.W,nb=(N+255)/256,stride=4*c.n,steps=stride*T;
  c.K=K0/(c.n*c.n);c.H=1+K0-c.K;c.h=.2/c.n;
  c.drive=0;c.filter=1;c.kin=c.pot=0.;
  for(int i=0;i<4;i++){c.kin+=.25/(e[i]*e[(i+3)%4]);c.pot+=.25*e[i]*e[i];}
  History a={};Mid m;m.allocate(N);Z*mid=m.q;double*filter=m.s;Coeff coeff=coefficients(e[0]);
  for(Z**x:{&a.u,&a.p,&a.s})OK(cudaMalloc(x,sizeof(Z)*N));
  for(double**x:{&a.m,&a.prev,&a.force,&a.future})OK(cudaMalloc(x,sizeof(double)*N));
  unsigned long long *peaks;unsigned char*zone;
  OK(cudaMalloc(&peaks,16));OK(cudaMemset(peaks,0,16));OK(cudaMalloc(&zone,N));
  Buffer<Angular> ang;Buffer<Mean> mean;Buffer<Interaction> storedU;
  ang.alloc(nb,steps+1);mean.alloc(nb,steps+1);storedU.alloc(nb,T+1);
  Buffer<ShadowA> shA;Buffer<ShadowM> shM;shA.alloc(nb,T+1);shM.alloc(nb,T+1);Detector D;D.setup(c,nb,T+1);
  launch<<<nb,256>>>(c,a,zone);
  for(int t=0;t<=steps;t++){
   double pre=e[(t+3)%4],cur=e[t%4],post=e[(t+1)%4];
   fields<<<nb,256>>>(c,cur,a.m,a.u,a.s,peaks);
   if(t%stride==0){
     D.observe(c,a,f,nb,t/stride);
     pack<<<nb,256>>>(c,a,m,e[0]);
     if(c.full)angularG<true><<<nb,256>>>(c,a,m,coeff,shA.temp);
     else angularG<false><<<nb,256>>>(c,a,m,coeff,shA.temp);
     shA.finish(nb,t/stride);
     neutralG<<<nb,256>>>(c,a,m,coeff,shM.temp);
     shM.finish(nb,t/stride);
     if(c.full)stored<true><<<nb,256>>>(c,a,mid,filter,e[0],storedU.temp);
     else stored<false><<<nb,256>>>(c,a,mid,filter,e[0],storedU.temp);
     storedU.finish(nb,t/stride);
   }
   if(c.full)advance<true><<<nb,256>>>(c,f.f[t%4],pre,cur,post,a,ang.temp);
   else advance<false><<<nb,256>>>(c,f.f[t%4],pre,cur,post,a,ang.temp);
   ang.finish(nb,t);
   neutral<<<nb,256>>>(c,f.f[t%4],pre,cur,post,a,zone,mean.temp);
   mean.finish(nb,t);
   swap(a.u,a.p);swap(a.prev,a.m);swap(a.m,a.future);
  }
  OK(cudaGetLastError());OK(cudaDeviceSynchronize());
  vector<Spectrum> spec(3*(T+1));double bounds[2];
  OK(cudaMemcpy(spec.data(),D.out,sizeof(Spectrum)*spec.size(),cudaMemcpyDeviceToHost));
  OK(cudaMemcpy(bounds,peaks,16,cudaMemcpyDeviceToHost));
  shA.read();shM.read();ang.read();mean.read();storedU.read();
  cout<<"BEGIN "<<id<<" "<<steps+1<<"\n";
  for(int t=0;t<=steps;t++){
   cout<<id<<" "<<t;
   for(double x:ang.host[t].v)cout<<" "<<x;
   for(double x:mean.host[t].v)cout<<" "<<x;
   if(t%stride==0){
      for(double x:shA.host[t/stride].v)cout<<" "<<x;for(double x:shM.host[t/stride].v)cout<<" "<<x;
      for(double x:bounds)cout<<" "<<x;
      for(double x:storedU.host[t/stride].v)cout<<" "<<x;
      for(int r=0;r<3;r++)for(double x:spec[3*(t/stride)+r].v)cout<<" "<<x;
   }
   cout<<"\n";
  }
  cout<<"END "<<id<<"\n"<<flush;
  D.close();m.close();
  for(auto x:{a.u,a.p,a.s})OK(cudaFree(x));
  for(auto x:{a.m,a.prev,a.force,a.future})OK(cudaFree(x));
  OK(cudaFree(peaks));OK(cudaFree(zone));
  cerr<<id<<" complete\n";
 }
}
