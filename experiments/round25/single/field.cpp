#include <complex>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
int main(int argc,char**argv){
 int N=atoi(argv[1]),steps=atoi(argv[2]),m=atoi(argv[3]);
 double eps=atof(argv[4]),alpha=atof(argv[5]),seed=atof(argv[6]);
 double h=12./N,dt=.25/steps;
 vector<C> x(N),old(N),z(N),basis(9*N),factor(m);
 for(int j=0;j<m;j++)factor[j]=polar(1.,2*M_PI*j/m);
 for(int j=0;j<N;j++)for(int a=0;a<=8;a++)basis[a*N+j]=polar(1.,2*M_PI*a*j/N);
 auto w=[&](int a){return sqrt(1.3+4*pow(sin(M_PI*a/N)/h,2));};
 auto acc=[&](int j){return (x[(j+1)%N]+x[(j+N-1)%N]-2.*x[j])/(h*h)-(1.3-alpha*log(max(norm(x[j]),1e-90)))*x[j];};
 cout<<setprecision(15);
 double u,v;
 for(int a=1;a<=8;a++)for(int b=a+1;b<=8;b++)
 for(int i=0;i<m;i++)for(int l=0;l<m;l++){
    cin>>u>>v;
    for(int j=0;j<N;j++){
       C A=eps*basis[a*N+j]*factor[i]*polar(1.,u),B=eps*basis[b*N+j]*factor[l]*polar(1.,v);
       x[j]=seed+A+B;
       old[j]=x[j]-C(0,dt)*(seed*w(0)+w(a)*A+w(b)*B);
    }
    cout<<a<<" "<<b<<" 0 0 0";
    for(int k=-16;k<=16;k++){
        C val=0;for(int j=0;j<N;j++)val+=x[j]*polar(1.,-2*M_PI*k*j/N);
        cout<<" "<<real(val)/N<<" "<<imag(val)/N;
    }
    cout<<"\n";
    for(int j=0;j<N;j++)old[j]+=.5*dt*dt*acc(j);
    for(int t=1;t<=8*steps;t++){
       for(int j=0;j<N;j++)z[j]=2.*x[j]-old[j]+dt*dt*acc(j);
       x.swap(z);z.swap(old);
       if(t==steps/2||t==steps||t==2*steps||t==4*steps||t==8*steps){
          cout<<a<<" "<<b<<" "<<i<<" "<<l<<" "<<double(t)/steps;
          for(int k=-16;k<=16;k++){
             C val=0;
             for(int j=0;j<N;j++)val+=x[j]*polar(1.,-2*M_PI*k*j/N);
             cout<<" "<<real(val)/N<<" "<<imag(val)/N;
          }
          cout<<"\n";
       }
    }
 }
}
