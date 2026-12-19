"""Magnetic scaling checks for square loops and directional heat correlations."""
from math import pi,sin,sqrt,exp,tanh,ceil,gcd
from pathlib import Path
import tempfile,subprocess,os,json
src=r"""
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
const double pi=acos(-1.);
using V=vector<double>;
int main(){
    cout<<setprecision(17);
    int m,F;
    double xi;
    while(cin>>m>>F>>xi){
        int n=F*m,h=n/2,K=F*m,M=n*3;
        double t=m*m,theta=xi/t;
        V c(n);
        for(int j=0;j<M;j++){
            double q=(j+.5)*pi/M;
            double val=exp(-4*t*(1-cos(q)))/M;
            for(int l=0;l<n;l++)c[l]+=val*(1+(l!=0))*cos(l*q);
        }
        double origin=0,side=0;
        for(int j=0;j<K;j++){
            double b=2*pi*(j+.5)/K;
            V a(2*h+3),v(2*h+3),d(2*h+3);
            int center=h+1;
            for(int x=-h;x<=h;x++)d[center+x]=.5*cos(b+theta*x);
            v[center]=1;
            origin+=c[0];
            for(int l=1;l<n;l++){
                double f=l==1?1.:2.;
                for(int i=1;i<=2*h+1;i++)a[i]=f*(.25*(v[i-1]+v[i+1])+d[i]*v[i])-a[i];
                swap(a,v);
                origin+=c[l]*v[center];
                side+=c[l]*v[center+2*m];
            }
        }
        double ax=0,den=0;
        for(int j=0;j<8*M;j++){
            double q=pi*(j+.5)/(8*M);
            double val=exp(-2*t*(1-cos(q)));
            ax+=val*cos(2*m*q);den+=val;
        }
        cout<<side/origin<<" "<<ax/den<<" "<<side*den/(origin*ax)<<"\n";
    }
}
"""
jobs=[(m,F,xi) for m in (4,8,16,32) for F in (16,20) for xi in (0,pi/60,pi/6,pi/2)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'correlation'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    lines=subprocess.check_output([exe],input=''.join(' '.join(map(str,row))+'\n' for row in jobs),text=True).splitlines()
corr=[]
for (m,F,xi),line in zip(jobs,lines,strict=True):
    tr,ax,ratio=map(float,line.split())
    exact=exp(1-xi/tanh(xi)) if xi else 1
    corr.append(dict(m=m,F=F,xi=xi,transverse=tr,axial=ax,ratio=ratio,limit=exact,error=ratio-exact))
    if F==20:print(m,xi,ratio,exact,ratio-exact)
print('checks',max(abs(a['ratio']-b['ratio']) for a,b in zip(corr,corr[4:]) if a['F']==16))
assert max(abs(a['ratio']-b['ratio']) for a,b in zip(corr,corr[4:]) if a['F']==16)<1e-10
from math import sinh
def dimension(x):
    if x>=45:return 3.,1.
    F,D=1.,0.
    for i in range(1,ceil(45/x)):
        z=i*x
        f=2*z/sinh(z)
        F+=f
        D+=f*(z/tanh(z)-1)
    return 3+2*D/F,1/F
families=[
('fixed area',(2,0,0,0)),
('fast wave',(2,0,0,-.5)),
('large period',(3,0,0,0)),
('growing loop',(3,0,.5,0)),
('growing harmonic',(3,1,0,0)),
('shrinking area',(1,0,-.5,0)),
('low frequency',(2,0,0,.5)),
('growing loop and wave',(3,0,.5,.5)),
('both shrink',(1,0,-.5,-.5)),
('growing label at fixed area',(2,1,0,0))]
rows=[]
for label,(a,b,c,d) in families:
    for n in [16,64,256,1024]:
        p=12*n**a;k=n**b
        h=1/n;L=n**c;w=n**d;m=round(L/h)
        B=2*pi*k/(p*h*h)
        theta=2*pi*((k*m*m)%p)/p
        xi=B*w*w
        r=exp(1-xi/tanh(xi))
        x=xi/k
        ds,f=dimension(x)
        s=2*sin(pi*k/p)
        lb=s/(1+s)*n*n
        assert 2*abs(sin(theta/2))<=xi*(L/w)**2+1e-10
        assert lb<=B+1e-9
        rows.append(dict(case=label,n=n,p=p,k=k,B=B,L=L,w=w,phase=theta,contrast=2*abs(sin(theta/2)),
                        xi=xi,predicted_heat_ratio=r,continuum_dimension=ds,
                        continuum_neutral_fraction=f,lower_squared_gap=lb,upper_squared_gap=B))
    print(label,n,B,theta,xi,r,ds,f)
Path(__file__).with_name('results.json').write_text(json.dumps(dict(measurements=corr,scaling=rows),indent=2)+'\n')
