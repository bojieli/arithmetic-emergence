#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double scale, width,lower,upper;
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
 if(x<=lower)return 0;
 if(x>=upper)return x-240*scale;
 double u=(x-lower)/width;
 return width*u*u*u*u*(2.5+u*(-3+u));
}
double H(double x){
 if(x<=lower)return 0;
 if(x>=upper)return .5*(x-240*scale)*(x-240*scale)+width*width/56.;
 double u=(x-lower)/width;
 return width*width*u*u*u*u*u*(.5+u*(-.5+u/7));
}
double one(double t,double r){
 if(t+r<=lower||t-r>=upper)return 0;
 if(!r){double u=(t-lower)/width;return -30./width*u*u*(1-u)*(1-u);}
 return -1.5*(A(t+r)+A(t-r)-(H(t+r)-H(t-r))/r)/(r*r);
}

void step9(Row& x,const V&s,int t){
 static V lo,hi;
 if(lo.empty()){
  lo.resize(L);hi.resize(L);
  for(int i=0;i<L;i++){
   double ratio=fmax(0.,(i-.5)/(i+.5));
   hi[i]=9/((i+.5)*(1-pow(ratio,9))*h*h);
   lo[i]=hi[i]*pow(ratio,8);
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
 if(t+r<=lower||t-r>=upper)return 0;
 // Rodrigues formula gives an integral of the third derivative, with compact support in mu
 const double x[]={-0.906179845938664,-0.5384693101056831,0.0,0.5384693101056831,0.906179845938664},w[]={0.2369268850561894,0.47862867049936625,0.5688888888888886,0.47862867049936625,0.2369268850561894};
 double lo=r?max(-1.,(lower-t)/r):-1.,hi=r?min(1.,(upper-t)/r):1.,s=0;
 for(int k=0;k<5;k++){
  double mu=.5*(hi+lo+x[k]*(hi-lo)),q=1-mu*mu,u=(t+r*mu-lower)/width;
  s+=w[k]*q*q*q*(1-6*u+6*u*u);
 }
 return -7./96*.5*(hi-lo)*60./(width*width*width)*s;
}
double plane(double t,double r){return one(t,r)-2*one(t-210*scale,r)+one(t-420*scale,r);}
double plane3(double t,double r){return three(t,r)-2*three(t-210*scale,r)+three(t-420*scale,r);}
constexpr int ell=5;
void step13(Row& x,const V&s,int t){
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
double five(double t,double r){
 if(t+r<=lower||t-r>=upper)return 0;
 if(!r || (t-r>=lower&&t+r<=upper && ell>5))return 0.;
 const double x[]={-0.9681602395076261,-0.8360311073266358,-0.6133714327005904,-0.3242534234038089,0.0,0.3242534234038089,0.6133714327005904,0.8360311073266358,0.9681602395076261},w[]={0.08127438836157368,0.18064816069485742,0.26061069640293555,0.3123470770400032,0.3302393550012601,0.3123470770400032,0.26061069640293555,0.18064816069485742,0.08127438836157368};
 double lo=max(-1.,(lower-t)/r),hi=min(1.,(upper-t)/r),s=0;
 for(int k=0;k<9;k++){
  double mu=.5*(hi+lo+x[k]*(hi-lo)),q=1-mu*mu,u=(t+r*mu-lower)/width;
  s+=w[k]*q*q*q*(1-6*u+6*u*u)*((((0.*mu+(11.25))*mu+(0.0))*mu+(-1.2500000000000002)));
 }
 return -(2*ell+1.)/(16*ell*(ell-1)*(ell-2))*.5*(hi-lo)*60./(width*width*width)*s*pow(r,3-ell);
}
double plane5(double t,double r){return five(t,r)-2*five(t-210*scale,r)+five(t-420*scale,r);}
int main(int argc,char**argv){
 scale=atof(argv[6]);width=atof(argv[5]);lower=240*scale-width/2;upper=240*scale+width/2;
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),nr=ceil(64/h)+1;
 Row F,P,Y,J,K;V q5(N*L),m5(N*L),i5(L);V q3(N*L),m3(N*L),i3(L);
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),v(N*L),w(N*L),m(N*L),b(N*L),e(N*L),inc(L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){
   for(auto p:{&F,&P,&J,&K})for(int k=0;k<N;k++)fwrite(p->f.data()+k*L,8,nr,stdout);
   Y.save(); double grad=plane(n*dt,0);fwrite(&grad,8,1,stdout);
  }
  for(int i=0;i<L;i++){inc[i]=plane(n*dt,i*h);i3[i]=plane3(n*dt,i*h);i5[i]=plane5(n*dt,i*h);}
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i; double x=F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=x*(2+x);double p3=J.f[j]+i3[i];q3[j]=(1+x)*p3;double p5=K.f[j]+i5[i];q5[j]=(1+x)*p5;v[j]=(1+x)*p;w[j]=(1+x)*Y.f[j]+r*r*p*p/6.+pow(r,6)*p3*p3/14.+pow(r,10)*p5*p5/22.;
  }
  graph(u,m);graph(v,b);graph(w,e);graph(q3,m3);graph(q5,m5);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i;double x=1+F.f[j],p=P.f[j]+inc[i],r=i*h;
   double p3=J.f[j]+i3[i];q3[j]=.5*p3*m[j]+x*m3[j];double p5=K.f[j]+i5[i];q5[j]=.5*p5*m[j]+x*m5[j];u[j]=.5*x*m[j];v[j]=.5*p*m[j]+x*b[j];
   w[j]=.5*Y.f[j]*m[j]+x*e[j]+r*r*p*b[j]/3.+pow(r,6)*p3*m3[j]/7.+pow(r,10)*p5*m5[j]/11.;
  }
  F.step(u,n);step5(P,v,n);Y.step(w,n);step9(J,q3,n);step13(K,q5,n);
 }
}
