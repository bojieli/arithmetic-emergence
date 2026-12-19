#define main previous
#include "../../../round858/memory/foldbase.cpp"
#undef main
double D;V gate;
int wt[N];
void step5(Row& x,const V&s,int t){
 static V plus(L),minus(L);
 if(!t)for(int i=0;i<L;i++){
  double lo=max(0.,i-.5),hi=i+.5;
  double scale=7/((pow(hi,7)-pow(lo,7))*h*h);
  plus[i]=scale*pow(hi,6);minus[i]=scale*pow(lo,6);
 }
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=plus[i]*(p[i+1]-p[i])+minus[i]*(p[abs(i-1)]-p[i]);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}

void translate(Row&F,V&B,bool incoming) {
 V a(L),b(L),c(L),e(L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 double shift=incoming?D*D:0;
 // Integrate by exact moments of a piecewise linear field using Gauss nodes.
 auto add=[&](int i,double w,double &p,double &q,double &u){
  for(double z:{.1127016653792583,.5,.8872983346207417}){
   double f=z*w,r=i+f,x=r*r-shift;
   double y=(z==.5?4./9.:5./18.)*w*r*(a[i]+f*(a[i+1]-a[i]));
   p+=y;q+=x*y;u+=x*x*y;
  }
 };
 for(int i=1;i<L;i++){
  b[i]=b[i-1];c[i]=c[i-1];e[i]=e[i-1];
  add(i-1,1,b[i],c[i],e[i]);
 }
 auto integ=[&](double r,double K,double m){
  int j=min(L-1,int(r));
  double p=b[j],q=c[j],u=e[j];
  if(j<L-1)add(j,r-j,p,q,u);
  return 3*(u-2*K*q+K*K*p)-m*(incoming?p:q);
 };
 auto at=[&](int j){return incoming?(a[j+1]-2*a[j]+a[j-1]-(a[j+1]-a[j-1])/(2*j))/(3*h*h):D*D*h*h*a[j];};
 int j=int(D);B[0]=at(j)+(D-j)*(at(j+1)-at(j));
 for(int i=1;i<L;i++){
  double K=double(i)*i-(incoming?0:D*D),m=4*D*D*(incoming?double(i)*i:1);
  B[i]=(integ(D+i,K,m)-integ(abs(D-i),K,m))/(4*D*i*m)*(incoming?5./(h*h*i*i):h*h);
 }
}
void evolve(Row&F,Row&Y,V&B,int n,bool dipole) {
 static V u(N*L),m(N*L),v(N*L),w(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j];u[j]=x*(2+x);v[j]=(1+x)*(Y.f[j]+B[i]);
 }
 graph(u,m);graph(v,w);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*m[j]*(Y.f[j]+B[i])+x*w[j];
 }
 if(dipole){
  static V freeforce(N*L);
  graph(Y.f,freeforce);
  for(int j=0;j<N*L;j++)v[j]+=gate[j%L]*(freeforce[j]-v[j]);
 }
 F.step(u,n);if(dipole)step5(Y,v,n);else Y.step(v,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 D=atof(argv[5])/.712768189823743/h;
 gate.resize(L);
 for(int i=0;i<L;i++){
  double w=min(1.,max(0.,(atof(getenv("MASK"))+8-i*h*.712768189823743)/16));
  gate[i]=w*w*w*(10+w*(-15+6*w));
 }
 Row S,R,Y,Z;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V B(L),C(L);
 for(int n=0;n<=lround(T/dt);n++){
  translate(R,B,true);translate(Y,C,false);
  if(n%lround(1./dt)==0){
   R.save();Z.save();S.save();Y.save();fwrite(B.data(),8,1,stdout);fwrite(C.data(),8,1,stdout);
  }
  evolve(S,Y,B,n,true);evolve(R,Z,C,n,false);
 }
}
