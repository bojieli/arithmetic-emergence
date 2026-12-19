"""Python 3, embedded C++17 solves tiny least squares systems. No external modules."""
import json, math, random, tempfile, subprocess, os
from pathlib import Path
seed=52071
rng=random.Random(seed)
W,H=7,5
n=W*H
ids=list(range(n))
rng.shuffle(ids)
def index(x,y):return ids[x%W+W*(y%H)]
def graph(edges):
    G=[{} for i in range(n)]
    for x in range(W):
        for y in range(H):
            for dx,dy,w in edges:
                for sign in [-1,1]:
                    G[index(x,y)][index(x+sign*dx,y+sign*dy)]=w
    return G
true=graph([(1,0,.8),(0,1,.45),(1,1,.3)])
reflect=graph([(1,0,.8),(0,1,.45),(1,-1,.3)])
axis=graph([(1,0,1.1),(0,1,.45)])
long=graph([(1,0,.8),(0,2,.9),(1,1,.3)])
def law(now,prev,G=true,hidden=False):
    out=[]
    for i,x in enumerate(now):
        nonlinear=.1*x*math.log(max(1e-200,x*x))
        if hidden: nonlinear-=2*math.copysign(max(0,abs(x)-2.)**3,x)
        out.append(2*x-prev[i]+.0625*(sum(w*(now[j]-x) for j,w in G[i].items())-1.3*x+nonlinear))
    return out
def prepare(k,kind):
    r=random.Random(seed+k)
    x=[r.uniform(-1,1) for i in range(n)]
    v=[r.uniform(-.35,.35) for i in range(n)]
    if kind=='stripe':
        for i in range(n):x[ids[i]],v[ids[i]]=x[ids[i%W]],v[ids[i%W]]
    if kind=='kick':
        x=[0.]*n
        x[k%n]=1.
        v=[0.]*n
    if kind=='strong':x=[3*a for a in x]
    if kind=='smooth':
        for i in range(n):
            a,b=i%W,i//W
            x[ids[i]]=.6*math.cos(math.tau*a/W+.15*k)+.45*math.sin(math.tau*b/H+.23*k)
            v[ids[i]]=.1*math.cos(math.tau*(a/W+b/H)+k)
    return [[a-b for a,b in zip(x,v)],x]
def records(k,N,kind='random',noise=0):
    out=[]
    r=random.Random(4499)
    for i in range(k,k+N):
        a,b=prepare(i,kind)
        c=law(b,a)
        d=law(c,b)
        out.append([[v+r.gauss(0,noise) for v in q] for q in (c,b,a,d)])
    return out
# Model library. Dense models see only permuted channels and time order.
models=[('onsite',2,'log','onsite'),('linear',2,'none','dense'),
        ('one',1,'log','dense'),('cubic',2,'cubic','dense'),
        ('saturation',2,'saturation','dense'),('hinges',2,'hinges','dense'),
        ('log3',3,'log','dense'),('log2',2,'log','dense'),
        ('axes',2,'log','axis'),('reflected',2,'log','reflect'),
        ('long',2,'log','long'),('unrestricted',3,'every','dense')]
knots=(.02,.04,.08,.15,.25,.4,.6,.85)
def features(x,kind):
    if kind=='none':return []
    if kind=='every':return [math.copysign(max(abs(x)-k,0),x) for k in (.05,.15,.35,.65,.85)]
    if kind=='log':return [x*math.log(max(x*x,1e-200))]
    if kind=='cubic':return [x**3]
    if kind=='saturation':return [math.tanh(x)]
    return [math.copysign(max(abs(x)-k,0),x) for k in knots]
def allowed(i,which):
    if which=='dense':return list(range(n))
    if which=='onsite':return [i]
    return [i]+sorted(dict(axis=axis,reflect=reflect,long=long)[which][i])
# Least squares, Householder QR. No graph, update or expected constants in this solver.
cpp=r"""
#include <cstdio>
#include <cmath>
#include <vector>
using namespace std;
int main(){
 int m,p;
 while(fread(&m,sizeof(int),1,stdin)==1 && fread(&p,sizeof(int),1,stdin)==1){
    vector<double>a((p+1)*m),z(p);
    if(fread(a.data(),sizeof(double),a.size(),stdin)!=a.size())return 1;
    for(int k=0;k<p;k++){
      auto u=&a[k*m];
      double ss=0;
      for(int i=k;i<m;i++)ss+=u[i]*u[i];
      double h=-copysign(sqrt(ss),u[k]);
      if(abs(h)<1.e-13)return 2;
      u[k]-=h;
      for(int j=k+1;j<=p;j++){
        auto v=&a[j*m];double l=0;
        for(int i=k;i<m;i++)l+=u[i]*v[i];
        l/=-u[k]*h;
        for(int i=k;i<m;i++)v[i]-=l*u[i];
      }
      u[k]=h;
    }
    for(int j=p-1;j>=0;j--){
      z[j]=a[p*m+j];
      for(int k=j+1;k<p;k++)z[j]-=z[k]*a[k*m+j];
      z[j]/=a[j*m+j];
    }
    for(double x:z)printf("%.17g ",x);puts("");
 }
}"""
# Binary input avoids converting millions of numbers to text.
import struct,array
tmp=tempfile.TemporaryDirectory()
exe=Path(tmp.name)/'solve'
subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=cpp,text=True,check=True)
def fit(train,model):
    name,L,kind,G=model
    buf=bytearray()
    for i in range(n):
        channels=allowed(i,G)
        columns=[[r[t][j] for r in train] for t in range(L) for j in channels]
        for j in (channels if kind=='every' else [i]):
            columns.extend(zip(*(features(r[0][j],kind) for r in train)))
        buf.extend(struct.pack('ii',len(train),len(columns)))
        for col in columns:buf.extend(array.array('d',col).tobytes())
        buf.extend(array.array('d',(r[3][i] for r in train)).tobytes())
    raw=subprocess.check_output([exe],input=buf)
    rows=[list(map(float,line.split())) for line in raw.splitlines()]
    def predict(hist):
        out=[]
        for i,row in enumerate(rows):
            J=allowed(i,G)
            vals=[hist[t][j] for t in range(L) for j in J]+[x for j in (J if kind=='every' else [i]) for x in features(hist[0][j],kind)]
            out.append(sum(x*y for x,y in zip(row,vals)))
        return out
    return predict,rows
