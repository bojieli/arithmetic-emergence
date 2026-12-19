import json,cmath,math,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
r=1+.04*(.2*math.log(84.79318771573914)-.8)
H=((1+1/r)/2)**2
base=[(0,b,q,.001) for q in (0,1) for b in range(5)]
direct=base+[(2,2,q,.001) for q in (-1,1)]+[(-1,2,1,.001),(2,-1,1,.001),(2,2,1,0.)]
tests=[(*t,n,0) for t in direct for n in (20,40,80)]
tests+=[(*t,2**j,1) for t in base+[(2,2,1,.001),(2,2,-1,.001)] for j in range(11)]
def run():
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/solve'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'solve.cpp'),'-o',exe],check=True)
        data=''.join(' '.join(map(str,[i,*t]))+'\n' for i,t in enumerate(tests))
        with (root/'raw.txt').open('w') as out:
            subprocess.run([exe],input=data,text=True,stdout=out,check=True)
if __name__=='__main__':run()
def zn(z):return [z.real,z.imag]
def score():
    lookup={}
    lines=iter((root/'raw.txt').read_text().splitlines())
    for case in tests:
        for j in range(1,17):
            k,x,y,z,w=map(float,next(lines).split())
            assert k==j
            lookup[(*case,j)]=complex(x,y),complex(z,w)
    archive=json.loads((root/'../../round121/slow/results.json').read_text())
    def rotate(a,b,q,g,n,m,j):
        if g==0 or min(a,b)<0:return 0j,0j
        phase=cmath.exp(1j*math.tau*(a*b*q%5)/5)
        return [z*phase for z in lookup[0,b,abs(q),g,n,m,j]]
    out=dict(H=H,r=r,times={})
    for j in (1,2,4,8,16):
        rows=[]
        for t in direct:
            a,b,q,g=t
            rk=[lookup[(*t,n,0,j)][0] for n in (20,40,80)]
            z=rotate(*t,80,0,j)[0]
            rows.append(dict(case=t,z=zn(rk[-1]),mod=abs(rk[-1]),coarse=abs(rk[0]-rk[1]),fine=abs(rk[1]-rk[2]),sym=abs(z-rk[-1])))
        active=[r for r in rows if min(r['case'][:2])>=0 and r['case'][3]]
        info=dict(ode=rows,min_signal=min(t['mod'] for t in active),max_fine=max(t['fine'] for t in active),
             max_null=max(r['mod'] for r in rows if r not in active),compared=[],series=[])
        for n,data in archive.items():
            n=int(n)
            err=[];internal=[];null=[];theta=[];sig=[]
            for a,b,q,g,f in data:
                row=next(y for y in f if y[0]==j)
                u=complex(row[4],row[5])
                if min(a,b)<0 or not g:null.append(abs(u));continue
                v=rotate(a,b,q,g,80,0,j)[0]
                m=rotate(a,b,q,g,n,1,j)[0]
                err.append(abs(u-v)/abs(v));internal.append(abs(u-m));theta.append(abs(cmath.phase(u/v)));sig.append(abs(u))
            info['compared'].append(dict(n=n,active=len(err),null=len(null),max_blank=max(null),min_signal=min(sig),
                direct=max(internal),max_rel=max(err),phase=max(theta)))
        for n in (2**k for k in range(11)):
            if n*j%4:continue
            raw=[];mid=[];pred=[];phase=[];signals=[]
            for t in base+[(2,2,1,.001),(2,2,-1,.001)]:
                v,der=lookup[(*t,80,0,j)]
                u,p=lookup[(*t,n,1,j)]
                scale=.1/n
                m=u-scale*p
                raw.append(abs(u-v)/abs(v));mid.append(abs(m-v)/abs(v));pred.append(abs((u-v)-scale/H*der)/abs(v))
                phase.append(abs(cmath.phase(u/v)))
                signals.append(dict(case=t,z=zn(u),ode=zn(v),mean=zn(m),raw=raw[-1],mid=mid[-1],corrected=pred[-1]))
            info['series'].append(dict(n=n,raw=max(raw),mid=max(mid),corrected=max(pred),phase=max(phase),signals=signals))
        out['times'][j]=info
        print(j,info['min_signal'],info['max_fine'],info['max_null'],info['compared'][-1])
        if j==4:
            for r0 in info['series']:print(r0['n'],r0['raw'],r0['mid'],r0['corrected'],r0['phase'])
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':score()
