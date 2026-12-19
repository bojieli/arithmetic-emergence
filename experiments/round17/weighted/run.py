"""Weighted XYW and diagonal XY graph with fixed p*h*h=12."""
import json, math, tempfile, os, subprocess
from pathlib import Path
src=r"""
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <algorithm>
using namespace std;
using V=vector<double>;
const double pi=acos(-1.);
bool below(double x,const V&d,const V&r){
    // Is lambda_min < x? Eliminate first p-1 coordinates of cyclic Jacobi matrix.
    int n=d.size();
    double delta=d[n-1]-x, link=-r[n-1];
    double pivot=d[0]-x;
    for(int i=0;i<n-1;i++){
        if(pivot<=0)return true;
        if(i==n-2)link-=r[i];
        delta-=link*link/pivot;
        if(i==n-2)break;
        link*=r[i]/pivot;
        pivot=d[i+1]-x-r[i]*r[i]/pivot;
    }
    return delta<=0;
}
double solve(int p,int k,double a,double b,double d,double phase){
    V diag(p),r(p);
    for(int i=0;i<p;i++){
        auto ang=[&](int j){return phase+2*pi*((k*j)%p)/p;};
        diag[i]=2*(a+b+d)-2*b*cos(ang(i));
        r[i]=hypot(a+d*cos(ang(i+1)),d*sin(ang(i+1)));
    }
    double lo=0,hi=4*(a+b+d);
    for(int step=0;step<52;step++){
        double mid=(lo+hi)/2;
        if(below(mid,diag,r))hi=mid;else lo=mid;
    }
    return (lo+hi)/2;
}
int shortest(int p,bool diagonal){
    int L=2*int(ceil(2*sqrt(p))),w=2*L+5,m=(w*w-1)/2;
    vector<int> f(w*w,-10000000),g=f;
    f[m]=0;
    for(int n=1;n<=L;n++){
        fill(g.begin(),g.end(),-10000000);
        for(int x=1-n;x<n;x++)for(int y=1-n;y<n;y++){
            int j=m+x*w+y,z=f[j];
            if(z<-1000000)continue;
            g[j+w]=max(g[j+w],z);g[j-w]=max(g[j-w],z);
            g[j+1]=max(g[j+1],z+x);g[j-1]=max(g[j-1],z-x);
            if(diagonal){
                g[j+w+1]=max(g[j+w+1],z+x+1);
                g[j-w-1]=max(g[j-w-1],z-x);
            }
        }
        if(g[m]>=p)return n;
        swap(f,g);
    }
    return -1;
}
int main(){
    cout<<setprecision(17);
    double a,b,d;
    int p,k,n;
    for(int j:{1,2,4,8,16})for(int l:{0,1})cout<<shortest(12*j*j,l)<<" ";
    cout<<"\n";
    while(cin>>a>>b>>d>>p>>k>>n){
        double ans=1e20;
        for(int j=0;j<n;j++)ans=min(ans,solve(p,k,a,b,d,2*pi*j*gcd(k,p)/(n*p)));
        cout<<ans<<"\n";
    }
}
"""

cases=dict(base=(1,1,1,0),stretch=(4,.25,1,0),axial=(1,1,4,0),
           doubled=(4,1,1,0),diagonal=(1,1,1,1),
           matched=(1/math.sqrt(3),1/math.sqrt(3),1,1/math.sqrt(3)))
params=[];tasks=[];N=16
for key,(a,b,c,d) in cases.items():
    D=math.sqrt(a*b+d*(a+b))
    for j in (1,2,4,8,16):
        p=12*j*j
        h=1/j
        params.append((key,p,a,b,c,d,D,h))
        # Numerically restrict sectors using a generous threshold.
        cap=1.5*2*math.pi*D/p
        for k in range(1,p//2+1):
            s=2*math.sin(math.pi*k/p)
            if min(a,b)*s/(1+s)>cap:break
            tasks.append((a,b,d,p,k,N))
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'minimum'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    out=subprocess.check_output([exe],text=True,input=''.join(' '.join(map(str,row))+'\n' for row in tasks))
first,out=out.split('\n',1)
paths=dict(zip([(12*j*j,l) for j in (1,2,4,8,16) for l in (0,1)],map(int,first.split()),strict=True))
values=dict(zip(tasks,map(float,out.split()),strict=True))
rows=[]
for key,p,a,b,c,d,D,h in params:
    cap=1.5*2*math.pi*D/p
    low=[];high=[]
    for k in range(1,p//2+1):
        if (a,b,d,p,k,N) not in values:
            s=2*math.sin(math.pi*k/p)
            low.append(min(a,b)*s/(1+s))
            continue
        v=values[a,b,d,p,k,N]
        # angle period 2*pi*gcd(k,p)/p. Use exact full period sampling below.
        err=(b+d)*(math.pi*math.gcd(k,p)/(N*p))**2
        low.append(v-err)
        high.append(v)
    assert min(high)<cap
    assert min(high)==high[0] and min(low[1:])>high[0]
    gap=math.sqrt(high[0])/h
    gl=math.sqrt(low[0])/h
    pred=math.sqrt(2*math.pi*D/12)
    J=12*int(1/h) if d else 2*(math.isqrt(4*p-1)+1)
    assert J==paths[p,int(bool(d))]
    rows.append(dict(case=key,p=p,h=h,gap_lower=gl,gap_upper=gap,prediction=pred,
        relative_error=gap/pred-1,acoustic_area=12/D,delta=gap*gap*12/D,
        echo_edges=J,echo_product=h*J*gap,neutral_dos_coefficient=1/(6*math.pi**2*D*math.sqrt(c)),
        high_dos_coefficient=1/(5*math.pi*D*D*math.sqrt(c))))
    if p in (12,3072):print(key,p,gl,gap,pred,gap/pred-1,J)
assert max(abs(r['relative_error']) for r in rows if r['p']==3072)<.002
Path(__file__).with_name('results.json').write_text(json.dumps(dict(cases=cases,rows=rows),indent=2)+'\n')
