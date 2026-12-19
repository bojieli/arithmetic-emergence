"""Dimensionless unit O(4) hedgehog, variational and boosted-slice diagnostics."""
import math as m, json, tempfile, subprocess, os
from pathlib import Path
pi=m.pi
def solve(R,n,k=1):
    N=R*n;h=1/n
    f=[pi*(1-i*h/m.sqrt(i*i*h*h+2.5*k)) for i in range(N+1)]
    f[-1]=0.
    def evaluate(f,full=True):
        e2=[];e4=[]
        if full:g=[0.]*(N+1);d=[0.]*(N+1);a=[0.]*N
        for i in range(N):
            r=(i+.5)*h;u=(f[i+1]-f[i])*n;t=(f[i+1]+f[i])*.5
            x=m.sin(t)**2;y=u*u;r2=r*r
            e2.append(.5*r2*y+x);e4.append(k*x*(y+.5*x/r2))
            if full:
                s=m.sin(2*t);b=.5*r2+k*x
                p=.5*h*s*(1+k*(y+x/r2))
                g[i]+=p-2*b*u; g[i+1]+=p+2*b*u
                z=.25*h*(2*m.cos(2*t)*(1+k*(y+x/r2))+k*s*s/r2)
                d[i]+=z-2*k*s*u+2*b*n
                d[i+1]+=z+2*k*s*u+2*b*n
                a[i]=z-2*b*n
        E=m.fsum(e2)*h;F=m.fsum(e4)*h
        if full:return E,F,g,d,a
        return E+F
    for it in range(30):
        E,F,g,d,a=evaluate(f)
        pivots=[]
        for i in range(1,N):
            if i>1:
                q=a[i-1]/d[i-1];d[i]-=q*a[i-1];g[i]-=q*g[i-1]
            if d[i]<=0:raise ValueError((R,n,i,it,d[i]))
            pivots.append(d[i])
        step=[0.]*(N+1)
        for i in range(N-1,0,-1):step[i]=(-g[i]-a[i]*step[i+1])/d[i]
        scale=1
        if max(map(abs,step))<1e-12:break
        while scale>1e-6:
            cand=[x+scale*y for x,y in zip(f,step)]
            if evaluate(cand,False)<=E+F+1e-14:break
            scale*=.5
        assert scale>1e-6
        f=cand
    else:raise ValueError('no convergence')
    E,F,g,_,_=evaluate(f)
    assert all(x>y for x,y in zip(f,f[1:]))
    i=next(i for i,x in enumerate(f) if x<pi/2)
    radius=h*(i-1+(f[i-1]-pi/2)/(f[i-1]-f[i]))
    degree=2/pi*m.fsum((x-y)*m.sin(.5*(x+y))**2 for x,y in zip(f,f[1:]))
    r=dict(R=R,n=n,k=k,E2=4*pi*E,E4=4*pi*F,mass=4*pi*(E+F),ratio=(E+F)*2/(3*pi),B=degree,r_half=radius,slope=(f[1]-pi)*n,virial=(F-E)/(F+E),min_pivot=min(pivots),max_gradient=max(map(abs,g[1:-1])),iterations=it)
    print(r,flush=True)
    return r,f
