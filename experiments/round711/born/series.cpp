#define SERIES
#include "transfer.cpp"
#undef main
int main(){
 int D=280;double h=.1,dt=h/4;
 int n=lround(4*D/h),end=lround((D+20)/dt),stride=lround(.1/dt),j=n*3/4+2;
 for(int k=0;k<=5;k++){
  double e=ldexp(.03,-k);
  vector<Triple> rec;
  for(int i=0;i<3;i++)rec.emplace_back(n);
  for(int i=0;i<n;i++){
   for(int l=0;l<3;l++){
    auto &f=rec[l];int r=i+2;
    f.init(r,e*bump(i*h-3*D));double s=(l==0?0.:l==1?1.:-1.)*e*bump(i*h-2*D);
    f.x.a[r]+=s;f.y.a[r]+=.30901699437494745*s;f.z.a[r]-=.80901699437494745*s;
   }
  }
  for(int t=0;t<=end;t++){
   if(t%stride==0 && t*dt>=D)printf("%d %.1f %.14g %.14g %.14g\n",k,t*dt,rec[0].read(j),.5*(rec[1].read(j)+rec[2].read(j))-rec[0].read(j),.5*(rec[1].read(j)-rec[2].read(j)));
   for(auto& f:rec){
    f.prep(h);
    for(int i=2;i<n+2;i++){double z[3];f.force(i,0.,z);f.push(i,z);}
    f.finish(t,dt);
   }
  }
 }
}
