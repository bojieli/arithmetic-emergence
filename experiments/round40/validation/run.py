"""Independent dense pull update. No dependence on other round files."""
from pathlib import Path
import random,math,json,subprocess,tempfile,os
D=Path(__file__).parent
src=r"""
#include <iostream>
#include <array>
#include <iomanip>
#include <cmath>
using namespace std;
using Field=array<double,4500>;
int pos(int x,int y,int w,int r){
 return (((x+10)%10*10+(y+10)%10)*9+(w+9)%9)*5+(r+20)%5;
}
int main(){
 int a,b,scheme,law,da,db,on,flat;double pa,pb,gain;
 int C[]={1,4,6,4,1};
 cout<<setprecision(17);
 while(cin>>a>>b>>scheme>>law>>da>>db>>on>>flat>>pa>>pb>>gain){
    Field u={},p={},f={};
    int T=scheme?4:max(a,b);
    for(int t=0;t<=T+2;t++){
       if(t==(scheme?0:T-b)+da && (on&1)){
          int i=pos(a,0,scheme?4-b:0,0);
          u[i]+=scheme?1./C[b]:1.;
          p[i]+=pa/C[b];
       }
       if(t==(scheme?0:T-a)+db && (on&2)){
          for(int k=0;k<5;k++){
             int i=pos(0,b,scheme?a-4:0,k);
             u[i]+=(flat?.5:(2*k+1)*.1)/(scheme?C[a]:1);
             p[i]+=pb/(5*C[a]);
          }
       }
       double obs=0;
       for(int k=0;k<5;k++)obs+=u[pos(a,b,0,k)];
       cout<<obs<<" ";
       for(int x=0;x<10;x++){
          int J=law==0?x:law==1?0:law==2?-x:x%2;
          for(int y=0;y<10;y++)for(int w=0;w<9;w++)for(int k=0;k<5;k++){
             int i=pos(x,y,w,k);
             double z=u[i];
             double S=u[pos(x-1,y,w,k)]+u[pos(x+1,y,w,k)]+u[pos(x,y-1,w,k-J)]+u[pos(x,y+1,w,k+J)]+u[pos(x,y,w-1,k)]+u[pos(x,y,w+1,k)];
             f[i]=1.72*z-p[i]+.04*S+(z?2*gain*z*log(abs(z)):0.);
          }
       }
       p.swap(u);u.swap(f);
    }
    cout<<"\n";
 }
}
"""
rng=random.Random(4079)
levels=[.1,.3,.5,.7,.9]
c=.04**4
def excess(x,y):
    return .008*(x*math.log1p(y/x)+y*math.log1p(x/y))
def iso(n,x):
    return x*.04**n*((n+1)*(1.72+.008*math.log(x))+.004*n*(n+1)*math.log(.04))
def batch(config):
    q=''.join(' '.join(map(str,z))+'\n' for z in config)
    raw=subprocess.check_output([exe],input=q,text=True)
    return [list(map(float,t.split())) for t in raw.splitlines()]
def near(x,reference):
    return min(range(5),key=lambda i:abs(x-reference[i]))
