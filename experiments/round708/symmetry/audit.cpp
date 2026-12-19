#include<vector>
#include<cmath>
#include<cstdio>
#include<cstdlib>
#include<algorithm>
using namespace std;
// Truncated first three moments of a compact pulse, density proportional to (1-x²)^4.
double moment(double x,int j){
 x=clamp(x,-1.,1.);
 double z=pow(x,j+1),a=0; int b[]={1,-4,6,-4,1};
 for(int k=0;k<5;k++){a+=z*b[k]/(2*k+j+1);z*=x*x;}
 return a*315/256.;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]),width=atof(argv[3]);
 int C=atoi(argv[4]),n=lround(1140/h)+1,L=n*C;
 vector<int> ids(5*C);vector<double> u(L),v(L),d(L),e(L),b(L),c(L),inc(n),drive(n);
 if(fread(ids.data(),4,5*C,stdin)!=5*C||fread(u.data(),8,L,stdin)!=L||fread(v.data(),8,L,stdin)!=L)return 1;
 double speed=atof(argv[5]),s2=speed*speed;
 vector<double> m0(n),m1(n),md(n),b0(n),b1(n);
 double lower=1,upper=1,ratio=1.; int end=lround(820/dt);
 for(int it=0;it<=end;it++){
  for(int i=0;i<n-2;i++){
   double lo=1.e20,ss=0;
   for(int j=0;j<C;j++){
     const double *x=u.data()+n*j;
     double X=1+(i?x[i]/(i*h):(1.5*x[1]-.3*x[2]+x[3]/30)/h);
     lo=min(lo,X);upper=max(upper,X);
     ss+=X*X/C;
   }
   lower=min(lo,lower);ratio=min(ratio,lo/sqrt(ss));
  }
  if(it==0&&width<0)for(int j=0;j<C;j++)for(int i=1;i<n-2;i++)d[j*n+i]=-i*h*v[j*n+i]/s2;
  bool read=it%lround(.5/dt)==0;
  double t=it*dt,tt=260+width-t;
  int last=n-2;
  if(width>0)for(int i=1;i<last;i++){
   double r=i*h;
   if(abs(tt)>=r+width){inc[i]=drive[i]=0;continue;}
   double a=(-r-tt)/width,f=(r-tt)/width;
   auto M=[&](int j){return moment(f,j)-moment(a,j);};
   double m=M(0);
   inc[i]=-.75*(m*(r*r-tt*tt)-2*tt*width*M(1)-width*width*M(2))/r;
   drive[i]=.5*m/r;
  }
  vector<double> stats(read?18*n:0);
  fill(m0.begin(),m0.end(),0.);
  fill(m1.begin(),m1.end(),0.);
  for(int j=0;j<C;j++)for(int i=1;i<last;i++){
    int l=j*n+i;double R=i*h;
    m0[i]+=u[l]/C; m1[i]+=d[l]/C;
    b[l]=u[l]*(2+u[l]/R);
    c[l]=2*(d[l]+inc[i])*(1+u[l]/R);
  }
  for(int i=1;i<last;i++){
   double R=h*i;
   double ax=i>1?m0[i-2]:-m0[i],ay=i>1?m1[i-2]:m1[i];
   md[i]=(8*(m1[i+1]-m1[i-1])+ay-m1[i+2])/(12*h)+m1[i]/R;

   b0[i]=(16*(m0[i-1]+m0[i+1])-ax-m0[i+2]-30*m0[i])/(12*h*h);
   b1[i]=(16*(m1[i-1]+m1[i+1])-ay-m1[i+2]-30*m1[i])/(12*h*h)-2*m1[i]/(R*R);
  }
  for(int j=0;j<C;j++){
   auto m=ids.data()+j*5;
   double *x=u.data()+j*n,*y=d.data()+j*n;
   double *p=v.data()+j*n,*q=e.data()+j*n;
   auto g=[&](const vector<double>&a,int i){
    return (4*a[m[0]*n+i]-a[m[1]*n+i]-a[m[2]*n+i]-a[m[3]*n+i]-a[m[4]*n+i])/16;
   };
   for(int i=1;i<last;i++){
    double R=h*i,ax=i>1?x[i-2]:-x[i],ay=i>1?y[i-2]:y[i];
    double l=(16*(x[i-1]+x[i+1])-ax-x[i+2]-30*x[i])/(12*h*h);
    double k=(16*(y[i-1]+y[i+1])-ay-y[i+2]-30*y[i])/(12*h*h);
    double w=g(b,i),X=1+x[i]/R,F=X*w;
    double a=s2*l+(1-s2)*b0[i]-F,A=s2*(k-2*y[i]/(R*R))+(1-s2)*b1[i]-X*g(c,i)-(y[i]+inc[i])*w/R;
    if(!it&&width<0)q[i]=-R*a/s2-((8*(x[i+1]-x[i-1])+ax-x[i+2])/(12*h)-x[i]/R);
    if(read){
     double P=it?(x[i]-p[i])/dt+.5*dt*a:p[i];
     double Q=it?(y[i]-q[i])/dt+.5*dt*A:q[i];
     double G=(8*(x[i+1]-x[i-1])+ax-x[i+2])/(12*h)-x[i]/R;
     double D=(8*(y[i+1]-y[i-1])+ay-y[i+2])/(12*h)+y[i]/R;
     double *s=stats.data()+i*18;
     s[0]+=x[i];s[1]+=y[i];s[2]+=x[i]*x[i];s[3]+=x[i]*y[i];
     s[4]+=(P*P+s2*G*G)/2+b[j*n+i]*w/4;
     s[5]+=R*F;
     s[6]-=(P*D+Q*G)/3;
     s[7]+=(G*(s2*D+(1-s2)*md[i])+P*Q-F*(y[i]+inc[i]))/3;
     s[8]+=G*G;s[9]+=P*P;s[10]+=G*P;s[11]+=G;s[12]+=P;
     s[13]+=G*y[i];s[14]+=P*y[i];s[15]+=y[i]*y[i];s[16]+=G*x[i];s[17]+=P*x[i];
    }
    p[i]=it?2*x[i]-p[i]+dt*dt*a:x[i]+dt*(p[i]+.5*dt*a);
    q[i]=it?2*y[i]-q[i]+dt*dt*A:y[i]+dt*(q[i]+.5*dt*A);
   }
  }
  if(read){
   for(int B:{80,120,160}){
    double z[15]={};
    for(int i=1;i*h<B+40;i++){
     double R=h*i, *s=stats.data()+18*i;
     double f=clamp((B+40-R)/80,0.,1.),W=4*M_PI*h/C;
     double chi=W*pow(f,5)*(126+f*(-420+f*(540+f*(-315+70*f))));
     double sw=W*630*pow(f*(1-f),4)/80;
     z[0]+=chi*(s[2]-s[0]*s[0]/C);
     z[1]+=chi*2*R*(s[3]-s[0]*s[1]/C)/3;
     z[2]+=chi*(s[4]+(1-s2)*s[11]*s[11]/(2*C));z[3]+=chi*s[5];z[4]+=chi*s[6];
     z[5]+=sw*s[7];z[6]+=chi*s[5]*drive[i];
     z[13]-=2*chi*R*(s[16]-s[0]*s[11]/C)/3;
     z[14]-=2*chi*R*R*(s[17]-s[0]*s[12]/C)/3;
     z[7]+=chi*(s[8]-s[11]*s[11]/C);
     z[8]+=chi*R*R*(s[9]-s[12]*s[12]/C);
     z[9]+=chi*R*(s[10]-s[11]*s[12]/C);
     z[10]-=chi*(s[13]-s[11]*s[1]/C);
     z[11]-=chi*R*(s[14]-s[12]*s[1]/C);
     z[12]+=chi*(s[15]-s[1]*s[1]/C);
    }
    double den=z[7]*z[8]-z[9]*z[9];
    double center=(z[8]*z[10]-z[9]*z[11])/den,v=(z[7]*z[11]-z[9]*z[10])/den;
    z[9]=sqrt(max(0.,(z[12]-center*z[10]-v*z[11])/max(z[12],1.e-30)));
    z[7]=center;z[8]=v;
    z[10]=z[13];z[11]=z[14];fwrite(z,8,12,stdout);
   }
  }
  u.swap(v); d.swap(e);
 }
 fprintf(stderr,"%.14g %.14g %.14g",lower,upper,ratio);
}