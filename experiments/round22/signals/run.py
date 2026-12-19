"""Transport distinct Gaussian timing pulses with two receiver trajectories."""
import math,json,tempfile,subprocess,os
from pathlib import Path
# m=1/h, rotor harmonic, mean charge speed and phase rate from round21/boost
clocks=[(2, 0, 0.7264137097709534, 0.6663557683793622), (2, 1, 0.7134994049084661, 0.678377090699571), (2, 3, 0.6147239390412538, 0.7698325006222551), (2, 6, 0.3369493289302743, 1.022169099513034), (2, 7, 0.2297387066681114, 1.115940416592076), (4, 0, 0.7813091602163835, 0.6169314102556562), (4, 1, 0.7779528720990644, 0.6200620622334733), (4, 3, 0.7512874782020817, 0.6449480117309361), (4, 6, 0.6644538604949917, 0.7255767315885284), (4, 14, 0.2434107048089928, 1.1048354713913333), (8, 0, 0.7953088302604544, 0.6042557476606227), (8, 1, 0.7944618653393619, 0.6050468001468976), (8, 3, 0.78768374722193, 0.6113864689207176), (8, 6, 0.7649775528432179, 0.6326056719578456), (8, 29, 0.2152339661783976, 1.1299840629524478), (16, 0, 0.7988260531508523, 0.6010653885787288), (16, 1, 0.798613820170355, 0.6012636880882394), (16, 3, 0.7969125120582137, 0.60285586700707), (16, 6, 0.7911760477089945, 0.6082250498080738), (16, 58, 0.2157797675482382, 1.1297723419934895)]
src=r"""
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
using C=complex<double>;
struct Wave{C val,step;double freq;};
void peak(double h,double v,double D,double k0,double width,double L){
    // t counted from the emission. D is the positive separation at emission.
    vector<Wave> spectrum;
    const double pi=acos(-1.),dt=.25,dk=2*pi/L;
    double norm0=0.;
    for(int i=ceil((k0-8*width)/dk);i*dk<=k0+8*width;i++){
        double k=i*dk, freq=2*sin(k*h/2)/h-k*v;
        if(abs(k*h)>=pi)continue;
        double amplitude=exp(-.5*pow((k-k0)/width,2));
        spectrum.push_back({polar(amplitude,k*D),polar(1.,-dt*freq),freq});
        norm0+=amplitude;
    }
    auto power=[&](double t){
        C sum=0.;
        for(auto &w:spectrum)sum+=w.val*polar(1.,-t*w.freq);
        return norm(sum/norm0);
    };
    double maxi=-1,when=-1,init=power(0);
    for(int j=0;j<=1200;j++){
        C sum=0;
        for(auto &w:spectrum){sum+=w.val;w.val*=w.step;}
        if(norm(sum)>maxi){maxi=norm(sum);when=j*dt;}
    }
    for(auto &w:spectrum)w.val*=polar(1.,1201*dt*w.freq);
    double l=when-dt,r=when+dt;
    for(int j=0;j<44;j++){
        double x=l+(r-l)/3,y=r-(r-l)/3;
        if(power(x)>power(y))r=y;else l=x;
    }
    cout<<" "<<(l+r)/2<<" "<<power((l+r)/2)<<" "<<init;
}
int main(){
    cout<<setprecision(17);
    double h,v,R,k,width,L;
    while(cin>>h>>v>>R>>k>>width>>L){
        for(int j=0;j<2;j++){
            peak(h,0,25+4*j*v/R,k,width,L);
            peak(h,v,25+4*j*v,k,width,L);
        }
        cout<<"\n";
    }
}
"""
cases=[]
for m,r,v,R in clocks:
    for k,w in [(0,.2),(0,.4),(2,.2),(2,.4)]:
        cases.append((m,r,v,R,k,w,1024))
    if r==0:
        for k,w in [(0,.2),(2,.4)]:
            cases.append((m,r,v,R,k,w,2048))
        for k,w in [(0,.2),(2,.2)]:
            cases.append((m,r,v,math.sqrt(1-v*v),k,w,1024))
inp=''.join(f'{1/m} {v} {R} {k} {width} {L}\n' for m,r,v,R,k,width,L in cases)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True,input=inp).splitlines()
    # Diagnostic only. Choose a carrier that shrinks the difference for r=6.
    m,r,v,R=next(t for t in clocks if t[0]==16 and t[1]==6)
    left,right=2.,3.
    for j in range(12):
        k=(left+right)/2
        line=subprocess.check_output([exe],text=True,input=f'{1/m} {v} {R} {k} .2 1024\n').strip()
        d=list(map(float,line.split()))[::3]
        err=4/(4/R+d[2]-d[0])-4/(R*(4+d[3]-d[1]))
        if j==11:
            cases.append((m,r,v,R,k,.2,1024))
            raw.append(line)
            print('tuned',k,err)
        if err>0:right=k
        else:left=k
assert len(raw)==len(cases)
rows=[]
for params,values in zip(cases,raw):
    m,r,v,R,k,width,L=params
    a=list(map(float,values.split()))
    t=a[::3]
    Ds=4/(4/R+t[2]-t[0])
    Dr=4/(R*(4+t[3]-t[1]))
    row=dict(h=1/m,r=r,v=v,R=R,k=k,width=width,L=L,ideal_clock=abs(R-math.sqrt(1-v*v))<1e-10,
        flight_times=t,heights=a[1::3],initial=a[2::3],Ds=Ds,Dr=Dr,difference=abs(Ds-Dr),
        analytic_flat=abs(R/(1+v)-(1-v)/R),ideal_D=math.sqrt((1-v)/(1+v)))
    rows.append(row)
for m in (2,4,8,16):
    for k,w in [(0,.2),(0,.4),(2,.2),(2,.4)]:
        u=[e for e in rows if e['h']==1/m and e['k']==k and e['width']==w and e['r']<=6 and e['L']==1024 and not e['ideal_clock']]
        print(m,k,w,'max',max(x['difference'] for x in u),'r0',u[0]['Ds'],u[0]['Dr'])
    print('ideal',[(x['k'],x['difference']) for x in rows if x['h']==1/m and x['ideal_clock']])
print('peak height',min(min(r['heights']) for r in rows),'initial',max(max(r['initial']) for r in rows),'longest',max(max(r['flight_times']) for r in rows))
diff=[max(abs(a-b) for a,b in zip(row['flight_times'],ref['flight_times'])) for row in rows if row['L']==2048 for ref in rows if ref['L']==1024 and all(row[k]==ref[k] for k in ('r','v','R','k','width'))]
print('repeat',max(diff))
assert len(diff)==8 and max(diff)<4e-6
assert min(min(r['heights']) for r in rows)>.25
assert max(max(r['initial']) for r in rows)<2e-11
assert rows[-1]['difference']<1e-6
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