if __name__=='__main__':
    results=[]
    for R,n,k in [(12,80,1),(24,80,1),(48,20,1),(48,40,1),(48,80,1),(48,160,1),(24,160,.25),(96,40,4)]:
        r,F=solve(R,n,k);results.append(r)
        if R==48 and n==160:f=F
    src=r"""
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
using namespace std;
struct A{
 double a,b,c,d;
 A operator+(A y)const{return {a+y.a,b+y.b,c+y.c,d+y.d};}
 A operator-(A y)const{return {a-y.a,b-y.b,c-y.c,d-y.d};}
 A operator*(double t) const{return {a*t,b*t,c*t,d*t};}
 double dot(A y) const{return a*y.a+b*y.b+c*y.c+d*y.d;}
 double sq()const{return dot(*this);}
};
double area(A u,A v){return u.sq()*v.sq()-u.dot(v)*u.dot(v);}
double det(A a,A b,A c,A d){
 double xy=c.a*d.b-c.b*d.a,xz=c.a*d.c-c.c*d.a,xw=c.a*d.d-c.d*d.a;
 double yz=c.b*d.c-c.c*d.b,yw=c.b*d.d-c.d*d.b,zw=c.c*d.d-c.d*d.c;
 return (a.a*b.b-a.b*b.a)*zw-(a.a*b.c-a.c*b.a)*yw+(a.a*b.d-a.d*b.a)*yz+
 (a.b*b.c-a.c*b.b)*xw-(a.b*b.d-a.d*b.b)*xz+(a.c*b.d-a.d*b.c)*xy;
}
int main(){
 vector<double> f;double t;while(cin>>t)f.push_back(t);
 double scale=1;
 auto field=[&](double x,double y,double z){
   double r=sqrt(x*x+y*y+z*z),u=160*r/scale;int j=int(u);
   if(j+1>=(int)f.size())return A{1,0,0,0};
   if(r==0)return A{-1,0,0,0};
   double a=f[j]+(u-j)*(f[j+1]-f[j]),b=sin(a)/r;
   return A{cos(a),x*b,y*b,z*b};
 };
 for(double scl:{1.,.75,.5,.375,.25,.1875,.125,.09375,.0625,.03125,.015625,.0078125}){
 scale=scl;
 for(double v:{0.,.6,-.6}){
  if(scale!=1&&v!=0)continue;
  for(int n:{1,2,4,8,16,32}){
   if(scale!=1&&n!=8&&n!=2)continue;
   if(v<0&&n!=16)continue;
   for(int L:{8,12}){
    if(L==12&&n!=16)continue;
    double g=1/sqrt(1-v*v),h=1./n,H=0,P=0,Q=0,V=8*h*h*h;
    for(int i=0;i<L*n;i++)for(int j=0;j<L*n;j++)for(int k=0;k<=j;k++){
      double x=g*(i+.5)*h,y=(j+.5)*h,z=(k+.5)*h;
      A a=field(x,y,z);
      A dx=(field(x+g*h,y,z)-field(x-g*h,y,z))*(.5*n);
      A dy=(field(x,y+h,z)-field(x,y-h,z))*(.5*n);
      A dz=(field(x,y,z+h)-field(x,y,z-h))*(.5*n);
      A dt=(field(x-g*v*h,y,z)-field(x+g*v*h,y,z))*(.5*n);
      double e=dx.sq()+dy.sq()+dz.sq()+dt.sq()+area(dx,dy)+area(dx,dz)+area(dy,dz)+area(dt,dx)+area(dt,dy)+area(dt,dz);
      double p=-dt.dot(dx)*(1+dy.sq()+dz.sq())+dt.dot(dy)*dx.dot(dy)+dt.dot(dz)*dx.dot(dz);
      double volume=j==k?V:2*V;
      H+=.5*e*volume;P+=p*volume;Q-=det(a,dx,dy,dz)*volume/(2*M_PI*M_PI);
    }
    cout<<setprecision(15)<<scale<<" "<<v<<" "<<n<<" "<<L<<" "<<H<<" "<<P<<" "<<Q<<" "<<sqrt(H*H-P*P)<<"\n";
   }
  }
 }
}
}
"""
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'boost'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
        raw=subprocess.check_output([exe],input='\n'.join(map(str,f)),text=True)
    print(raw)
    cart=[dict(zip('scale velocity n halfwidth energy momentum winding invariant_mass'.split(),map(float,line.split()))) for line in raw.splitlines()]
    ref=results[5]
    scales=[dict(scale=l,quadratic=l*ref['E2'],quartic=ref['E4']/l,total=l*ref['E2']+ref['E4']/l) for l in (1/16,1/8,1/4,1/2,1,2,4)]
    fine=[c for c in cart if c['n']==32]
    assert len(fine)==2 and all(abs(c['winding']-1)<.002 for c in fine)
    assert all(abs(c['invariant_mass']/ref['mass']-1)<.003 for c in fine)
    assert abs(fine[0]['energy']-fine[1]['invariant_mass'])<.01
    assert abs(ref['B']-1)<1e-6 and ref['max_gradient']<1e-9
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(radial=results,scales=scales,cartesian=cart),indent=2)+'\n')
