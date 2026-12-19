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
double plane(double t,double r){return one(t,r)-2*one(t-210,r)+one(t-420,r);}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),nr=ceil(64/h)+1;
 Row F,P,Y;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),v(N*L),w(N*L),m(N*L),b(N*L),e(N*L),inc(L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(1./dt)==0){
   for(auto p:{&F,&P})for(int k=0;k<N;k++)fwrite(p->f.data()+k*L,8,nr,stdout);
   Y.save();
  }
  for(int i=0;i<L;i++)inc[i]=plane(n*dt,i*h);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i; double x=F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=x*(2+x);v[j]=(1+x)*p;w[j]=(1+x)*Y.f[j]+r*r*p*p/6.;
  }
  graph(u,m);graph(v,b);graph(w,e);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i;double x=1+F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=.5*x*m[j];v[j]=.5*p*m[j]+x*b[j];
   w[j]=.5*Y.f[j]*m[j]+x*e[j]+r*r*p*b[j]/3.;
  }
  F.step(u,n);step5(P,v,n);Y.step(w,n);
 }
}
