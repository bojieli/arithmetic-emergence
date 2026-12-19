#include <array>
using Q=array<double,25>;
Q add(Q x,Q y,double dt){
 for(int i=0;i<25;i++)x[i]+=dt*y[i];return x;
}
Q acc(Q u,double k){
 Q out;
 for(int j=0;j<5;j++)for(int r=0;r<5;r++){
  int i=j*5+r;
  out[i]=force(u[i])+k*(u[(i+5)%25]+u[(i+20)%25]+u[j*5+(r+j)%5]+u[j*5+(r+5-j)%5]-4*u[i]);
 }
 return out;
}
struct Boost{
 vector<Q> z[2];double k,step;
 Boost(double* q,double lambda,double eps,double k,double step):k(k),step(step){
  for(int s=0;s<2;s++){
   Q x,v;
   for(int i=0;i<25;i++){
    x[i]=1+eps*q[i/5]*cos(B*(i%5));
    v[i]=-eps*q[i/5]*sqrt(1.1+k*lambda)*sin(B*(i%5));
   }
   z[s].push_back(x);
   vel[s]=v;
  }
 }
 Q vel[2];
 Q get(double t){
  int s=t<0;double u=abs(t)/step;int j=floor(u);
  auto& data=z[s];double h=s?-step:step;
  while(int(data.size())<=j+1){
   Q x=data.back(),v=vel[s];
   Q k1=acc(x,k),v2=add(v,k1,h/2),k2=acc(add(x,v,h/2),k),v3=add(v,k2,h/2),k3=acc(add(x,v2,h/2),k),v4=add(v,k3,h),k4=acc(add(x,v3,h),k);
   for(int i=0;i<25;i++){
    x[i]+=h*(v[i]+2*v2[i]+2*v3[i]+v4[i])/6;v[i]+=h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
   }
   data.push_back(x);vel[s]=v;
  }
  Q val;
  for(int i=0;i<25;i++)val[i]=data[j][i]+(u-j)*(data[j+1][i]-data[j][i]);
  return val;
 }
};
