"""Transverse Hermite stability audit on the selected continuum torus."""
from math import sqrt,hypot
from pathlib import Path
import json
h,q=.6295882304218697,.8651534144943511
O=sqrt(1.2)
def freq(D,b=0):
    return sqrt(D+2.3+sqrt(5.29+4.8*D)) if b else sqrt(D*(D-.2)/(D+2.3+sqrt(5.29+4.8*D)))
def mode(r,j,n,b=0):
    D=(r*h)**2+(j*q)**2+.2*n
    w=freq(D,b)
    v=(D-w*w-2*O*w-.1)/.1 if b else .1/(D-w*w+2*O*w-.1)
    norm=2*(w+O+(w-O)*v*v)
    return w,v,norm
def channels(x,y):
    W,V,_=mode(x,y,0)
    assert freq(25)>W
    rows=[];zero=[]
    for n in range(1,126):
        for r in range(-8,9):
            for j in range(-6,7):
                for b in [0,1]:
                    a=(r,j,b)
                    if (r*h)**2+(j*q)**2+.2*n>25:continue
                    wa,va,na=mode(r,j,n,b)
                    for c in [0,1]:
                        d=(x-r,y-j,c)
                        if a>d or (d[0]*h)**2+(d[1]*q)**2+.2*n>25:continue
                        wb,vb,nb=mode(x-r,y-j,n,c)
                        delta=W-wa-wb
                        row=dict(n=n,a=a,b=d,frequencies=[wa,wb],detuning=delta)
                        if min(wa,wb)==0:
                            zero.append(row)
                            continue
                        assert na>0 and nb>0
                        g=.1*abs((1+V)*(va+vb)+(1-V)*(1-va*vb))/sqrt(na*nb)
                        row.update(coupling=g,threshold=abs(delta)/(2*g) if g else 1e99)
                        rows.append(row)
    nearest=min(rows,key=lambda a:abs(a['detuning']))
    dangerous=min(rows,key=lambda a:a['threshold'])
    print(x,y,nearest,dangerous)
    return dict(pump=[x,y],frequency=W,count=len(rows),zero=zero,nearest=nearest,lowest_threshold_scanned=dangerous)
def study():
    return [channels(x,y) for x,y in [(1,1),(3,-1),(2,3),(4,0),(6,3)]]
