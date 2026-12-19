"""Only Python standard library and C++17 required."""
from pathlib import Path
from math import pi,sqrt,sin,cos,log2,isqrt,acos
import tempfile,subprocess,os,json
code=r"""
#include <cmath>
#include <vector>
#include <algorithm>
#include <numeric>
#include <iostream>
#include <iomanip>
using namespace std;
const double pi=acos(-1.);
const double Emax=sqrt(1.64)-1;
using Vec=vector<double>;
int count(const Vec &d,const Vec &sq,double E){
    double prev=1;int below=0;
    for(int j=0;j<(int)d.size();++j){
       double x=d[j]-E-sq[j]/prev;
       if(abs(x)<1e-30)x=-1e-30;
       below+=x<0;
       prev=x;
    }
    return below;
}
Vec edge(int q,int k,bool shifted){
    Vec out;
    for(int sign:{-1,1}){
       Vec d,sq;
       int m=q/2;
       for(int j=shifted?0:(sign<0?1:0); j< (shifted?m:(sign<0?m:m+1));++j){
           double x=4-2*cos(2*pi*k*(j+(shifted?.5:0.))/q);
           if(shifted&&j==0)x-=sign;
           if(shifted&&j==m-1)x+=sign;
           d.push_back(x);
           sq.push_back(sq.empty()?0:(!shifted&&sign>0&&(j==1||j==m))?2:1);
       }
       int n=count(d,sq,Emax+.001);
       for(int i=0;i<n;++i){
           double l=0,h=Emax+.001;
           for(int b=0;b<44;b++){
               double a=(l+h)/2;
               if(count(d,sq,a)>i)h=a;else l=a;
           }
           out.push_back((l+h)/2);
       }
    }
    sort(out.begin(),out.end());return out;
}
int main(){
    cout<<setprecision(17);
    for(int p=32;p<=2048;p*=2){
        for(int k=1;k<=p/2;k++){
            double s=2*sin(pi*k/p);
            if(s/(1+s)>Emax)break;
            int g=gcd(p,k),q=p/g;
            Vec a=edge(q,k/g,0),b=edge(q,k/g,1);
            for(int j=0;j<int(max(a.size(),b.size()));j++){
                cout<<p<<" "<<k<<" "<<q<<" "<<j<<" "<<(j<int(a.size())?a[j]:Emax+.001)<<" "<<(j<int(b.size())?b[j]:Emax+.001)<<"\n";
            }
        }
    }
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'edges'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',str(exe)],input=code,text=True,check=True)
    raw=subprocess.check_output([str(exe)],text=True)
bands={}
for line in raw.splitlines():
    p,k,q,j,x,y=line.split()
    bands.setdefault(int(p),[]).append((int(k),int(q),int(j),float(x),float(y)))
def u(t):return 0 if t<=0 else acos(1-t/2)/pi
def neutral(e,n):
    # integrand monotone on positive octant, bound by left and right sums
    a=[4*sin(pi*i/(2*n))**2 for i in range(n)]
    top=bottom=0.0
    for i,x in enumerate(a):
        if x>=e:break
        for j,y in enumerate(a):
            if x+y>=e:break
            t=u(e-x-y)
            top+=t
            if i*j:bottom+=t
    return bottom/n**2,top/n**2
freq=[.05,.10,.20,.40,.80]
values={w:neutral(sqrt(1+w*w)-1,8192) for w in freq}
rows=[]
for p,edges in bands.items():
    lam=min(min(x,y) for k,q,j,x,y in edges)
    assert edges[0][3]==lam
    theta=2*pi/p
    s=2*sin(pi/p)
    assert s/(1+s)<=lam<=theta
    assert (2*sin(2*pi/p))/(1+2*sin(2*pi/p))>theta
    omega=sqrt(lam*(lam+2))
    echo=2*(isqrt(4*p-1)+1)
    rr=dict(p=p,echo=echo,lam=lam,gap=omega,ratio=omega/sqrt(4*pi/p),product=omega*echo,counts=[])
    for w in freq:
        e=sqrt(1+w*w)-1
        a,b=values[w]
        for k,q,j,x,y in edges:
            a+=2*u(e-max(x,y))/q
            b+=2*u(e-min(x,y))/q
        row=dict(omega=w,lo=a/p,hi=b/p)
        if rr['counts']:
            prev=rr['counts'][-1]
            row.update(dlo=log2(row['lo']/prev['hi']),dhi=log2(row['hi']/prev['lo']))
        rr['counts'].append(row)
    print(p,omega,omega*echo,[(round(r['dlo'],3),round(r['dhi'],3)) for r in rr['counts'][1:]])
    rows.append(rr)
data=dict(rows=rows,bands=bands)
Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
