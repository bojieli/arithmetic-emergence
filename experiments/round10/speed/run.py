"""Measure density oscillations in two invariant families of the graph linearization."""
from pathlib import Path
from math import tau, sqrt, sin
import os, json, subprocess, tempfile
src=r"""
#include <iostream>
#include <iomanip>
#include <cmath>
#include <array>
constexpr int n=240;
using vec=std::array<double,n>;
using shifts=std::array<int,3>;
double measure(shifts d,int m,double rho,double dt){
    vec u,v{},c;
    int idx[n][6];
    for(int i=0;i<n;i++){
        c[i]=u[i]=cos(2*acos(-1.)*m*i/n);
        for(int j=0;j<3;j++){
            idx[i][2*j]=(i+n-d[j])%n;
            idx[i][2*j+1]=(i+d[j])%n;
        }
    }
    auto lap=[&](const vec& a,int i){
        auto p=idx[i];
        return (a[p[0]]+a[p[1]])+(a[p[2]]+a[p[3]])+(a[p[4]]+a[p[5]])-6*a[i];
    };
    auto kick=[&](double h){
        for(int i=0;i<n;i++) v[i]+=h*(lap(u,i)-2*rho*u[i]);
    };
    kick(dt/2);
    double old=1,first=0;
    int crosses=0;
    for(int t=1;t*dt<400;t++){
        double sum=0;
        for(int i=0;i<n;i++){
            u[i]-=dt*lap(v,i);
            sum+=u[i]*c[i];
        }
        kick(dt);
        sum*=2./n;
        if(old>0 && sum<=0){
            double when=dt*(t-1+old/(old-sum));
            if(++crosses==1)first=when;
            if(crosses==5)return 8*acos(-1.)/(when-first);
        }
        old=sum;
    }
    throw 1;
}
int main(){
    std::cout<<std::setprecision(16);
    for(double rho:{.5,1.,1.5})for(shifts d:{shifts{3,0,0},shifts{2,2,1}})
    for(int m:{1,4,12,24,32}) {
        std::cout<<rho<<" "<<d[0]<<" "<<m;
        for(double dt:{.01,.005})std::cout<<" "<<measure(d,m,rho,dt);
        std::cout<<"\n";
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'probe'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
rows=[]
for row in raw:
    rho,d,m,a,b=map(float,row.split())
    direction=[3,0,0] if d==3 else [2,2,1]
    k=tau*3*m/240
    K=sum(4*sin(k*j/6)**2 for j in direction)
    exact=sqrt(K*(K+2*rho))
    group=(K+rho)/exact*sum(2*j/3*sin(k*j/3) for j in direction)
    c=sqrt(2*rho)
    rows.append(dict(rho=rho,direction=direction,mode=int(m),k=k,laplacian=K,background_phase_rate=1-rho,sound=c,omega_exact=exact,omega_dt010=a,omega_dt005=b,phase_speed=b/k,radial_group_speed_exact=group,acoustic_relative_error=b/(k*c)-1,numerical_relative_error=b/exact-1))
assert len(rows)==30
err=max(abs(x['numerical_relative_error']) for x in rows)
assert err<1e-4
for r in rows:
    if r['rho']==1:print(r['direction'],r['mode'],r['phase_speed'],r['radial_group_speed_exact'],r['acoustic_relative_error'])
print('errors',max(abs(x['omega_dt010']/x['omega_exact']-1) for x in rows),err)
print('low',[(x['rho'],x['phase_speed']) for x in rows if x['mode']==1])
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
