"""Blind, gain-free local spectral discrimination. Uses Python 3 and C++17."""
import tempfile,json,os,subprocess
from pathlib import Path
src=r"""
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std;
const double alpha=acos(-1.)/6;
const int train=12, held=5, n=train+held;
double time_at(int i){return i<train?pow(2.,-6.+i):pow(2.,-7.-(i-train));}
using V=vector<double>;
double factor(int model,double t,double sigma,bool alt=false){
    if(model==2)return 1;
    double total=1;
    for(int r=1;r<=512;r++){
        double x=sigma*r;
        double y=alt?x:x*x;
        if(y>36)break;
        double u=alpha*r*t;
        double term=model==0?(u>45?0:u/sinh(u)):exp(-alpha*r*u);
        if(term<1e-16)break;
        total+=2*exp(-y)*term;
    }
    return total;
}
struct model{
    int kind;
    double width,rate,mean,norm;
    V y;
    model(int k,double s,double q,bool alt=false):kind(k),width(s),rate(q),mean(0),norm(0),y(n){
        for(int i=0;i<n;i++){
            y[i]=log(factor(k,time_at(i)*q,s,alt));
            if(i<train)mean+=y[i]/train;
        }
        for(int i=0;i<n;i++){
            y[i]-=mean;
            if(i<train)norm+=y[i]*y[i];
        }
    }
};
int main(){
    cout<<setprecision(16);
    vector<model> grid;
    grid.emplace_back(2,0,1);
    for(int kind:{0,1})for(int j=0;j<=60;j++)for(int l=0;l<=24;l++)
        grid.emplace_back(kind,.05*pow(60.,j/60.),.5*pow(4.,l/24.));
    mt19937 rng(8329841);
    normal_distribution<double> norm;
    uniform_real_distribution<double> unit;
    int trials=350;
    for(int group=0;group<5;group++){
        double noise=group==1?.10:.03;
        for(int k:{0,1,2})for(double s:{.08,.25,.65,1.50,2.50}){
            if(k==2&&s!=.08)continue;
            int scores[3]={};
            double pwr=0,sel=0,coef=0,fit=0,miss=0,observed=0;
            int fail=0,uncertain=0;
            for(int rep=0;rep<trials;rep++){
                double rate=exp(log(1.6)*(2*unit(rng)-1));
                if(group==3)rate=.15;
                double amp=6*unit(rng)-3;
                model truth(k,s,rate,group==2);
                V obs(n);
                double base=0;
                for(int i=0;i<n;i++){
                    obs[i]=truth.y[i]+truth.mean+amp+noise*norm(rng);
                    if(i<train)base+=obs[i]/train;
                }
                for(int i=0;i<train;i++)obs[i]-=base;
                int best=0;
                double top=0,raw[3]={-1e6,-1e6,0};
                for(int j=1;j<int(grid.size());j++){
                    auto &g=grid[j];
                    if(group==4&&abs(g.rate-1)>1e-6)continue;
                    double dot=0;
                    for(int i=0;i<train;i++)dot+=g.y[i]*obs[i];
                    double improve=2*dot-g.norm;
                    raw[g.kind]=max(raw[g.kind],improve);
                    if(improve>top){top=improve;best=j;}
                }
                if(top<18*noise*noise)best=0;
                auto &pick=grid[best];
                scores[pick.kind]++;
                if(abs(raw[0]-raw[1])<6*noise*noise)uncertain++;
                for(int i=train;i<n;i++){
                    double err=base+pick.y[i]-(truth.y[i]+truth.mean+amp);
                    pwr+=err*err/(trials*held);
                    double resid=base+pick.y[i]-obs[i];
                    observed+=resid*resid/(trials*held);
                    if(abs(err)>log(1.2))fail++;
                }
                for(int i=0;i<train;i++)fit+=pow(pick.y[i]-obs[i],2)/(trials*train);
            }
            cout<<group<<" "<<k<<" "<<s<<" "<<trials<<" "<<scores[0]<<" "<<scores[1]<<" "<<scores[2]<<" "<<sqrt(pwr)<<" "<<sqrt(observed)<<" "<<sqrt(fit)<<" "<<fail<<" "<<uncertain<<"\n";
        }
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'blind'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-x','c++','-O3','-','-o',exe],input=src,text=True,check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
out=[]
for l in lines:
    a=list(map(float,l.split()))
    row=dict(zip('condition true width n magnetic rotor neutral holdout_truth_log_rms holdout_observation_log_rms train_log_rms holdout_overfactor1p2 close_models'.split(),a))
    out.append(row)
    if a[0]==0 or (a[2]==.25 or a[1]==2):print(l)
assert len(out)==55
from math import pi, exp, sinh,erf,sqrt,log,fsum
def response(k,s,t):
    def term(r):
        z=r*pi*t/6
        if k:return exp(-r*pi*z/6)
        return z/sinh(z) if z<300 else 0
    return 1+2*fsum(exp(-(s*r)**2)*term(r) for r in range(1,513))
def slope(k,s,t):
    return 3+2*log(response(k,s,t)/response(k,s,2*t))/log(2)
oracle=[]
for s in [.08,.25,.65,1.5,2.5,3.]:
    ds=[log(response(0,s,2.**j)/response(1,s,2.**j)) for j in range(-6,6)]
    distance=sqrt(sum(x*x for x in ds))
    accuracy=.5*(1+erf(distance/(2*sqrt(2)*.03)))
    print('oracle',s,distance,accuracy)
    oracle.append(dict(width=s,difference=distance,oracle=accuracy,slopes=[dict(t=t,magnetic=slope(0,s,t),rotor=slope(1,s,t)) for t in [1e-8,1e-4,.01,.1,.5,2,20,100]]))
assert oracle[-1]['oracle']<.51 and sum(x['neutral'] for x in out if x['true']==2)==1750
Path(__file__).with_name('results.json').write_text(json.dumps(dict(trials=out,oracles=oracle),indent=2)+'\n')
