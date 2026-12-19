#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
using Vec=vector<double>;
constexpr double a=.1;
double ln2(double u){return u?2*log(abs(u)):0.;}
double eval(const Vec& u,double x){
 int k=floor(x),N=u.size();
 double sum=0;
 for(int i=k-3;i<=k+4;i++){
   double c=1.;
   for(int j=k-3;j<=k+4;j++)if(i!=j)c*=(x-j)/(i-j);
   sum+=u[(i+N)%N]*c;
 }
 return sum;
}
int main(){
 cout<<setprecision(16);
 int n,d,T,init;
 double M,v,A;
 while(cin>>M>>n>>d>>T>>v>>A>>init){
 int length;cin>>length; int N=n*length; double unwrapped=N/2;
 double dt=1./d,g=1/sqrt(1-v*v),alpha=M+a;
 Vec u(N),old(N),next(N),E(N),vel(N);
 auto f=[&](double q){return q*(a*ln2(q)-alpha);};
 auto stepOsc=[&](double &q,double &p,double delta){
   int m=max(1,int(ceil(abs(delta)*512)));
   double t=delta/m;
   for(int j=0;j<m;j++){
    double a1=f(q),v2=p+.5*t*a1,a2=f(q+.5*t*p),v3=p+.5*t*a2,a3=f(q+.5*t*v2),v4=p+t*a3,a4=f(q+t*v3);
    q+=t/6*(p+2*v2+2*v3+v4);
    p+=t/6*(a1+2*a2+2*a3+a4);
   }
 };
 auto F=[&](int i){
   double q=u[i];
   return (u[(i+1)%N]+u[(i+N-1)%N]-2*q)*n*n-M*q+a*q*ln2(q);
 };
 for(int stage=0;stage<2;stage++){
   double t=-stage*dt;
   double q=A,p=0;
   stepOsc(q,p,g*(t+v*(N/2)/n));
   for(int i=0;i<N;i++){
     double x=double(i-N/2)/n;
     double z=g*(x-v*t),G=exp(-.5*a*z*z);
     if(stage==0){u[i]=G*q;vel[i]=G*g*(p+a*v*z*q);}
     else old[i]=G*q;
     stepOsc(q,p,-g*v/n);
   }
 }
 if(init==1)for(int i=0;i<N;i++)old[i]=u[i]-dt*vel[i]+.5*dt*dt*F(i);
 Vec S(50),uu(50*N),oo(50*N),nn(50*N);
 int twist=1;
 if(init==2){
   cin>>twist;
   for(double& x:S)cin>>x;
   for(int b=0;b<50;b++)for(int j=0;j<N;j++){uu[b*N+j]=S[b]*u[j];oo[b*N+j]=S[b]*old[j];}
 }
 for(int j=0;j<=d*T;j++){
   double total=0,cent=0,win=0,cs=0,sn=0;
   for(int i=0;i<N;i++){
     double q=u[i],grad=(u[(i+1)%N]+u[(i+N-1)%N]-2*q)*n*n,l=a*ln2(q);
     next[i]=2*q-old[i]+dt*dt*(grad-M*q+q*l);
     double p=(next[i]-old[i])/(2*dt);
     E[i]=p*p+q*q*(M+a-l)+.5*n*n*(pow(q-u[(i+1)%N],2)+pow(q-u[(i+N-1)%N],2));
     total+=E[i];cs+=cos(2*acos(-1.)*i/N)*E[i];sn+=sin(2*acos(-1.)*i/N)*E[i];
   }
   cent=N*atan2(sn,cs)/(2*acos(-1.));if(cent<0)cent+=N;unwrapped+=remainder(cent-unwrapped,N);
   for(int i=0;i<N;i++)if(abs(remainder(i-cent,N))<=3*n)win+=E[i];
   cout<<j*dt<<" "<<total*.5/n<<" "<<(unwrapped-N/2)/n<<" "<<win/total<<" "<<eval(u,cent)<<" "<<hypot(cs,sn)/total<<"\n";
   if(init==2){
     double num=0,den=0;
     for(int b=0;b<50;b++){
       int x=b/5,z=b%5,j1=5*x+(z+twist*x)%5,j2=5*x+(z+10-twist*x)%5;
       for(int q=0;q<N;q++){
         int i=b*N+q;
         double f=uu[i],tr=uu[((b+5)%50)*N+q]+uu[((b+45)%50)*N+q]+uu[j1*N+q]+uu[j2*N+q]-4*f;
         double ax=(uu[b*N+(q+1)%N]+uu[b*N+(q+N-1)%N]-2*f)*n*n;
         nn[i]=2*f-oo[i]+dt*dt*(ax+tr-f+a*f*ln2(f));
         num+=pow(f-S[b]*u[q],2)+pow(oo[i]-S[b]*old[q],2);
         den+=pow(S[b]*u[q],2)+pow(S[b]*old[q],2);
       }
     }
     cout<<sqrt(num/den)<<"\n";
     oo.swap(uu);uu.swap(nn);
   }
   old.swap(u);u.swap(next);
 }
 }
}
