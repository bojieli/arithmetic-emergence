#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
using Z=complex<double>;
constexpr int N=32, K=4*N+8, origin=K/2;
const double PI=acos(-1.);
struct Block {
    Z u=1.,v=0.;
    // SU(2) matrix [[u,v],[-v*,u*]].
    void pulse(double theta,double phase,double det){
        double r=hypot(1.,det),h=sin(theta*r)/r;
        Z a(cos(theta*r),-det*h),b=Z(0,-h)*polar(1.,-phase);
        Z x=a*u-b*conj(v), y=a*v+b*conj(u);
        u=x;v=y;
    }
    void apply(Z&x,Z&y)const{
        Z X=u*x+v*y,Y=-conj(v)*x+conj(u)*y;
        x=X;y=Y;
    }
};
int main(){
  cout<<"condition,control,trials,success,se,signed_center,mean_wrong_distance,norm_error\n"<<setprecision(12);
  for(string mode:{"perfect","layer","global","bond","independent","rho50","rho65","rho70","rho90","detuned","fixed"}){
    for(int ctrl=0;ctrl<3;ctrl++){
      mt19937_64 gen(451092);
      normal_distribution<double>gauss(0,.05);
      int R=(mode=="perfect"||mode=="detuned"||mode=="fixed")?1:2400;
      double mean=0,M2=0,w=0,center=0,maxerr=0;
      for(int trial=1;trial<=R;trial++){
        array<Z,K>state{};state[origin]=1;
        auto block=[&](double error){
          Block t;
          for(int l=0;l<(ctrl?3:1);l++){
            double e=(mode=="independent"?gauss(gen):error);
            if(mode.substr(0,3)=="rho"){
                double rho=stod(mode.substr(3))*.01;
                e=sqrt(rho)*error+sqrt(1-rho)*gauss(gen);
            }
            t.pulse((1+e)*PI/2,(ctrl==1&&l==1)?2*PI/3:0.,mode=="detuned"?.05:0.);
          }
          return t;
        };
        vector<Block>bonds(K);
        if(mode=="bond")for(auto& B:bonds)B=block(gauss(gen));
        double common=(mode=="global"?gauss(gen):(mode=="fixed"?.05:0.));
        for(int i=0;i<2*N;i++){
          auto B=block((mode=="layer"||mode.substr(0,3)=="rho")?gauss(gen):common);
          for(int j=origin-i;j<=origin+i;j+=2)
            (mode=="bond"?bonds[j]:B).apply(state[j],state[j+1]);
        }
        double p=0,f=0;
        for(int j=0;j<K;j++){
          int x=j/2-origin/2;
          double prob=norm(state[j]);
          f+=prob;if(x==N)p+=prob;
          center+=x*prob/R;w+=abs(x-N)*prob/R;
        }
        maxerr=max(maxerr,abs(f-1.));assert(maxerr<1e-10);
        double d=p-mean;mean+=d/trial;M2+=d*(p-mean);
      }
      cout<<mode<<','<<array<string,3>{"single","composite","same_axis"}[ctrl]<<','<<R<<','<<mean<<','<<(R>1?sqrt(M2/(R*(R-1))):0.)<<','<<center<<','<<w<<','<<maxerr<<'\n';
    }
  }
}
