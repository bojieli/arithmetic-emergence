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
double Emax;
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
    for(int p=192;p<=12288;p*=4){ Emax=2.5*2.5*12/p;
        for(int k=1;k<=p/2;k++){
            double s=2*sin(pi*k/p);
            if(s/(1+s)>Emax)break;
            int g=gcd(p,k),q=p/g;
            if(q%2||q<4)return 1;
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
alpha=pi/6
def free(w):
    return w**3/(6*pi**2)
def integrated(w):
    if w==0:return 0
    t=w*w/alpha
    s=0.
    for odd in range(1,int(t)+1,2):
        s+=sum(k*sqrt(max(0,w*w-alpha*k*odd)) for k in range(1,int(t/odd)+1))
    return free(w)+s/(6*pi)
def total(w):
    return integrated(w)+integrated(sqrt(max(0,w*w-2)))
def limits(p,edges,w):
    h=sqrt(12/p)
    E=(h*w)**2
    lo=free(w)
    hi=lo/sqrt(1-E/4)
    for k,q,j,x,y in edges:
        lo+=2*u(E-max(x,y))/(q*h**3)
        hi+=2*u(E-min(x,y))/(q*h**3)
    return lo,hi
rows=[]
cutoffs=[.25,.5,.7,.75,1.,1.25,1.5,2.,2.5]
for p,edges in bands.items():
    h=sqrt(12/p)
    gap=sqrt(edges[0][3])/h
    count=[]
    for w in cutoffs:
        lo,hi=limits(p,edges,w)
        pred=integrated(w)
        count.append(dict(w=w,lo=lo,hi=hi,prediction=pred,relative_low=lo/pred-1,relative_high=hi/pred-1))
    rows.append(dict(p=p,h=h,gap=gap,count=count))
    print(p,h,gap,max(max(abs(x['relative_low']),abs(x['relative_high'])) for x in count),count[-1])
assert len(rows)==4 and max(x['relative_high'] for x in rows[-1]['count'])<.005
continuum=[]
for w in [.25,.5,.7,.75,1.,1.25,1.5,2.,2.5,4.,8.,16.,32.,64.,128.]:
    r=dict(w=w,phase=integrated(w),full=total(w),neutral=free(w),ratio=integrated(w)/free(w),
           slope=log2(integrated(w)/integrated(w/2)),full_slope=log2(total(w)/total(w/2)),
           to_fifth=integrated(w)/(w**5/(5*pi)))
    print(w,r['ratio'],r['slope'],r['full_slope'],r['to_fifth'])
    continuum.append(r)
assert abs(continuum[-1]['to_fifth']-1)<.0001
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,bands=bands,continuum=continuum),indent=2)+'\n')
