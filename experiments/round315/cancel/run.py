from scale import *
import sys
def pack(x):return [x.real,x.imag]
def peak(a):return max(map(abs,a))
def evaluate(n):
    r,t,p,*_=get(n);P=r['horizon']
    design=json.loads(Path(f'schedule{n}.json').read_text())
    data={};Q={};U={};count={}
    for i in range(4):
        f=Path(f'raw{i}.txt' if n==32 else f'n{n}_{i}.txt')
        if not f.exists():continue
        count[i]=0
        for z in f.read_text().splitlines():
            v=z.split();assert int(v[0])==i
            j,l=map(int,v[1:3]);assert len(v)==(21 if l==0 else 19)
            if l==0:Q[i,j],U[i,j]=map(float,v[19:21])
            x,y,h,k=map(float,v[15:19])
            key=i,j,l;assert key not in data
            data[key]=(complex(h,k)-p.conjugate()*complex(x,y))/(p-p.conjugate())*cmath.exp(1j*t*l)
            count[i]+=1
        assert count[i]==12*len(r['periods'])
    rows=[]
    for i in count:
        for j,u in enumerate(design):
            M=[1,0,0,-1][i]
            a,b,re,im=u['mix'];w=complex(re,im)
            F=complex(*u['ref']);base=j-j%4
            def expect(steps):
                if i==1:return 0j
                S,H=unit(n,M*u['D'],steps=steps)
                return a*a*S+b*b*w.conjugate()*H
            pred=expect(4096)/F
            obs=data[i,j,P]/F
            efree=max(abs(Q[i,h]/Q[i,base]-1) for h in range(base,base+4))
            eterm=max(abs(U[i,h]-U[i,base])*n*n/Q[i,base] for h in range(base,base+4))
            floor=20*max(abs(data[1,h,t0]/F) for h in range(base,base+4) for t0 in r['periods']) if 1 in count else None
            err=abs(obs-pred)
            rows.append(dict(n=n,i=i,j=j,name=u['name'],D=u['D'],pred=pack(pred),obs=pack(obs),err=err,
                             convergence=abs(pred-expect(2048)/F),ref=pack(F),Q=Q[i,j],U=U[i,j],qdiff=efree,udiff=eterm,
                             floor=floor,obsabs=abs(obs),prior_null=abs(data[i,base+3,P]/F),passed=err<1e-3))
        a=rows[-12:];print(n,i,'error',peak(x['err'] for x in a),'floor',a[0]['floor'],'matched',max(x['qdiff'] for x in a),
                               max(x['udiff'] for x in a),'nulls',[(round(x['obsabs'],7),round(x['prior_null'],7)) for x in a[::4]])
    return rows
if __name__=='__main__':
    rows=sum([evaluate(n) for n in [32,48,60]],[])
    if '--partial' not in sys.argv:
        assert len(rows)==144
        Path('results.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
