#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(){
 int N,P,d,block,omit;double q,h,e;
 const Z I(0,1);const double tau=2*M_PI,O=sqrt(1.2);
 cout<<setprecision(16);
 while(cin>>N>>P>>q>>h>>d>>block>>e>>omit){
 int M=N*P; double X=pow(N*q/tau,2),Y=pow(P*h/tau,2);
 vector<Z> u(M,1.),v(M,I*O),b(M),z(M),force(M);
 vector<int> l(M),r(M),a(M),c(M);
 for(int j=0;j<N;j++)for(int s=0;s<P;s++){
    int i=j*P+s;
    l[i]=(i+M-P)%M;r[i]=(i+P)%M;a[i]=j*P+(s+P-1)%P;c[i]=j*P+(s+1)%P;
    b[i]=polar(1.,tau*(double((block?block:5)*s)/P+double((block==3?4:block==6?2:0)*j)/N));
    z[i]=polar(1.,tau*(7.*s/P+3.*j/N));
    for(auto [k,m]:{pair{1,1},pair{4,-1},pair{2,3}}){
      if(omit==k)continue;
      double D=4*(X*pow(sin(M_PI*m/N),2)+Y*pow(sin(M_PI*k/P),2));
      double f=sqrt(D+2.3-sqrt(5.29+4.8*D)),C=.1/(D-f*f+2*O*f-.1);
      Z t=polar(1.,tau*(double(k*s)/P+double(m*j)/N));
      u[i]+=e*(t+C*conj(t));v[i]+=I*e*((O+f)*t+(O-f)*C*conj(t));
    }
 }
 auto step=[&](double t){
    for(int i=0;i<M;i++)u[i]+=(.5*t)*v[i];
    Z w=0,g=0;
    for(int i=0;i<M;i++){
       Z x=u[i];
       force[i]=X*(u[l[i]]+u[r[i]]-2.*x)+Y*(u[a[i]]+u[c[i]]-2.*x)+(.1*log(max(1e-100,norm(x)))-1.2)*x;
       if(block){w+=force[i]*conj(b[i]);g+=force[i]*b[i];}
    }
    for(int i=0;i<M;i++){
       if(block)force[i]-=(w*b[i]+g*conj(b[i]))/double(M);
       v[i]+=t*force[i];u[i]+=(.5*t)*v[i];
    }
 };
 double coeff=1/(2-cbrt(2.));
 for(int k=0;k<=1280*d;k++){
    if(k%(20*d)==0){
       Z mid=0,out=0;double E=0,Q=0,S=0;
       for(int i=0;i<M;i++){
           mid+=conj(b[i])*u[i];out+=conj(z[i])*u[i];
           double w=norm(u[i]);S+=w;Q+=imag(conj(u[i])*v[i]);
           E+=norm(v[i])+X*norm(u[i]-u[l[i]])+Y*norm(u[i]-u[a[i]])+(1.3-.1*log(w))*w;
       }
       cout<<k/d<<" "<<abs(mid)/M<<" "<<abs(out)/M<<" "<<E/M<<" "<<Q/M<<" "<<S/M<<"\n";
    }
    step(coeff/d);step((1-2*coeff)/d);step(coeff/d);
 }
 }
}