pairs=[(a,b) for a in range(5) for b in range(5)]
with tempfile.TemporaryDirectory() as tmp:
    exe=tmp+'/dense'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=src,text=True,check=True)
    timed=batch([(a,b,0,0,0,0,3,0,0,0,.004) for a,b in pairs])
    errs=[]
    for (a,b),t in zip(pairs,timed):
        ref=[iso(b,1.)+sum(iso(a,x) for x in levels)+excess(.04**b,x*.04**a) for x in levels]
        errs.append(abs(ref[a*b%5]-t[-2]))
        assert near(t[-2],ref)==a*b%5
    print('original',max(errs))
    cal=batch([(0,d,1,0,0,0,1,0,0,0,.004) for d in range(5)]+[(d,0,1,0,0,0,2,0,0,0,.004) for d in range(5)])
    A=[(t[5]-cal[2][5])/c for t in cal[:5]]
    B=[(t[5]-cal[7][5])/c for t in cal[5:]]
    base=cal[2][5]+cal[7][5]
    ref=[base+excess(c,c*x) for x in levels]
    cases={}
    for name,law,da,db,gain,flat,align in [('product',0,0,0,.004,0,True),('reverse',2,0,0,.004,0,True),
        ('flat',1,0,0,.004,0,True),('parity',3,0,0,.004,0,True),('linear',0,0,0,0,0,False),
        ('uniform',0,0,0,.004,1,False),('late_A',0,1,0,.004,0,True),('late_B',0,0,1,.004,0,True),
        ('uncorrected',0,0,0,.004,0,False)]:
        if name in ('linear','uniform'):
            iso_rows=batch([(0,d,1,0,0,0,1,flat,0,0,gain) for d in range(5)]+[(d,0,1,0,0,0,2,flat,0,0,gain) for d in range(5)])
            aa=[(t[5]-iso_rows[2][5])/c for t in iso_rows[:5]]
            bb=[(t[5]-iso_rows[7][5])/c for t in iso_rows[5:]]
            control=batch([(a,b,1,law,da,db,3,flat,aa[b],bb[a],gain) for a,b in pairs])
            assert max(t[5] for t in control)-min(t[5] for t in control)<1e-16
            cases[name]=control
            continue
        cases[name]=batch([(a,b,1,law,da,db,3,flat,A[b] if align else 0,B[a] if align else 0,gain) for a,b in pairs])
print('calibration',A,B,ref)
report={}
for name,rows in cases.items():
    labels=[near(t[5],ref) for t in rows]
    expected=[a*b%5 for a,b in pairs]
    right=sum(a==b for a,b in zip(labels,expected))
    error=max(abs(t[5]-ref[z]) for t,z in zip(rows,expected))
    print(name,right,error,labels)
    report[name]=dict(correct=right,max_error=error,labels=labels,traces=rows)
print('phase',cases['product'][0])
assert max(errs)<1e-13 and report['product']['max_error']<1e-17
for name,fn in [('reverse',lambda a:-a),('parity',lambda a:a%2),('flat',lambda a:0)]:
    assert report[name]['labels']==[fn(a)*b%5 for a,b in pairs]
M=3.5*c
def recover(y):
    i=next((j for j,z in enumerate(y) if z>.5*c),None)
    if i is None or i+1>=len(y):return None
    if y[i]<2.65*c or y[i]>3.6*c:return None
    delta=1-y[i]/M
    return near((y[i+1]-delta*M)/(1-delta),ref)
def trials(name,jitter,noise,independent=False):
    obs=[]
    for (a,b),t in zip(pairs,cases[name]):
        for _ in range(200):
            d=rng.uniform(0,jitter)
            samples=[0.]*rng.randrange(5)+t
            y=[(1-e)*z+e*prev+rng.gauss(0,noise) for z,prev in zip(samples,[0.]+samples) for e in [rng.uniform(0,jitter) if independent else d]]
            obs.append((y,a*b%5))
    rng.shuffle(obs)
    pred=[recover(y) for y,_ in obs]
    truth=[x for _,x in obs]
    onset=[near(y[next(i for i,z in enumerate(y) if z>.5*c)+1],ref) for y,_ in obs]
    hist=dict(name=name,jitter=jitter,sd=noise,independent=independent,n=len(pred),
        raw_hits=sum(near(y[5],ref)==x for y,x in obs),onset_hits=sum(a==b for a,b in zip(onset,truth)),
        hits=sum(a==b for a,b in zip(pred,truth)),abstentions=pred.count(None))
    print(hist)
    return hist
timing=[trials('product',j,s) for j,s in [(0,0),(.2,0),(.2,1e-10),(.2,5e-10),(.2,1e-9),(.2,1e-8)]]
timing.extend([trials('product',.2,1e-10,True),trials('late_A',.2,1e-9),trials('late_B',.2,1e-9)])
assert timing[1]['hits']==5000
out=dict(seed=4079,original_error=max(errs),calibration_A=A,calibration_B=B,
         codebook=ref,minimum_spacing=min(b-a for a,b in zip(ref,ref[1:])),pairs=pairs,results=report,timing=timing)
(D/'results.json').write_text(json.dumps(out,indent=2)+'\n')
