"""Relational elapsed time from phase differences. Python stdlib and C++17."""
from pathlib import Path
import json,math,os,tempfile,subprocess
src=r"""
#include <iostream>
#include <iomanip>
#include <array>
#include <algorithm>
#include <cmath>
#include <vector>
#include <random>
#include <cassert>
using namespace std;
using Ph=array<double,4>;
double pi=acos(-1.),tau=2*pi;
Ph w;
double wrap(double x){return x-tau*floor(x/tau+.5);}
struct Fit { double err=.16,t=-1; int n=-1; };
struct Table {
 int N;double T; int m;double norm=0;vector<Ph> turns;vector<pair<double,int>> index;
 Table(int N,int m):N(N),T(tau*N),m(m){
   for(int i=0;i<m;i++)norm+=w[i]*w[i];
   for(int n=0;n<=N;n++){
       Ph a{};for(int i=1;i<m;i++)a[i]=wrap(n*tau*w[i]);
       turns.push_back(a);index.push_back({a[1],n});
   }
   sort(index.begin(),index.end());
 }
 Fit eval(Ph y, int n,double lo,double hi){
    double base=0; Ph z{};
    for(int j=1;j<m;j++){z[j]=wrap(y[j]-turns[n][j]);base+=w[j]*z[j];}
    double d=clamp(base/norm,lo,hi),loss=d*d;
    for(int i=1;i<m;i++){double a=z[i]-d*w[i];loss+=a*a;}
    return {loss,y[0]+tau*n+d,n};
 }
 Fit find(Ph y){
    for(int i=1;i<m;i++)y[i]=wrap(y[i]-y[0]*w[i]);
    Fit best;
    // Any solution with residual norm < .4 has |t - tau*n - y0| < .4.
    // Its second residual at this anchor must be within .4*(1+w1) of zero.
    int L=lower_bound(index.begin(),index.end(),make_pair(y[1],-1))-index.begin();
    int R=L;
    auto dist=[&](int j){return index[(N+1+j)%(N+1)].first+(j<0?-tau:(j>N?tau:0))-y[1];};
    for(int count=0;count<=N;count++){
        double l=-dist(L-1),r=dist(R);
        if(min(l,r)>(1+w[1])*sqrt(best.err)+1e-9)break;
        int j=l<r?--L:R++;
        int n=index[(N+1+j)%(N+1)].second;
        double c=y[0]+tau*n;
        auto a=eval(y,n,-c,T-c);
        if(a.err<best.err)best=a;
    }
    assert(best.n>=0);
    return best;
 }
 // Independent exact direct search of all segments between phase wrap points.
 double check(Ph y){
    vector<double> knots{0,T};
    for(int i=0;i<m;i++)for(int j=-1;j<2*N+2;j++){
        double x=(y[i]+pi+j*tau)/w[i]; if(x>0&&x<T)knots.push_back(x);
    }
    sort(knots.begin(),knots.end()); double best=1.e90;
    for(int j=1;j<(int)knots.size();j++){
        double lo=knots[j-1],hi=knots[j],x=(lo+hi)/2,s=0;
        for(int i=0;i<m;i++)s+=w[i]*wrap(y[i]-x*w[i]);
        double t=clamp(x+s/norm,lo,hi),e=0;
        for(int i=0;i<m;i++)e+=pow(wrap(y[i]-t*w[i]),2);
        best=min(best,e);
    }
    return best;
 }
 void alias(){
    // Compare ideal zero with a shifted event. Either event is inside [0,T],
    // so positive differences may be any number up to T.
    Ph z{};Fit best;
    for(int n=1;n<=N;n++){
       auto b=eval(z,n,-pi,min(pi,T-n*tau));if(b.err<best.err)best=b;
    }
    if(best.n>=0)cout<<"A "<<m<<" "<<N<<" "<<best.n<<" "<<best.t<<" "<<sqrt(best.err)<<"\n";
 }
 void test(double sigma,double drift){
   mt19937_64 rng(892131);auto uni=[&](){return ((rng()>>11)+.5)/9007199254740992.;};
   const int S=4096; int hits=0;double rms=0,mx=0;vector<double> errors;
   for(int j=0;j<S;j++){
     double t=T*uni(); Ph y;
     for(int i=0;i<4;i++){
       double noise=sigma*sqrt(-2*log(uni()))*cos(tau*uni());
       y[i]=wrap(t*w[i]*(i==3?1+drift:1)+noise);
     }
     auto f=find(y);
     if(j<12 && N<=1000)assert(abs(check(y)-f.err)<1e-10);
     double error=abs(t-f.t);
     errors.push_back(error);
     if(error<pi){hits++;rms+=error*error;}mx=max(mx,error);
   }
   sort(errors.begin(),errors.end());
   cout<<"T "<<m<<" "<<N<<" "<<sigma<<" "<<drift<<" "<<S<<" "<<hits<<" "<<hits/double(S)<<" "<<sqrt(rms/hits)<<" "<<errors[S/2]<<" "<<errors[95*S/100]<<" "<<mx<<"\n";
 }
};
int main(){
 cout<<setprecision(14);
 for(int j=0;j<4;j++)w[j]=hypot(1.,tau*j/12.);
 for(int N:{10,100,1000,10000,100000,1000000}){
   for(int m=2;m<=4;m++){
      Table t(N,m);
      t.alias();
      if(N>100000) continue;
      t.test(.01,0);
      if(m==4){t.test(.03,0);if(N==10000)t.test(.01,1e-6);}
   }
 }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=d+'/experiment'
    subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    data=subprocess.check_output([exe],text=True)
print(data)
obs=[];aliases=[]
for line in data.splitlines():
    label,*vals=line.split()
    keys=('clocks turns sigma calibration trials hits hit_rate conditional_rms median p95 max' if label=='T' else 'clocks turns shift_turns shift norm').split()
    assert len(keys)==len(vals)
    (obs if label=='T' else aliases).append(dict(zip(keys,map(float,vals))))
w=[math.hypot(1.,math.tau*r/12) for r in range(4)]
for a in aliases:
    val=math.hypot(*(math.remainder(a['shift']*x,math.tau) for x in w[:int(a['clocks'])]))
    assert abs(val-a['norm'])<1e-6
def sep(t1,w1,t2,w2):return math.hypot(*(math.remainder(x*t1-y*t2,math.tau) for x,y in zip(w1,w2)))
rational=sep(7.5,[1,2,3,4],7.5+math.tau,[1,2,3,4])
scale=sep(137.,w,1370.,[x/10 for x in w])
assert max(rational,scale)<1e-12
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rates=w,observations=obs,aliases=aliases,harmonic_alias_residual=rational,scale_residual=scale),indent=2)+'\n')
