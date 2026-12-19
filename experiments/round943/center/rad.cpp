#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D;
int wt[N];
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

void translate(Row&F,V&B,bool incoming) {
 V a(L),b(L),c(L);
 for(int k=0;k<N;k++){auto a=F.f.data()+k*L;auto out=B.data()+k*L;
 for(int i=1;i<L;i++){
  b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
  c[i]=c[i-1]+.5*((i-1.)*(i-1)*(i-1)*a[i-1]+double(i)*i*i*a[i]);
 }
 auto I=[&](double x,double K,double sign){
  int i=int(x);if(i>=L-1)return K*b[L-1]+sign*c[L-1];
  double y=x-i;
  double v=i*a[i]*(K+sign*i*i),w=(i+1)*a[i+1]*(K+sign*(i+1)*(i+1));
  return K*b[i]+sign*c[i]+y*(v+.5*y*(w-v));
 };
 auto deriv=[&](int j){return (8*(a[j+1]-a[j-1])-a[j+2]+a[j-2])/(12*h);};out[0]=deriv(int(D))*(1-D+int(D))+deriv(int(D)+1)*(D-int(D));
 for(int i=1;i<L;i++){
  double K=incoming?(-D*D-i*i):(i*i-D*D);
  double sign=incoming?1:-1;
  out[i]=(I(D+i,K,sign)-I(abs(D-i),K,sign))/(4*D*D*i)*(incoming?3./(h*i*i):h);
 }
}
}
void evolve(Row&F,Row&Y,V&B,int n,bool dipole) {
 static V u(N*L),m(N*L),v(N*L),w(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j];u[j]=x*(2+x);v[j]=(1+x)*(Y.f[j]+B[j]);
 }
 graph(u,m);graph(v,w);static V ref(N*L);graph(B,ref);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*m[j]*(Y.f[j]+B[j])+x*w[j]-ref[j];
 }
 F.step(u,n);if(dipole)step5(Y,v,n);else Y.step(v,n);
}

int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row S;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&S.f,&S.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),m(N*L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){
   for(int k=0;k<N;k++)fwrite(S.f.data()+k*L,8,ceil(12/h)+1,stdout);
  }
  for(int j=0;j<N*L;j++)u[j]=S.f[j]*(2+S.f[j]);
  graph(u,m);
  for(int j=0;j<N*L;j++)u[j]=.5*(1+S.f[j])*m[j];
  S.step(u,n);
 }
}
