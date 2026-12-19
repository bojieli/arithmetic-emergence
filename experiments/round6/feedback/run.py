"""Reproducible local energy-lapse experiment. Requires a C++17 compiler."""
import json,subprocess,tempfile,os
from pathlib import Path
src=r"""
#include <vector>
#include <array>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
struct Probe {double start,alpha,travel=0,arrive=-1;int y;};
int main(){
 int n,nstep,mode;double A;
 cout<<setprecision(15);
 while(cin>>n>>nstep>>A>>mode){
 const int V=n*n*n;const double dt=1./nstep,gamma=.15,mu=.36,k=.09;
 auto id=[=](int x,int y,int z){return (((x+n)%n)*n+(y+n)%n)*n+(z+n)%n;};
 int O=id(0,0,0);vector<array<int,4>>adj(V);
 for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++)
 adj[id(x,y,z)]={id(x-1,y,z),id(x+1,y,z),id(x,y-1,z-x),id(x,y+1,z+x)};
 vector<double> q(V),p(V),g(V),v(V),N(V,1.),cs(V,1.),sn(V,0.);
 p[O]=sqrt(2*A);
 auto matter=[&](int i){
 double E=(q[i]*q[i]+p[i]*p[i])/2;
 for(int j:adj[i]){double z=q[i]-q[j];E+=gamma*.25*z*z;}
 return E;
 };
 // Modes: coupled, uncoupled, one-way source, static uniform lapse.
 auto lapse=[&](){
 for(int i=0;i<V;i++){
 N[i]=mode==1?1.:mode==3?.8:exp(-g[i]);
 double t=(mode==2?1.:N[i])*dt*.5;
 cs[i]=cos(t);sn[i]=sin(t);
 }};
 auto rotate=[&](){
 for(int i=0;i<V;i++){
 double a=q[i],b=p[i]; if(mode==0||mode==2)v[i]+=dt*.25*N[i]*(a*a+b*b);
 q[i]=cs[i]*a+sn[i]*b;p[i]=cs[i]*b-sn[i]*a;
 }};
 auto kick=[&](){
 for(int i=0;i<V;i++){
 double f=0;
 double a=-mu*mu*g[i];
 for(int j:adj[i]){
 a+=k*(g[j]-g[i]);
 f+=gamma*(mode==2?1.:(N[i]+N[j])*.5)*(q[j]-q[i]);}
 if(mode==0||mode==2)a+=N[i]*(matter(i)-.5*(q[i]*q[i]+p[i]*p[i]));
 p[i]+=dt*f;v[i]+=dt*a;
 }};
 // Split drift and interaction. The local oscillator part needs its own v kick.
 // rotate() applies the action contribution. kick() applies gradient energy.
 lapse();
 double H0=0,maxerr=0,maxGeom=0,maxLoss=0,minN=1,maxN=0,phase=0,farphase=0,clockq=0,clockp=1;
 auto sample=[&](int t){
 double em=0,eg=0;
 for(int i=0;i<V;i++){
 em+=(mode==2?1.:N[i])*matter(i);
 eg+=.5*(v[i]*v[i]+mu*mu*g[i]*g[i]);
 for(int j:adj[i])eg+=k*.25*(g[i]-g[j])*(g[i]-g[j]);
 }
 if(t==0)H0=em+eg;
 maxerr=max(maxerr,abs(em+eg-H0)/max(H0,1e-12));
 maxGeom=max(eg,maxGeom);maxLoss=max(maxLoss,H0-em);
 };
 sample(0);
 vector<Probe> rays={{0,1,0,-1,0},{0,1,0,-1,3},{2,1,0,-1,0},{0,0,0,-1,0},{0,2,0,-1,0}};
 for(int t=0;t<10*nstep;t++){
   // drift g half step, rotate q,p half, potential kick, rotate half, drift half
   for(int i=0;i<V;i++)g[i]+=.5*dt*v[i];
   lapse();
   rotate();
   kick();
   rotate();
   minN=min(minN,N[O]);maxN=max(maxN,N[O]);
   phase+=dt*N[O];farphase+=dt*N[id(0,3,0)];
   // Independent low-frequency test oscillator, negligible backreaction.
   double u=.2*dt*N[O],oldq=clockq;
   clockq=cos(u)*clockq+sin(u)*clockp;
   clockp=cos(u)*clockp-sin(u)*oldq;
   for(auto &r:rays)if(r.arrive<0&&t>=int(r.start*nstep)){
     double left=dt;
     while(left>0&&r.travel<4){
      int a=int(r.travel),i=id(a-2,r.y,0),j=id(a-1,r.y,0);
      double u=(N[i]+N[j])/2,speed=r.alpha==1?u:r.alpha==0?1.:u*u;
      double need=(a+1-r.travel)/speed;
      if(left>=need){r.travel=a+1;left-=need;}
      else{r.travel+=left*speed;left=0;}
     }
     if(r.travel>=4)r.arrive=(t+1)*dt-left-r.start;
   }
   for(int i=0;i<V;i++)g[i]+=.5*dt*v[i];
   if((t+1)%(nstep/8)==0){lapse();sample(t+1);}
 }
 cout<<H0<<' '<<maxerr<<' '<<maxGeom<<' '<<maxLoss<<' '<<minN<<' '<<maxN<<' '<<phase<<' '<<farphase<<' '<<p[O]<<' '<<q[O]<<' '<<atan2(clockq,clockp)/.2;
 for(auto r:rays)cout<<' '<<r.arrive;
 cout<<'\n';
 }
}
"""
def main():
    conditions=[(9,64,a,0) for a in (0,.25,.5,1.,2.)]+[(9,64,1,m) for m in (1,2,3)]+[(9,h,1,0) for h in (16,32,128)]+[(13,64,1,0)]
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'feedback.cpp';path.write_text(src)
        exe=Path(d)/'feedback'
        subprocess.run([os.environ.get('CXX','clang++'),'-O3','-std=c++17',path,'-o',exe],check=True)
        r=subprocess.run([exe],input=''.join(' '.join(map(str,row))+'\n' for row in conditions),capture_output=True,text=True,check=True)
    names='initial drift geometry_peak matter_loss minN maxN clock_near clock_far p_end q_end test_clock near far late bypass quadratic'.split()
    data=[dict(n=n,steps=h,A=a,mode=m,**dict(zip(names,map(float,row.split())))) for (n,h,a,m),row in zip(conditions,r.stdout.splitlines())]
    assert len(data)==len(conditions)
    assert all(abs(d["test_clock"]-d["clock_near"])<1e-10 for d in data)
    assert all(abs(d['bypass']-4)<1e-10 for d in data)
    assert all(d["drift"]<.0002 for d in data if d['mode']!=2)
    assert all(data[j]["near"]<data[j+1]["near"] for j in range(4))
    assert abs(data[5]['p_end']-data[6]['p_end'])<1e-10 and data[6]['drift']>.7
    assert abs(data[3]['p_end']-data[6]['p_end'])>.1
    assert abs(data[7]['near']-data[7]['far'])<1e-9
    assert abs(data[11]['near']-data[3]['near'])<1e-5
    assert 3.9<data[8]['drift']/data[9]['drift']<4.1
    for d in data:
        if d['quadratic']<0:d['quadratic']=None
    print('All assertions passed')
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
