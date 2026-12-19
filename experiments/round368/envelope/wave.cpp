#include <cmath>
#include <iostream>
#include <complex>
#include <vector>
#include <fstream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
int main(int argc,char **argv){
 int R=atoi(argv[1]),D=atoi(argv[2]),L=atoi(argv[3]),ref=atoi(argv[4]),mode=atoi(argv[5]);
 double dx=D/100.,c=2*.3594356706798569*R/4.63519,TB=1/.1085131373;
 int steps=ceil(TB*max(c/(.72*dx),200.))*ref,n=round(L/dx); double dt=TB/steps,loss=0;
 vector<double> temp(n-1),w(n+1),p(n+1),rad(n+1);
 vector<Z> q(n+1),a(n+1),z(n+1);
 ifstream fin("i"+to_string(D)+"_"+to_string(L),ios::binary);
 for(int k=0;k<4;k++){
 fin.read((char*)temp.data(),sizeof(double)*(n-1));
 for(int i=1;i<n;i++){
 if(k==0||(k==2&&mode==3)||(k==3&&mode==4))q[i]=temp[i-1];
 if(k==1&&mode==0)w[i]=temp[i-1];
 rad[i]=i*dx;
 }}
 if(!fin)return 1;
 if(mode==0)w[n]=1;
 double A=0;for(auto v:q)A+=norm(v);for(auto &v:q)v/=sqrt(A);
 Z b(0,-dt/(2*dx*dx)),diag=1.-2.*b;
 for(int i=1;i<n;i++)a[i]=1./(diag-b*b*a[i-1]);
 double fac=dt*c*c/(2*dx*dx),damp=exp(-c*dt/dx);
 auto kick=[&](){
 if(mode==2)return;
 for(int i=1;i<n;i++){
 p[i]+=fac*((w[i+1]-2*w[i]+w[i-1])+dx*norm(q[i])/rad[i]);
 q[i]*=polar(1.,dt*w[i]/rad[i]);
 }
 p[n]+=2*fac*(w[n-1]-w[n]);
 };
 auto absorb=[&](){loss+=(1-damp*damp)*dx*.5*p[n]*p[n]/(c*c);p[n]*=damp;};
 double initial=0;
 cout<<setprecision(12);
 for(int t=0;t<=4*steps;t++){
 if(t==0||t==steps||t==2*steps||t==4*steps){
 double E=0,inner=0,total=0,rms=0,wall=0;
 for(int i=1;i<=n;i++){
 double s=norm(q[i]),r=i*dx;
 total+=s;if(r<=2*4.63519)inner+=s;if(r>.8*L)wall+=s;rms+=r*r*s;
 E+=norm(q[i]-q[i-1])/(dx*dx)-2*w[i]*s/r+pow(w[i]-w[i-1],2)/dx+dx*(i==n?.5:1)*pow(p[i]/c,2);
 }
 if(!t)initial=E;
 cout<<R<<" "<<D<<" "<<L<<" "<<ref<<" "<<mode<<" "<<t/steps<<" "<<inner<<" "<<sqrt(rms)<<" "<<wall<<" "<<total-1<<" "<<E<<" "<<loss<<" "<<E+loss-initial<<" "<<w[1]/dx<<endl;
 }
 if(t==4*steps)break;
 absorb();kick();
 for(int i=1;i<=n;i++)w[i]+=dt*p[i];
 for(int i=1;i<n;i++)z[i]=a[i]*(conj(diag)*q[i]-b*(q[i-1]+q[i+1]+z[i-1]));
 for(int i=n-1;i>=1;i--)q[i]=z[i]-b*a[i]*q[i+1];
 kick();absorb();
 }
}
