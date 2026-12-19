#define main pilot_main
#include "../../round843/response/wave.cpp"
#undef main
// Y_l=1/r radial amplitude uses 5D radial Laplacian
void step5(Row& x,const V&s,int t){
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=lap(p,i);
   if(!i)d*=5./3.;
   else d+=(16*(p[i+1]-p[i-1])-2*(p[i+2]-p[abs(i-2)]))/(12*h*h*i);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}
void power(Row&x,int nb){
 for(int i=0;i<nb;i++){
  double p=0;
  for(int j=0;j<25;j++){
   double a=0,b=0;
   for(int k=0;k<5;k++){
    a+=x.f[(5*j+k)*L+i]*cos(4*M_PI*k/5);
    b+=x.f[(5*j+k)*L+i]*sin(4*M_PI*k/5);
   }
   fwrite(&a,8,1,stdout);fwrite(&b,8,1,stdout);
  }
 }
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 double D=atof(argv[5])/.712768189823743;
 Row F,Y;
 if(fread(idx,4,625,stdin)!=625)return 1;
 for(auto a:{&F.f,&F.v})if(fread(a->data(),8,N*L,stdin)!=size_t(N*L))return 2;
 V u(N*L),v(N*L),m(N*L),s(N*L),drive(L);
 int size=lround((T+2*L*h)/dt)+1;
 V A(size),I(size);
 if(fread(A.data(),8,size,stdin)!=size_t(size)||fread(I.data(),8,size,stdin)!=size_t(size))return 3;
 int stride=lround(h/dt);
 for(int t=0;t<=lround(T/dt);t++){
  if(t%lround(1./dt)==0){
   int j=int(D/h);double a=D/h-j,ret=0;
   for(int k=0;k<N;k++)ret-=D*((1-a)*Y.f[k*L+j]+a*Y.f[k*L+j+1])/N;
   fwrite(&ret,8,1,stdout);
  }
  int mid=t+L*stride;
  drive[0]=0;
  for(int i=1;i<L;i++){
   double r=i*h;int l=mid-i*stride,b=mid+i*stride;
   drive[i]=1.5*(A[b]+A[l]-(I[b]-I[l])/r)/(r*r);
  }
  auto&f=F.f;
  for(int i=0;i<N*L;i++)u[i]=f[i]*(2+f[i]);
  graph(u,m);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int l=i+k*L;u[l]=(1+f[l])*(Y.f[l]+drive[i]);
  }
  graph(u,v);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int l=i+k*L;s[l]=.5*m[l]*(Y.f[l]+drive[i])+(1+f[l])*v[l];
  }
  step5(Y,s,t);
  for(int i=0;i<N*L;i++)s[i]=.5*(1+f[i])*m[i];
  F.step(s,t);
 }
 return 0;
}
