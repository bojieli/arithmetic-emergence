from pathlib import Path
import tempfile,subprocess,json,os
source=r"""
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
using C=complex<double>;
struct U{C z,d;U operator+(U a)const{return {z+a.z,d+a.d};}U operator*(double a)const{return {z*a,d*a};}};
using V=vector<U>;
void solve(double b,int m,bool freefield=false,double k=0,int L=384){
 double a=sqrt(1-b*b),s=a/sqrt(2.),v=b*sqrt(2.),h=1./m,K=4*pow(sin(k/2),2);
 int n=2*L+1;
 V u(n),y(n),acc(n),f(n);
 for(int j=0;j<n;j++){
   double t=tanh(s*(j-L));u[j]={{a*t,b},{a*s*(1-t*t),0}};
 }
 for(int step=0;step<=m*100;step++){
  if(step%(m*10)==0){
   double e=0,core=0,def=0,low=2,D=0,dcore=0,grad=0,gcore=0;int pos=0;
   for(int j=0;j<n;j++){
    double rho=norm(u[j].z),bond=(j?norm(u[j].z-u[j-1].z):0)+(j+1<n?norm(u[j].z-u[j+1].z):0);
    double en=.5*(bond+(freefield?0:(rho-1)*(rho-1)));
    grad+=bond*.5;e+=en;def+=1-rho;D+=norm(u[j].d);
    if(abs(j-L-v*step*h)<=12){core+=en;gcore+=.5*bond;dcore+=norm(u[j].d);}
    if(low>rho){low=rho;pos=j;}
   }
   double x=pos-L;
   if(pos>0&&pos<n-1){
      double l=norm(u[pos-1].z)-low,r=norm(u[pos+1].z)-low;
      if(l+r>0)x+=.5*(l-r)/(l+r);
   }
   cout<<setprecision(15)<<b<<" "<<m<<" "<<freefield<<" "<<k<<" "<<L<<" "<<step*h<<" "<<x<<" "<<1-low<<" "<<def<<" "<<e<<" "<<core/e<<" "<<sqrt(D)<<" "<<sqrt(dcore)<<" "<<grad<<" "<<gcore/grad<<"\n";
  }
  if(step==m*100)break;
  y=u;
  for(int st=0;st<4;st++){
   for(int j=0;j<n;j++){
    U r=y[j],l=y[max(0,j-1)],p=y[min(n-1,j+1)];
    double x=freefield?0:norm(r.z)-1;
    f[j]={C(0,-1)*((2+x)*r.z-l.z-p.z),
          C(0,-1)*((2+x+K)*r.d-l.d-p.d+(freefield?0.:2*real(conj(r.z)*r.d))*r.z)};
   }
   for(int j=0;j<n;j++){
    acc[j]=(st==0?U{}:acc[j])+f[j]*((st==0||st==3)?1.:2.);
    if(st<3)y[j]=u[j]+f[j]*(st==2?h:h*.5);
    else u[j]=u[j]+acc[j]*(h/6.);
   }
  }
 }
}
int main(){
 for(double b:{.7,.85,.95}){solve(b,40);solve(b,40,true);}
 solve(.85,80);solve(.85,40,false,0,512);
 for(double k:{.05,.1,.15,.2,.3,.5})solve(.85,40,false,k);
 solve(.85,80,false,.15);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'test'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
    lines=subprocess.check_output([exe],text=True).splitlines()
fields='b inverse_dt free transverse_k halfsize time position peak_deficit total_deficit energy fraction tangent_norm tangent_core gradient gradient_fraction'.split()
rows=[dict(zip(fields,map(float,line.split()))) for line in lines]
runs=[]
for i in range(0,len(rows),11):
    t=rows[i:i+11];a=t[0];b=t[-1]
    out=dict(trajectory=t,energy_drift=max(abs(r['energy']/a['energy']-1) for r in t),
       deficit_drift=max(abs(r['total_deficit']/a['total_deficit']-1) for r in t),
       growth=b['tangent_norm']/a['tangent_norm'],growth_core=b['tangent_core']/a['tangent_core'])
    print(*[round(b[k],6) for k in fields[:8]+['fraction']],out['energy_drift'],out['deficit_drift'],out['growth'],out['growth_core'])
    runs.append(out)
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
assert len(runs)==15
assert max(r['energy_drift'] for r in runs)<1e-7
assert max(r['deficit_drift'] for r in runs)<1e-8
assert abs(runs[10]['growth']-runs[-1]['growth'])<1e-5
for i in [0,1,2,3,4,5,6,7,10,14]:
    b=runs[i]['trajectory'][-1]
    print(i,b['gradient_fraction'],b['position'],runs[i]['growth'])
