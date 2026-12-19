#define main previous_main
#include "solver.cpp"
#undef main
struct X{
 Z a{},b{},z{};
 X operator+(X v)const{return {a+v.a,b+v.b,z+v.z};}
 X operator*(double v)const{return {a*v,b*v,z*v};}
};
struct Mat{
 Z a{},b{},c{},d{},e{},f{};
 Mat inv()const{
  Z A=d*f-e*e,B=c*e-b*f,C=b*e-c*d,D=a*f-c*c,E=b*c-a*e,F=a*d-b*b;
  Z det=a*A+b*B+c*C;return {A/det,B/det,C/det,D/det,E/det,F/det};
 }
 Mat fac(Mat p,double k)const{return Mat{a-k*p.a,b-k*p.b,c-k*p.c,d-k*p.d,e-k*p.e,f-k*p.f}.inv();}
 X operator*(X v)const{return {a*v.a+b*v.b+c*v.z,b*v.a+d*v.b+e*v.z,c*v.a+e*v.b+f*v.z};}
};
int main(int argc,char**argv){
 Profile p;ifstream f("profiles.txt");assert(p.read(f));
 double N=atof(argv[1]),R=atof(argv[2]),h=atof(argv[3]),w0=atof(argv[4]);int wall=atoi(argv[5]);
 double mu=p.mu,beta=pow(N,6),l=1/(h*h),sq=sqrt(2.);
 int n=lround(R/h),k=lround(4/h);
 V U(n+1),W(n+1);
 vector<Mat> B(n+1);vector<X>x(n+1),y(n+1);
 for(int j=1;j<n;j++){
  double r=h*j;U[j]=r*p.get(r,p.a);W[j]=r*p.get(r,p.b);
 }
 double err=0;
 for(int it=0;it<12;it++){
  W[n]=W[n-1];double A=0;err=0;
  for(int j=1;j<n;j++){
   double r=j*h,phi=W[j]/r;
   double m=(2*l-phi-mu),g=l*(2*U[j]-U[j-1]-U[j+1])-(mu+phi)*U[j];
   double b=l*(2*W[j]-W[j-1]-W[j+1])+beta*r*fifth(phi)-U[j]*U[j]/r;
   err=max(err,max(abs(g),abs(b)));A+=h*U[j]*U[j];
   B[j]=Mat{m,0,-sq*U[j]/r,3*l,0,(j==n-1?l:2*l)+5*beta*pow(phi,4)}.fac(B[j-1],l*l);
   x[j]=B[j]*(X{-g,0,-b/sq}+x[j-1]*l);
   y[j]=B[j]*(X{U[j],0,0}+y[j-1]*l);
  }
  double ux=0,uy=0;
  for(int j=n-1;j>=1;j--){
   x[j]=x[j]+B[j]*(x[j+1]*l);y[j]=y[j]+B[j]*(y[j+1]*l);
   ux+=U[j]*x[j].a.real()*h;uy+=U[j]*y[j].a.real()*h;
  }
  double dm=(.5*(1-A)-ux)/uy;
  mu+=dm;
  for(int j=1;j<n;j++){U[j]+=(x[j].a+dm*y[j].a).real();W[j]+=sq*(x[j].z+dm*y[j].z).real();}
 }
 auto ratio=[&](Z w){return wall?Z(0):exp(Z(0,2)*asin(h*w*.5));};
 auto solve=[&](Z w){
  for(int j=1;j<n;j++){
   double r=h*j,phi=W[j]/r,m=2*l-phi-mu;
   B[j]=Mat{m,-w,-sq*U[j]/r,m,0,2*l+5*beta*pow(phi,4)-w*w-(j==n-1?l*ratio(w):Z(0))}.fac(B[j-1],l*l);
   x[j]=B[j]*(X{double(j==k),0,0}+x[j-1]*l);
  }
  for(int j=n-1;j>=1;j--)x[j]=x[j]+B[j]*(x[j+1]*l);
  return 1./x[k].a;
 };
 Z w=w0;for(int it=0;it<14;it++){
  double ep=1e-7;
  Z diff=(solve(w+ep)-solve(w-ep))/(2*ep);
  Z dw=solve(w)/diff;w-=dw;if(abs(dw)<2e-14)break;
 }
 Z res=solve(w),scale=x[k].a;double I=0,orth=0,qsum=0,fsum=0;
 for(int j=1;j<n;j++){
  Z a=x[j].a/scale,b=x[j].b/scale,z=x[j].z/scale;
  I+=h*(real(conj(a)*b)+w.real()*norm(z));orth+=h*U[j]*real(a);
  double r=h*j,sinc=sin(r*w.real())/(r*w.real());
  qsum+=h*2*U[j]*real(a)*sinc;
  fsum-=h*5*beta*pow(W[j],4)*sq*real(z)*sinc/pow(r,3);
 }
 Z z=x[n-1].z/scale;
 double damp=imag(ratio(w))*norm(z)/(2*h*I);
 cout<<setprecision(16)<<N<<" "<<R<<" "<<h<<" "<<wall<<" "<<mu<<" "<<w.real()<<" "<<w.imag()<<" "<<damp<<" "<<real(z)<<" "<<imag(z)<<" "<<I<<" "<<err<<" "<<abs(res)<<" "<<orth<<" "<<qsum<<" "<<fsum<<"\n";

 vector<X> rhs(n+1),init=x;
 double core=0;
 ofstream aux("init.txt");aux<<setprecision(17)<<n<<" "<<mu<<"\n";
 for(int j=1;j<n;j++){
  double a=real(x[j].a/scale),b=real(x[j].b/scale),c=sq*real(x[j].z/scale),r=h*j;
  if(r<=10)core+=2*h*U[j]*a;
  rhs[j]={a*c/(2*r),b*c/(2*r),((a*a-b*b)/(2*r)-5*beta*pow(W[j],3)*c*c/pow(r,4))/sq};
  aux<<U[j]<<" "<<W[j]<<" "<<a<<" "<<c<<"\n";
 }
 wall=0;w*=2.;
 for(int j=1;j<n;j++){
  double r=h*j,phi=W[j]/r,m=2*l-phi-mu;
  B[j]=Mat{m,-w,-sq*U[j]/r,m,0,2*l+5*beta*pow(phi,4)-w*w-(j==n-1?l*ratio(w):Z(0))}.fac(B[j-1],l*l);
  x[j]=B[j]*(rhs[j]+x[j-1]*l);
 }
 for(int j=n-1;j>=1;j--)x[j]=x[j]+B[j]*(x[j+1]*l);
 double vel=abs(x[n-1].z*w)*sq,E=w.real()*.5*I;
 cout<<N<<" "<<R<<" "<<h<<" "<<core<<" "<<E<<" "<<vel<<" "<<vel/(core*core)<<" "<<.5*vel*vel/(E*E)<<"\n";

 w*=1.5;
 double phi=W[n-1]/(R-h);
 Z ep=exp(Z(0,2)*asin(.5*h*sqrt(w+mu+phi)));
 Z em=exp(-2.*asinh(.5*h*sqrt(w-mu-phi)));
 for(int j=1;j<n;j++){
  double a=real(init[j].a/scale),b=real(init[j].b/scale),c=sq*real(init[j].z/scale),r=h*j;
  Z aa=x[j].a,bb=x[j].b,cc=sq*x[j].z;
  rhs[j]={(a*cc+aa*c)/(2*r),(b*cc+bb*c)/(2*r),((a*aa-b*bb)/r-beta*(10*pow(W[j],3)*c*cc+2.5*pow(W[j],2)*c*c*c)/pow(r,4))/sq};
 }
 for(int j=1;j<n;j++){
  double r=h*j,phi=W[j]/r,m=2*l-phi-mu;
  Z plus=(j==n-1?.5*l*(ep+em):Z(0)),off=(j==n-1?.5*l*(ep-em):Z(0));
  B[j]=Mat{m-plus,-w-off,-sq*U[j]/r,m-plus,0,2*l+5*beta*pow(phi,4)-w*w-(j==n-1?l*ratio(w):Z(0))}.fac(B[j-1],l*l);
  x[j]=B[j]*(rhs[j]+x[j-1]*l);
 }
 for(int j=n-1;j>=1;j--)x[j]=x[j]+B[j]*(x[j+1]*l);
 double pp=.5*abs(x[n-1].a+x[n-1].b)/pow(core,3);
 double v=sq*abs(w*x[n-1].z)/pow(core,3);
 double q=2*imag(ep)*pp*pp/h;
 cout<<N<<" "<<R<<" "<<h<<" "<<v<<" "<<pp<<" "<<q<<" "<<w.real()*q<<" "<<.5*v*v<<"\n";
}
