#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using V=array<double,25>;
constexpr double K=.20890894205034952,C=12*(1+K),A=84.79318771573914,B=35.209983648649875;
constexpr double G=3.963345220277856e-05,Z=.9999938205294321,E2=1.0000030897400576,E3=1.0000092692201723,D=.0008594220713669458;
int id(int x,int z){return (x+5)%5*5+(z+5)%5;}
double avg(const V& f,int j){j=j/5*5;return .2*(f[j]+f[j+1]+f[j+2]+f[j+3]+f[j+4]);}
V force(const V& p,double g){
 V m,t,h,F;
 double e0=2/(2+.04*(-.8+.2*log(A))),e1=2-e0;
 V coeff,bp[2],beta[2];
 for(int i=0;i<25;i++){
  m[i]=avg(p,i);t[i]=p[i]*p[i];
  for(int k=0;k<2;k++){
   double e=k?e1:e0;
   double u=e*m[i],f=1/sqrt(1+u*u);
   beta[k][i]=u*f;bp[k][i]=f*f*f;
  }
 }
 for(int i=0;i<25;i++){
  int x=i/5,z=i%5;
  double q=t[i]-avg(t,i),l=0,b=0;
  double fa=.1*e0*e0/A,fb=.1*e1*e1/B;
  double a=C+.8-.2*log(A)-25,c=C+.8-.2*log(B)-75;
  double ag=a-2*g*C*beta[0][i],cg=c-2*g*C*beta[1][i];
  double D0=(c*fa-25*fb)/(a*c-625),D1=(a*fb-25*fa)/(a*c-625);
  double h0=(cg*fa-25*fb)/(ag*cg-625),h1=(ag*fb-25*fa)/(ag*cg-625);
  double J=0;
  for(int j:{id(x+1,z),id(x-1,z),id(x,z+x),id(x,z-x)}){
   double w=p[i]-p[j];
   l+=K*w;b+=.5*K*w*w;
   J+=.5*K*w*(e0*e0*(beta[0][i]+beta[0][j])+e1*e1*(beta[1][i]+beta[1][j]));
  }
  h[i]=.5*(e0*bp[0][i]*(e0*e0*b+C*h0*h0*q*q)
          +e1*bp[1][i]*(e1*e1*b+C*h1*h1*q*q));
  coeff[i]=-E2*l-G*p[i]*t[i]+p[i]*q*(fa*(h0-D0)+fb*(h1-D1))+g*J;
 }
 for(int i=0;i<25;i++)F[i]=(coeff[i]+g*avg(h,i))/Z;
 return F;
}
int main(){
 int kind,N;double g;
 cout<<setprecision(17);
 while(cin>>kind>>g>>N){
  V a,f,b;for(auto& u:f)cin>>u;a=f;
  double h=6.4/N;
  V s=force(a,g);
  for(int i=0;i<25;i++)b[i]=a[i]+.5*h*h*s[i];
  for(int t=1;t<N;t++){
   s=force(b,g);
   for(int i=0;i<25;i++)a[i]=2*b[i]-a[i]+h*h*s[i];
   swap(a,b);
  }
  double m=0,p=0,n=0;
  for(int i=0;i<25;i++){m+=b[i]/25;p+=b[i]*f[i];n+=f[i]*f[i];}
  cout<<kind<<" "<<g<<" "<<N<<" "<<m<<" "<<p/n<<"\n";
 }
}