import tempfile,subprocess
# Same continuum FFT convention and symplectic composition as round27.
source=r"""
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
const double tau=6.2831853071795864769,O=sqrt(1.2);
template<int N> struct FFT{
 Z root[N];
 int rev[N];
 FFT(){
  for(int j=0;j<N;j++){
   root[j]=polar(1.,-tau*j/N);
   int b=0;for(int k=1;k<N;k*=2)b=b*2+!!(j&k);
   rev[j]=b;
  }
 }
 void rows(Z*x){
  for(int j=0;j<N;j++,x+=N){
   for(int k=0;k<N;k++)if(k<rev[k])swap(x[k],x[rev[k]]);
   for(int r=1;r<N;r*=2)
    for(int a=0;a<N;a+=2*r)
     for(int k=0;k<r;k++){
      Z u=x[a+k],v=root[k*N/(2*r)]*x[a+r+k];
      x[a+k]=u+v;x[a+r+k]=u-v;
     }
  }
 }
 void forward(Z*x){
  rows(x);
  for(int j=0;j<N;j++)for(int k=0;k<j;k++)swap(x[j*N+k],x[k*N+j]);
  rows(x);
 }
 void back(Z*x){
  for(int i=0;i<N*N;i++)x[i]=conj(x[i]);
  forward(x);
  for(int i=0;i<N*N;i++)x[i]=conj(x[i])/double(N*N);
 }
};
template<int N> void evolve(int d,double h,double q,double e,int L,int x,int y,int X,int Y,int T){
 const int M=N*N;
 FFT<N> fft;
 vector<Z> u(M,1),v(M,I*O),w(M,0),p(M,0),a(M),b(M);
 vector<double> D(M);
 auto sq=[](double a){return a*a;};
 for(int i=0;i<M;i++){
  int j=i/N,s=i%N;
  D[i]=sq(h*min(j,N-j))+sq(q*min(s,N-s));
  auto seed=[&](int r,int m,int l,double e,Z &z,Z &t){
   double k=sq(h*r)+sq(q*m)+.2*l,f=sqrt(k+2.3-sqrt(5.29+4.8*k)),g=.1/(k-f*f+2*O*f-.1);
   Z a=polar(1.,tau*(r*s+m*j)/N);
   z+=e*(a+g*conj(a));
   t+=I*e*((O+f)*a+(O-f)*g*conj(a));
  };
  seed(1,1,0,e,u[i],v[i]);seed(3,-1,0,e,u[i],v[i]);seed(2,3,0,e,u[i],v[i]);
  seed(x,y,L,1,w[i],p[i]);
 }
 auto step=[&](double t){
  for(int i=0;i<M;i++){
   a[i]=u[i]+=.5*t*v[i];b[i]=w[i]+=.5*t*p[i];
  }
  fft.forward(a.data());fft.forward(b.data());
  for(int i=0;i<M;i++){a[i]*=-D[i];b[i]*=-D[i]-.2*L;}
  fft.back(a.data());fft.back(b.data());
  for(int i=0;i<M;i++){
   double rho=norm(u[i]),f=.1*log(rho)-1.2;
   v[i]+=t*(a[i]+f*u[i]);
   p[i]+=t*(b[i]+f*w[i]+(.2/rho)*real(conj(u[i])*w[i])*u[i]);
   u[i]+=t*.5*v[i];w[i]+=t*.5*p[i];
  }
 };
 double c=1/(2-cbrt(2.));
 for(int l=0;l<=T*d;l++){
  if(l%(20*d)==0){
   a=u;b=w;fft.forward(a.data());fft.forward(b.data());
   double R=0,low=10;
   for(int i=0;i<M;i++){R+=norm(w[i]);low=min(low,abs(u[i]));}
   cout<<l/d<<" "<<abs(a[6*N+3])/M<<" "<<sqrt(R/M)<<" "<<abs(b[((X+N)%N)*N+((Y+N)%N)])/M<<" "<<low<<"\n";
  }
  if(l==T*d)break;
  step(c/d);step((1-2*c)/d);step(c/d);
 }
}
int main(){
 int N,d,L,x,y,X,Y,T;double h,q,e;cout<<setprecision(16);
 while(cin>>N>>d>>h>>q>>e>>L>>x>>y>>X>>Y>>T){
  if(N==32)evolve<32>(d,h,q,e,L,x,y,X,Y,T);
  else evolve<16>(d,h,q,e,L,x,y,X,Y,T);
 }
}
"""
def tangent():
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'test')
        subprocess.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=source,text=True,check=True)
        for N,d,e,L,x,y,X,Y in [(16,32,0,4,0,1,2,2),(16,32,.03,4,0,1,2,2),(32,32,.03,4,0,1,2,2),(16,64,.03,4,0,1,2,2),(16,32,.03,1,2,-1,2,1)]:
            cfg=[N,d,h,q,e,L,x,y,X,Y,1280]
            txt=subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True)
            arr=[list(map(float,a.split())) for a in txt.splitlines()]
            r=dict(config=cfg,peak_norm_ratio=max(a[2]/arr[0][2] for a in arr),peak_transfer=max(a[3] for a in arr),min_base=min(a[4] for a in arr),trace=arr)
            print(cfg,r['peak_norm_ratio'],r['peak_transfer'],r['min_base'],arr[-1],flush=True)
            assert len(arr)==65 and r['min_base']>.5
            rows.append(r)
    return rows
if __name__=='__main__':
    data=dict(channels=study(),tangents=tangent())
    Path('results.json').write_text(json.dumps(data,indent=2)+'\n')
