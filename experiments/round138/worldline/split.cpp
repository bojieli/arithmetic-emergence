// Free four-tick Floquet decomposition at d=4, reproducing the same compact launch.
#define main original_main
#include "base.cpp"
#undef main
void fft(vector<Z>&a,int dir){
 for(int i=1,j=0;i<N;i++){
   int bit=N>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;
   if(j>i)swap(a[i],a[j]);
 }
 for(int k=1;k<N;k*=2)for(int j=0;j<k;j++){
   Z w=polar(1.,dir*tau*j/(2*k));
   for(int i=j;i<N;i+=2*k){
     Z a0=a[i],a1=a[i+k]*w;a[i]=a0+a1;a[i+k]=a0-a1;
   }
 }
}
int main(int argc,char**argv){
 N=8192;L=N/2;D=4;e=.25;dt=.05;R=64;k=K*e*e;h=1+K-k;
 double total[241][6]={};
 for(int m=1;m<=2;m++){
    double p=atof(argv[m]);Pilot u(m,p);
    vector<Z>A(N),B(N),step(N);
    for(int i=0;i<N;i++){double x=(i-L)*dt;A[i]=polar(env(x,0),p*x);}
    fft(A,-1);
    double pos=0,neg=0;
    for(int i=0;i<N;i++){
      double q=i*tau/N;
      double lam=K*(u.lambda+4*pow(sin(q/2),2))+4*h/e/e*pow(sin(2.5*q),2);
      auto trial=[&](double x,double y){
        for(int t=0;t<4;t++){
           y-=dt*g[t]*g[t]*lam*x*(t?1:.5);
           x+=dt*y/(g[t]*g[(t+1)%4]);
        }
        return Z(x,y-.5*dt*lam*x);
      };
      Z a=trial(1,0),b=trial(0,1);
      step[i]=polar(1.,-acos(.5*(a.real()+b.imag())));
      Z q1=(step[i]-a.real())/b.real();
      B[i]=A[i]*(u.quad-q1)/(conj(q1)-q1);
      A[i]-=B[i];pos+=norm(A[i]);neg+=norm(B[i]);
    }
    cerr<<setprecision(12)<<"r "<<m<<" negative-frequency squared fraction "<<neg/(pos+neg)<<"\n";
    for(int t=0;t<=240;t++){
      vector<Z>a=A,b=B;fft(a,1);fft(b,1);
      for(int i=0;i<N;i++){
        double z[]={norm(a[i]+b[i]),norm(a[i])+norm(b[i]),norm(a[i])};
        for(int j=0;j<3;j++){total[t][2*j]+=z[j];total[t][2*j+1]+=dt*(i-L)*z[j];}
        A[i]*=step[i];B[i]*=conj(step[i]);
      }
    }
 }
 cout<<setprecision(16);
 for(auto &row:total)cout<<row[1]/row[0]<<" "<<row[3]/row[2]<<" "<<row[5]/row[4]<<"\n";
}
