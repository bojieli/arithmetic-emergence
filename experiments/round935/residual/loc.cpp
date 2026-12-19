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

void dip(Row&F,V&B,bool incoming) {
 V a(L),b(L),c(L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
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
 B[0]=incoming?0:-D*h*(a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]));
 for(int i=1;i<L;i++){
  double K=incoming?(-D*D-i*i):(i*i-D*D);
  double sign=incoming?1:-1;
  B[i]=(I(D+i,K,sign)-I(abs(D-i),K,sign))/(4*D*D*i)*(incoming?3./(h*i*i):h);
 }
}
void translate(Row&F, V&B) {
 V a(L),b(L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 for(int i=1;i<L;i++)b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
 auto I=[&](double x){
  int i=int(x);if(i>=L-1)return b[L-1];
  double y=x-i;
  return b[i]+y*(i*a[i]+.5*y*((i+1)*a[i+1]-i*a[i]));
 };
 B[0]=a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]);
 for(int i=1;i<L;i++)B[i]=(I(D+i)-I(abs(D-i)))/(2*D*i);
}
void project(Row&F,V&B,bool full){
 V a(L),b(L);
 if(!full)for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 for(int k=0;k<(full?N:1);k++){
  if(full)copy(F.f.begin()+k*L,F.f.begin()+(k+1)*L,a.begin());
 for(int i=1;i<L;i++)b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
 auto I=[&](double x){
  int i=int(x);if(i>=L-1)return b[L-1];
  double y=x-i;
  return b[i]+y*(i*a[i]+.5*y*((i+1)*a[i+1]-i*a[i]));
 };
 B[k*L]=a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]);
 for(int i=1;i<L;i++)B[k*L+i]=(I(D+i)-I(abs(D-i)))/(2*D*i);
}
 if(!full)for(int k=1;k<N;k++)copy(B.begin(),B.begin()+L,B.begin()+k*L);
}
void receiver(Row&F,Row&Y,V&B,int n){
 static V u(N*L),m(N*L),v(N*L),w(N*L),q(N*L),p(N*L);
 for(int j=0;j<N*L;j++){
  double x=F.f[j],y=x+Y.f[j]+B[j];u[j]=x*(2+x);v[j]=y*(2+y);q[j]=B[j]*(2+B[j]);
 }
 graph(u,m);graph(v,w);graph(q,p);
 for(int j=0;j<N*L;j++){
  double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*(x+Y.f[j]+B[j])-u[j]-.5*p[j]*(1+B[j]);
 }
 F.step(u,n);Y.step(v,n);
}
void plain(Row&F,Row&Y,V&B,int n) {
 static V u(N*L),m(N*L),v(N*L),w(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j],y=x+Y.f[j]+B[i];u[j]=x*(2+x);v[j]=y*(2+y);
 }
 graph(u,m);graph(v,w);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*(x+Y.f[j]+B[i])-u[j];
 }
 F.step(u,n);Y.step(v,n);
}
void source(Row&S,Row&Y,Row&P,V&B,V&A,int n,int model){
 static V u(N*L),m(N*L),v(N*L),w(N*L),f(N*L),g(N*L),q(N*L),d(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=S.f[j],y=x+Y.f[j]+B[i],p=P.f[j]+A[i];
  u[j]=x*(2+x);v[j]=y*(2+y);f[j]=(1+y)*p;q[j]=p*p;
 }
 graph(u,m);graph(v,w);graph(f,g);
 if(model>=2)graph(q,d);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+S.f[j],y=x+Y.f[j]+B[i],p=P.f[j]+A[i],r=h*i;
  double e=model>=2?r*r:0;
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*y-u[j]+e/6*(d[j]*y+2*g[j]*p);
  f[j]=.5*w[j]*p+g[j]*y+.3*e*d[j]*p;
 }
 S.step(u,n);Y.step(v,n);step5(P,f,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 D=atof(argv[5])/.712768189823743/h;
 int model=atoi(argv[6]);
 Row S,R,Y,P,Z;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V B(L),A(L),C(L),U(L),V1(L),back(N*L);
 for(int n=0;n<=lround(T/dt);n++){
  translate(R,B);project(S,back,true);translate(S,C);
  for(int i=0;i<L;i++){
    double q=fmin(1.,fmax(0.,(atof(argv[7])+8-i*h*.712768189823743)/16));
    double m=q*q*q*(10+q*(-15+6*q));
    for(int k=0;k<N;k++)back[k*L+i]=C[i]+m*(back[k*L+i]-C[i]);
  }
  if(model>=0)translate(Y,U);
  if(model>=1){dip(R,A,true);dip(P,V1,false);}
  for(int k=0;k<N;k++)for(int i=0;i<L;i++)back[k*L+i]+=U[i]+V1[i];
  if(n%lround(1./dt)==0){
   R.save();Z.save();
   for(int k=0;k<N;k++)fwrite(back.data()+k*L,8,1,stdout);
  }
  if(model>=1)source(S,Y,P,B,A,n,model);else plain(S,Y,B,n);
  receiver(R,Z,back,n);
 }
}
