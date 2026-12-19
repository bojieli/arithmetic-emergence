"""Fit a common cone and launch factor from a two-receiver experiment."""
import math,json,os,tempfile,subprocess
from pathlib import Path
# Recorded m=1/h, label, launch, mean speed, relative phase rate.
clocks=[(2, 0, 0.6, 0.5788235782789767, 0.810646331863943), (2, 0, 0.8, 0.7264137097709534, 0.6663557683793622), (2, 1, 0.6, 0.5754011089448792, 0.812511761408895), (2, 1, 0.8, 0.7134994049084661, 0.678377090699571), (2, 3, 0.6, 0.5487138089693527, 0.8269840086316148), (2, 3, 0.8, 0.6147239390412538, 0.7698325006222551), (2, 6, 0.6, 0.4671671863482246, 0.8709564573782244), (2, 6, 0.8, 0.3369493289302743, 1.022169099513034), (2, 7, 0.6, 0.4322714760318945, 0.8895185628601368), (2, 7, 0.8, 0.2297387066681114, 1.115940416592076), (4, 0, 0.6, 0.5946724510562167, 0.8026859426464623), (4, 0, 0.8, 0.7813091602163835, 0.6169314102556562), (4, 1, 0.6, 0.5938020784677083, 0.8031604926813769), (4, 1, 0.8, 0.7779528720990644, 0.6200620622334733), (4, 3, 0.6, 0.5868627582334836, 0.8069313286415586), (4, 3, 0.8, 0.7512874782020817, 0.6449480117309361), (4, 6, 0.6, 0.5637878850319439, 0.8194442494840761), (4, 6, 0.8, 0.6644538604949917, 0.7255767315885284), (4, 14, 0.6, 0.43826584517693, 0.8869272728114924), (4, 14, 0.8, 0.2434107048089928, 1.1048354713913333), (8, 0, 0.6, 0.5986660281016404, 0.8006730368037155), (8, 0, 0.8, 0.7953088302604544, 0.6042557476606227), (8, 1, 0.6, 0.5984475628465805, 0.8007921752471179), (8, 1, 0.8, 0.7944618653393619, 0.6050468001468976), (8, 3, 0.6, 0.5967000325384383, 0.8017423598791816), (8, 3, 0.8, 0.78768374722193, 0.6113864689207176), (8, 6, 0.6, 0.590815070044628, 0.80493984151203), (8, 6, 0.8, 0.7649775528432179, 0.6326056719578456), (8, 29, 0.6, 0.4291094354583256, 0.8919926146242246), (8, 29, 0.8, 0.2152339661783976, 1.1299840629524478), (16, 0, 0.6, 0.599666376821843, 0.8001683565100899), (16, 0, 0.8, 0.7988260531508523, 0.6010653885787288), (16, 1, 0.6, 0.5996117068052872, 0.80019817242362), (16, 1, 0.8, 0.798613820170355, 0.6012636880882394), (16, 3, 0.6, 0.5991740967879265, 0.8004361516457721), (16, 3, 0.8, 0.7969125120582137, 0.60285586700707), (16, 6, 0.6, 0.5976965570525711, 0.8012393421524464), (16, 6, 0.8, 0.7911760477089945, 0.6082250498080738), (16, 58, 0.6, 0.4293931948406332, 0.8918764535114946), (16, 58, 0.8, 0.2157797675482382, 1.1297723419934895)]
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
    const double pi=acos(-1.),dt=.2,dk=2*pi/L;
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
    for(int j=0;j<=500;j++){
        C sum=0;
        for(auto &w:spectrum){sum+=w.val;w.val*=w.step;}
        if(norm(sum)>maxi){maxi=norm(sum);when=j*dt;}
    }
    for(auto &w:spectrum)w.val*=polar(1.,501*dt*w.freq);
    double l=when-dt,r=when+dt;
    for(int j=0;j<44;j++){
        double x=l+(r-l)/3,y=r-(r-l)/3;
        if(power(x)>power(y))r=y;else l=x;
    }
    cout<<" "<<(l+r)/2<<" "<<power((l+r)/2)<<" "<<init;
}
int main(){
    cout<<setprecision(17);
    double h,D,k,width,L;
    while(cin>>h>>D>>k>>width>>L){
        peak(h,0,D,k,width,L);
        cout<<"\n";
    }
}
"""
T=8;D=40
def cases():
    for m,r,u,v,R in clocks:
        for k in [0.,1.,2.,3.]:
            for l in ([512,1024] if r==0 and k in (0.,3.) else [512]):
                for d in (D,D+T*v,D-T*v):
                    yield m,d,k,l
args=list(dict.fromkeys(cases()))
inp=''.join(f'{1/m} {d} {k} .3 {l}\n' for m,d,k,l in args)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True,input=inp).splitlines()
obs={key:tuple(map(float,line.split())) for key,line in zip(args,raw)}
assert len(obs)==len(args)
repeat_error=max(abs(obs[m,d,k,512][0]-value[0]) for (m,d,k,l),value in obs.items() if l==1024)
print('count',len(obs),'repeat_error',repeat_error,'min peak',min(t[1] for t in obs.values()))
rows=[];summaries=[]
for m in (2,4,8,16):
    data=[]
    for n,r,u,v,R in clocks:
        if n!=m:continue
        for k in (0.,1.,2.,3.):
            t0,tp,tm=[obs[m,d,k,512][0] for d in (D,D+T*v,D-T*v)]
            p,b=T+tp-t0,T+tm-t0
            assert min(p,b)>0
            beta=(p-b)/(2*T)
            data.append(dict(h=1/m,r=r,u=u,v=v,R=R,k=k,time0=t0,back=p,forward=b,
                beta=beta,signal_interval=math.sqrt(p*b),clock_interval=T*R))
    # Train common beta=b*u against two directly measured observables.
    # Fit c from a known baseline, independent of the moving tracks.
    train=[x for x in data if x['u']==.6 and x['r'] in (0,1) and x['k'] in (0,1)]
    assert len(train)==4
    c=D/(sum(x['time0'] for x in train)/len(train))
    mean_beta=sum(x['beta'] for x in train)/len(train)
    mean_R=sum(x['R'] for x in train)/len(train)
    b=mean_beta/math.hypot(mean_beta,mean_R)/.6
    assert .8*b<1
    for x in data:
        q=x['u']*b
        x.update(fit_velocity=c*q,signal_velocity=c*x['beta'],fit_interval=T*math.sqrt(1-q*q),
            observed_velocity_error=abs(c*x['beta']-x['v']),fit_velocity_error=abs(c*q-x['v']),
            fit_beta_error=abs(q-x['beta']),fit_clock_error=T*abs(math.sqrt(1-q*q)-x['R']),
            pair_interval_error=abs(x['signal_interval']-x['clock_interval']),
            time_asymmetry=abs((x['back']+x['forward'])/2-T))
    def evaluate(ds):
        fields=['observed_velocity_error','fit_velocity_error','fit_beta_error','fit_clock_error','pair_interval_error','time_asymmetry']
        return dict(n=len(ds),maximum={f:max(x[f] for x in ds) for f in fields},
             rms={f:math.sqrt(sum(x[f]**2 for x in ds)/len(ds)) for f in fields})
    held=[x for x in data if x['u']==.8 and x['r'] in (3,6) and x['k'] in (2,3)]
    summary=dict(h=1/m,c=c,b=b,launch_gain=b*c,train=evaluate(train),held=evaluate(held),
        all_fixed=evaluate([x for x in data if x['r']<=6]),near_cutoff=evaluate([x for x in data if x['r']>6 and x['u']==.8]))
    print(1/m,c,b*c,summary['held']['maximum'],summary['near_cutoff']['maximum']['pair_interval_error'])
    print('rms',summary['held']['rms'])
    summaries.append(summary);rows+=data
assert repeat_error<4e-7 and max(x[0] for x in obs.values())<90
assert min(x[1] for x in obs.values())>.7
assert all(x['held']['n']==4 for x in summaries)
assert all(3.9<a['held']['maximum']['pair_interval_error']/b['held']['maximum']['pair_interval_error']<4.1 for a,b in zip(summaries,summaries[1:]))
assert summaries[-1]['near_cutoff']['maximum']['pair_interval_error']>1.
assert summaries[-1]['held']['maximum']['observed_velocity_error']<.0034
Path(__file__).with_name('results.json').write_text(json.dumps(dict(summary=summaries,rows=rows,repeated_box_error=repeat_error),indent=2)+'\n')
