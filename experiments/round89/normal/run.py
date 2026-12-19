from coefficient import *
import tempfile,subprocess
def init(c,e,dressed,t):
    phase=cmath.exp(-1j*c['omega']*h*t)
    for s in (1,-1):
        for x in range(5):
            i=(t%8)*5+x
            for d in range(40):
                z=cmath.exp(1j*tau*d/40)*phase
                val=s*A+e*(s if c['top'] else 1)*2*(c['p'][i]*z).real
                if dressed:val+=e*e*s*(c['b0'][i]+2*c['b2'][i]*z*z).real
                yield val
def solve_all():
    rows=[];lines=[]
    for top in (False,True):
        c=coefficient(top,tau/40)
        for corrected in (True,False):
            for e in (.25,.5,1,2,4):
                lines.append(' '.join(map(str,[len(rows),int(top),*c['cell'],*init(c,e,corrected,-1),*init(c,e,corrected,0)])))
                rows.append(dict(top=top,e=e,dressed=corrected,phase=[],omega=c['omega'],predicted=c['g'],direct=c['contributions'][-1]))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'sim'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','plane.cc','-o',exe],check=True)
        obs=subprocess.check_output([exe],input='\n'.join(lines)+'\n',text=True)
    for line in obs.splitlines():
        idx,t,r,i=line.split();row=rows[int(idx)]
        z=complex(float(r),float(i))*cmath.exp(1j*row['omega']*h*int(t))
        assert int(t)==len(row['phase'])*8
        row['phase'].append(-cmath.phase(z))
    for row in rows:
        z=row.pop('phase')
        assert len(z)==257 and max(map(abs,z))<pi/2
        y=[1.6*(j-128) for j in range(len(z))]
        slope=fsum(a*b for a,b in zip(y,z))/fsum(a*a for a in y)
        row.update(measured=slope/row['e']**2,relative=slope/(row['e']**2*row['predicted'])-1)
        print(row['top'],row['dressed'],row['e'],row['measured'],row['relative'])
    return rows
if __name__=='__main__':
    results=solve_all()
    p=[]
    for top in (False,True):
        c=coefficient(top,.16)
        p.append(dict(top=top,g=c['g'],curvature=c['curvature'],contributions=c['contributions'],
            balance=[sqrt(-2**1.5*x/c['g']) if x*c['g']<0 else None for x in c['curvature']]))
    print(p)
    Path('results.json').write_text(json.dumps(dict(test=results,reference=p),indent=1)+'\n')
