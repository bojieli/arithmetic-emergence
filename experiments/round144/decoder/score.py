from pathlib import Path
import json,gzip,math,cmath
files=sorted(Path('.').glob('run??.gz'))
data=[json.loads(gzip.decompress(f.read_bytes())) for f in files]
delta=math.tau/5
frames=[0,19,59,109,159]
def decode(x,correction):
    y=[]
    for i in (2,5,8):
        z=complex(x[i],x[i+1]);M=x[i+2]
        y.append((3*round(cmath.phase(z*z)/delta)+correction)%5 if M>=1e-6 and abs(z)>1e-12*M else 5)
    return y[0] if len(set(y))==1 else 5
def first(v):
    return next(((34.1+.1*i,x) for i,x in enumerate(v) if i>=2 and x<5 and x==v[i-1]==v[i-2]),(None,5))
def phase(r):
    # Compare three choices of axial reference without access to a sender mode.
    z=[round(x[1]-t[1])%4800 for x,t in zip(r,data[0][1])]
    answers={}
    for k,shifts in (('raw',[0]*len(r)),('own',[round(x[1])for x in r]),('calibrated',z)):
        labels=[decode(x,p)for x,p in zip(r,shifts)]
        ans=first(labels)
        v=[x for i,x in enumerate(labels)if i>=2 and x<5 and x==labels[i-1]==labels[i-2]]
        answers[k]=dict(first=ans,n=len(v),distinct=sorted(set(v)))
    return dict(**answers,shift_min=min(z),shift_max=max(z),residue_error=max(abs(x[1]-t[1]-round(x[1]-t[1]))for x,t in zip(r,data[0][1])))
def minus(a,b):return [x-y for x,y in zip(a,b)]
def norm(a):return math.sqrt(sum(x*x for x in a))
def transverse(v,frame):
    empty=data[0][1][frame][11:]
    u=minus(v,empty)
    a0=minus(data[1][1][frame][11:],empty)
    b0=[minus(h[frame][11:],empty)for _,h in data[2:7]]
    pairs=[]
    for a in range(5):
        ca=[a0[(i-5*a)%25]for i in range(25)]
        for b in range(5):pairs.append((norm(minus(minus(u,ca),b0[b])),a,b))
    pairs.sort()
    d,a,b=pairs[0]
    return dict(time=34.1+.1*frame,a=a,b=b,product=a*b%5,gap=(pairs[1][0]-d)/norm(empty),
        best=d/norm(empty),signal=norm(u)/norm(empty))
def run():
    scores=[]
    for job,r in data:
        tag,a,b,p,m,t=job
        y=phase(r)
        x=[transverse(r[n][11:],n)for n in frames] if tag!='cal'else []
        print(tag,a,b,p,m,'first',*(y[k]['first'][1]for k in ('raw','own','calibrated')),'transverse',[(v['a'],v['b'])for v in x])
        scores.append(dict(job=job,phase=y,transverse=x))
    json.dump(scores,open('summary.json','w'),indent=1)
    for tag in ['sym','conventional','unknown']:
        w=[q for q in scores if q['job'][0]==tag]
        if not w:continue
        print(tag,len(w))
        print('residue',sum(q['phase']['shift_min']==q['phase']['shift_max']==q['job'][4]for q in w),'max error',max(q['phase']['residue_error']for q in w))
        for mode in ('raw','own','calibrated'):
            print(mode,'products',sum(q['phase'][mode]['first'][1]==q['job'][1]*q['job'][2]%5 for q in w),'abstain',sum(q['phase'][mode]['first'][1]==5 for q in w))
        for i,frame in enumerate(frames):
            tests=[(q['job'][1],q['job'][2],q['transverse'][i])for q in w]
            print(frame,'pairs',sum(a==x['a'] and b==x['b']for a,b,x in tests),'products',sum(a*b%5==x['product']for a,b,x in tests),'gap',min(x['gap']for a,b,x in tests),'signal',min(x['signal']for a,b,x in tests))
if __name__=='__main__':run()
