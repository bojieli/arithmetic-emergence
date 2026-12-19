"""Two frames after Einstein radar synchronization, with independent pulse links."""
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
void peak(double h,double v,double D,double k0,double width,double L,double R=0){
    // t counted from the emission. D is the positive separation at emission.
    vector<Wave> spectrum;
    const double pi=acos(-1.),dt=.5,dk=2*pi/L;
    double norm0=0.;
    double cutoff=(v>0?2*acos(v):pi)/h;
    double start=R?-cutoff:k0-8*width;
    double end=R?cutoff:k0+8*width;
    for(int i=ceil(start/dk);i*dk<=end;i++){
        double k=i*dk, freq=2*sin(k*h/2)/h-k*v;
        if(abs(k*h)>=pi)continue;
        double z=((R?freq/R:k)-k0)/width;
        if(abs(z)>8)continue;
        double amplitude=exp(-.5*z*z)*(R?(cos(k*h/2)-v)/R:1.);
        spectrum.push_back({polar(amplitude,k*D),polar(1.,-dt*freq),freq});
        norm0+=amplitude;
    }
    auto power=[&](double t){
        C sum=0.;
        for(auto &w:spectrum)sum+=w.val*polar(1.,-t*w.freq);
        return norm(sum/norm0);
    };
    double maxi=-1,when=-1,init=power(0);
    int steps=R?1800:800;for(int j=0;j<=steps;j++){
        C sum=0;
        for(auto &w:spectrum){sum+=w.val;w.val*=w.step;}
        if(norm(sum)>maxi){maxi=norm(sum);when=j*dt;}
    }
    for(auto &w:spectrum)w.val*=polar(1.,(steps+1)*dt*w.freq);
    double l=when-dt,r=when+dt;
    for(int j=0;j<44;j++){
        double x=l+(r-l)/3,y=r-(r-l)/3;
        if(power(x)>power(y))r=y;else l=x;
    }
    cout<<" "<<(l+r)/2<<" "<<power((l+r)/2)<<" "<<init;
}
int main(){
    cout<<setprecision(17);
    double h,v,D,k,L,R;
    while(cin>>h>>v>>D>>k>>L>>R){
        peak(h,v,D,k,R?.04:.25,L,R);
        cout<<"\n";
    }
}
"""
frames=[(m,0,0,0,1) for m in (2,4,8,16)]+[t for t in clocks if t[1] in (0,3)]
def cases():
    for m,r,u,v,R in frames:
        for k in (0,1,2):
            for d in (16,32,48):
                for sign in (1,-1):
                    yield m,sign*v,d,k,1024
                    if r==0 and d==48 and k in (0,2):yield m,sign*v,d,k,2048
args=list(dict.fromkeys(cases()))
inp=''.join(f'{1/m} {v} {d} {k} {l} 0\n' for m,v,d,k,l in args)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True,input=inp).splitlines()
obs={key:tuple(map(float,line.split())) for key,line in zip(args,raw)}
assert len(obs)==len(args)
repeat=max(abs(obs[m,v,d,k,1024][0]-z[0]) for (m,v,d,k,l),z in obs.items() if l==2048)
print('count',len(obs),'repeat',repeat,'height',min(x[1] for x in obs.values()),'last',max(x[0] for x in obs.values()))
rows=[];summary=[]
for m in (2,4,8,16):
    rest={}
    for n,r,u,v,R in frames:
        if n!=m:continue
        def times(d,k):
            return [obs[m,s*v,d,k,1024][0] for s in (1,-1)]
        f,b=times(16,0)
        rho=R*(f+b)/32
        delta=R*(b-f)/32
        Vfromlab=rest['rho']*v if v else 0
        Vfrommov=rho*v/(R-delta*v)
        Qfromlab=R
        Qfrommov=1/(R-delta*v)
        if v==0:rest['rho']=rho
        for k in (0,1,2):
            for d in (16,32,48):
                fp,bp=times(d,k)
                tp,tb=R*fp+delta*d,R*bp-delta*d
                cf,cb=rho*d/tp,rho*d/tb
                rt=2*rho*d/(R*(fp+bp))
                if v==0:rest[d,k]=rt
                # Change synchronization by adding .05 x' to t'
                cf2,cb2=rho*d/(tp+.05*rho*d),rho*d/(tb-.05*rho*d)
                assert abs(2/(1/cf2+1/cb2)-rt)<1e-12
                rows.append(dict(h=1/m,r=r,u=u,v=v,R=R,k=k,d=d,rho=rho,delta=delta,
                    forward=fp,backward=bp,cf=cf,cb=cb,rt=rt,rest_rt=rest[d,k],preferred=rt/rest[d,k]-1,
                    cf_alt=cf2,cb_alt=cb2,ratio_lab=Qfromlab,ratio_moving=Qfrommov,beta_lab=Vfromlab,beta_moving=Vfrommov))
    allm=[e for e in rows if e['h']==1/m]
    held=[e for e in allm if e['u']==.8 and e['k'] in (1,2) and e['d'] in (32,48)]
    base=[e for e in allm if e['u']==.8 and e['k']==0 and e['d'] in (32,48)]
    ref=[e for e in held if e['r']==0 and e['k']==2 and e['d']==48][0]
    sr=dict(h=1/m,max_two_way=max(abs(e['preferred']) for e in held),max_one_way=max(abs(e['cf']-e['cb']) for e in held),
            max_clock_reciprocity=max(abs(e['ratio_lab']-e['ratio_moving']) for e in held),
            max_speed_reciprocity=max(abs(e['beta_lab']-e['beta_moving']) for e in held),
            max_base=max(abs(e['preferred']) for e in base))
    print(sr,ref)
    summary.append(sr)
    # Separate test with equal local frequencies and equal calibrated radar length.
extra=[]
for e in rows:
    if e['k']!=0 or e['d']!=16:continue
    for k in (.0,.3,.45):
        for L in [2048,4096]:
            for sign in [1,-1]:
                extra.append((e,sign,k,L))
inp=''.join(f"{e['h']} {s*e['v']} {240/e['rho']} {k} {L} {e['R']}\n" for e,s,k,L in extra)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'signal'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True,input=inp).splitlines()
out=[list(map(float,r.split())) for r in raw]
print('matched',max(e[0] for e in out),min(e[1] for e in out),max(e[2] for e in out))
print('repeat',max(abs(out[j][0]-out[j+2][0]) for j in range(len(out)) if j%4<2))
local=[]
ref={}
for i in range(0,len(out),4):
    e,sign,k,L=extra[i]
    fp,bp=out[i][0],out[i+1][0]
    ratio=480/(e['R']*(fp+bp))
    if not e['v']:ref[e['h'],k]=ratio
    local.append(dict(h=e['h'],r=e['r'],v=e['v'],u=e['u'],R=e['R'],carrier=k,forward=fp,backward=bp,ratio=ratio,ref=ref[e['h'],k],relative=ratio/ref[e['h'],k]-1))
for hh in [.5,.25,.125,.0625]:
    print(hh,[(e['r'],e['carrier'],e['relative']) for e in local if e['h']==hh and e['u']==.8])
for x in local:
    z=next(q for q in local if q['carrier']==0 and all(q[f]==x[f] for f in ('u','h','r')))
    x['double_ratio']=(1+x['relative'])/(1+z['relative'])-1
    if x['r']==0 and x['carrier']==.45 and x['u']==.8: print('double ratio',x['h'],x['double_ratio'])
assert max(e[0] for e in out)<850 and max(e[2] for e in out)<.025
assert max(abs(out[j][0]-out[j+2][0]) for j in range(len(out)) if j%4<2)<5e-6
assert max(abs(e['cf']-1) for e in rows if e['d']==16 and e['k']==0)<1e-11
assert max(z[0] for z in obs.values())<350 and repeat<2e-6
Path(__file__).with_name('results.json').write_text(json.dumps(dict(rows=rows,summary=summary,repeat=repeat,local=local),indent=2)+'\n')