def rmse(U,V):return math.sqrt(sum((a-b)**2 for a,b in zip(U,V))/len(U))
def metrics(train,model):
    predict,rows=fit(train,model)
    report=dict(parameters=sum(map(len,rows)))
    for key,batch in sets.items():
        report[key]=math.sqrt(sum(rmse(predict(r),r[3])**2 for r in batch)/len(batch))
    errors=[]
    for r in sets['kick']+sets['smooth']:
        truth=r[:3]
        estimated=truth[:]
        for _ in range(24):
            truth=[law(*truth[:2])]+truth[:2]
            estimated=[predict(estimated)]+estimated[:2]
            if max(map(abs,estimated[0]))>1e6:break
        errors.append(rmse(estimated[0],truth[0]))
    report['rollout']=math.sqrt(sum(q*q for q in errors)/len(errors))
    if model[-1]=='dense' and model[1]>=2:
        support={(i,j) for i in range(n) for j in range(n) if i!=j and abs(rows[i][j])>.006}
        expected={(i,j) for i in range(n) for j in true[i]}
        def average(v):return sum(v)/len(v)
        report.update(missed=len(expected-support),extra=len(support-expected),
            diag=average([r[i] for i,r in enumerate(rows)]),past_self=average([r[i+n] for i,r in enumerate(rows)]),
            prev_offdiag=max(abs(r[j+n]) for i,r in enumerate(rows) for j in range(n) if i!=j),
            levels=[average([rows[i][j] for i,j in expected if true[i][j]==w]) for w in [.3,.45,.8]])
        if model[2]=='every':
            report.update(third=max(abs(v) for r in rows for v in r[2*n:3*n]),
                weakest_local_peak=min(max(abs(v) for v in r[3*n+5*i:3*n+5*i+5]) for i,r in enumerate(rows)),
                strongest_remote=max(abs(v) for i,r in enumerate(rows) for j in range(n) if i!=j for v in r[3*n+5*j:3*n+5*j+5]))
        if model[2]=='log':
            report.update(nonlinear=average([r[-1] for r in rows]))
            if model[1]==3: report.update(third=max(abs(v) for r in rows for v in r[2*n:3*n]))
    return report
train=records(0,360)
sets=dict(validation=records(1000,128),kick=records(2000,35,'kick'),smooth=records(3000,32,'smooth'),strong=records(4000,48,'strong'))
report={}
for m in models:
    report[m[0]]=metrics(train,m)
    print(m[0],report[m[0]],flush=True)
def comparison(G,kind):
    largest=0
    for k in range(20):
        a,b=prepare(9000+k,kind)
        c,d=a,b
        for t in range(24):
            a,b=b,law(b,a)
            c,d=d,law(d,c,G)
            largest=max(largest,max(abs(x-y) for x,y in zip(b,d)))
    return largest
equiv={}
for name,G in [('axes',axis),('reflected',reflect),('long',long)]:
    a,b=prepare(0,'kick')
    equiv[name]=dict(stripe=comparison(G,'stripe'),kick=comparison(G,'kick'),
                     first_kick=max(abs(x-y) for x,y in zip(law(b,a),law(b,a,G))))
def hidden_gap(batch):
    return max(abs(x-y) for c,b,a,d in batch for x,y in zip(d,law(c,b,hidden=True)))
equiv['threshold']=dict(train=hidden_gap(train),validation=hidden_gap(sets['validation']),strong=hidden_gap(sets['strong']))
print(equiv,flush=True)
noise={}
for sigma in [.0001,.001,.01]:
    noisy=records(0,360,noise=sigma)
    noise[sigma]={}
    for m in [models[5],models[7]]:
        noise[sigma][m[0]]=metrics(noisy,m)
        print(sigma,m[0],noise[sigma][m[0]],flush=True)
# Post-fit reconstruction of the local support from the log-free model.
p,rows=fit(train,models[5])
adj=[[j for j in range(n) if i!=j and abs(r[j])>.006] for i,r in enumerate(rows)]
assert all(set(js)==set(true[i]) for i,js in enumerate(adj))
assert report['log2']['rollout']<1e-10 and report['hinges']['rollout']<.001
assert equiv['threshold']['train']==equiv['threshold']['validation']==0 and equiv['threshold']['strong']>.01
assert all(equiv[k]['stripe']<1e-10<equiv[k]['kick'] for k in ['axes','long','reflected'])
out=dict(seed=seed,training=360,models=report,noise=noise,equivalence=equiv,adjacency=adj,hinge_coefficients=rows)
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
