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

double A(double x){
 if(x<=180)return 0;
 if(x>=300)return x-240;
 double u=(x-180)/120;
 return 120*u*u*u*u*(2.5+u*(-3+u));
}
double H(double x){
 if(x<=180)return 0;
 if(x>=300)return .5*(x-240)*(x-240)+120.*120./56.;
 double u=(x-180)/120;
 return 120*120*u*u*u*u*u*(.5+u*(-.5+u/7));
}
double one(double t,double r){
 if(t+r<=180||t-r>=300)return 0;
 if(!r){double u=(t-180)/120;return -30./120.*u*u*(1-u)*(1-u);}
 return -1.5*(A(t+r)+A(t-r)-(H(t+r)-H(t-r))/r)/(r*r);
}

constexpr int ell=5;
void step9(Row& x,const V&s,int t){
 static V lo,hi;
 if(lo.empty()){
  lo.resize(L);hi.resize(L);
  for(int i=0;i<L;i++){
   double ratio=fmax(0.,(i-.5)/(i+.5));
   hi[i]=(2*ell+3)/((i+.5)*(1-pow(ratio,2*ell+3))*h*h);
   lo[i]=hi[i]*pow(ratio,2*ell+2);
  }
 }
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=hi[i]*(p[i+1]-p[i])+lo[i]*(p[abs(i-1)]-p[i]);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}
double three(double t,double r){
 if(t+r<=180||t-r>=300)return 0;
 if(!r || (t-r>=180&&t+r<=300 && ell>5))return 0.;
 const double x[]={-0.9681602395076261,-0.8360311073266358,-0.6133714327005904,-0.3242534234038089,0.0,0.3242534234038089,0.6133714327005904,0.8360311073266358,0.9681602395076261},w[]={0.08127438836157368,0.18064816069485742,0.26061069640293555,0.3123470770400032,0.3302393550012601,0.3123470770400032,0.26061069640293555,0.18064816069485742,0.08127438836157368};
 double lo=max(-1.,(180-t)/r),hi=min(1.,(300-t)/r),s=0;
 for(int k=0;k<9;k++){
  double mu=.5*(hi+lo+x[k]*(hi-lo)),q=1-mu*mu,u=(t+r*mu-180)/120;
  s+=w[k]*q*q*q*(1-6*u+6*u*u)*((((0.*mu+(11.25))*mu+(0.0))*mu+(-1.2500000000000002)));
 }
 return -(2*ell+1.)/(16*ell*(ell-1)*(ell-2))*.5*(hi-lo)*60./(120.*120*120)*s*pow(r,3-ell);
}
double plane3(double t,double r){return three(t,r)-2*three(t-210,r)+three(t-420,r);}
double plane(double t,double r){return one(t,r)-2*one(t-210,r)+one(t-420,r);}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),nr=ceil(64/h)+1;
 Row F,P,Y,J;V q3(N*L),m3(N*L),i3(L);
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),v(N*L),w(N*L),m(N*L),b(N*L),e(N*L),inc(L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){
   for(auto p:{&F,&P,&J})for(int k=0;k<N;k++)fwrite(p->f.data()+k*L,8,nr,stdout);
   Y.save();
  }
  for(int i=0;i<L;i++){inc[i]=plane(n*dt,i*h);i3[i]=plane3(n*dt,i*h);}
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i; double x=F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=x*(2+x);double p3=J.f[j]+i3[i];q3[j]=(1+x)*p3;v[j]=(1+x)*p;w[j]=(1+x)*Y.f[j]+r*r*p*p/6.+pow(r,2*ell)*p3*p3/(4*ell+2);
  }
  graph(u,m);graph(v,b);graph(w,e);graph(q3,m3);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i;double x=1+F.f[j],p=P.f[j]+inc[i],r=i*h;
   double p3=J.f[j]+i3[i];q3[j]=.5*p3*m[j]+x*m3[j];u[j]=.5*x*m[j];v[j]=.5*p*m[j]+x*b[j];
   w[j]=.5*Y.f[j]*m[j]+x*e[j]+r*r*p*b[j]/3.+pow(r,2*ell)*p3*m3[j]/(2*ell+1);
  }
  F.step(u,n);step5(P,v,n);Y.step(w,n);step9(J,q3,n);
 }
}
