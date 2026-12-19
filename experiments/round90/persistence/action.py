from pathlib import Path
from math import exp,fsum
import json,sys
cases=json.loads(Path('cases.json').read_text())
def action(c):
    m,n,s=c['m'],c['n'],c['width']
    cell=c['cell']
    f=lambda j,k:.2*(j if j<=k/2 else j-k)
    def r(z):return exp(-.5*z*z/(s*s))
    transverse=[0.,0.]
    for i in range(m):
        x=f(i,m)
        for j in range(m):
            y=f(j,m)
            a=(r(x)*r(y)*cell[i%5])**2
            transverse[0]+=a
            if x*x+y*y<=4*s*s+1.e-10:transverse[1]+=a
    z=[f(j,n) for j in range(n)]
    longitudinal=[fsum(r(v)*r(v+.2*c['speed']) for v in z if not restrict or abs(v)<=2*s+1.e-10) for restrict in (0,1)]
    return [.008*c['amp']**2*c['previous'][1]/.2*x*y for x,y in zip(transverse,longitudinal)]
def check():
    out=[]
    for i,c in enumerate(cases):
        p=Path(f'packet{i}.txt')
        if len(sys.argv)>1 and not p.exists():continue
        data=[list(map(float,s.split())) for s in p.read_text().splitlines() if not s.startswith('failed')]
        a,b=action(c);error=max(abs(data[0][24]/a-1),abs(data[0][25]/b-1))
        assert error<1e-10
        late=data[len(data)//2:]
        z=dict(i=i,ref=c['reference'],start=a,local=b,error=error,
             drift=max(abs(row[24]/a-1) for row in data),
             minlocal=min(row[25]/row[24] for row in late),maxlocal=max(row[25]/row[24] for row in late))
        print(i,'%.4g'%error,'%.6g'%z['drift'],'%.6g'%z['minlocal'])
        out.append(z)
    if len(sys.argv)==1:Path('action.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':check()
