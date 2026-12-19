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
            for e in (1,4,10,20,25,30,35,40,45,50,55,60,65,70,75,80,90,100,120,140,160):
                lines.append(' '.join(map(str,[len(rows),int(top),*c['cell'],*init(c,e,corrected,-1),*init(c,e,corrected,0)])))
                rows.append(dict(top=top,e=e,dressed=corrected,phase=[],omega=c['omega'],predicted=c['g'],direct=c['contributions'][-1]))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'sim'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','plane.cc','-o',exe],check=True)
        obs=subprocess.check_output([exe],input='\n'.join(lines)+'\n',text=True)
    for line in obs.splitlines():
        idx,t,*vals=line.split();row=rows[int(idx)]
        if vals[0]=='failure':
            row['failure']=int(t);continue
        r,i,f,inv=vals
        z=complex(float(r),float(i))*cmath.exp(1j*row['omega']*h*int(t))
        assert int(t)==len(row['phase'])*8
        old=row['phase'][-1] if row['phase'] else 0
        row['phase'].append(old+remainder(-cmath.phase(z)-old,tau))
        row.setdefault('amplitude',[]).append(abs(z))
        row.setdefault('share',[]).append(float(f))
        row['first_inversion']=int(inv)
    for row in rows:
        if 'failure' in row:
            row.update(coherent=False,compatible=False)
            continue
        z=row.pop('phase');a=row.pop('amplitude');m=row.pop('share')
        assert len(z)==257
        def estimate(y):
            t=[1.6*(j-(len(y)-1)/2) for j in range(len(y))]
            return fsum(v*w for v,w in zip(t,y))/fsum(v*v for v in t)/row['e']**2
        g=row['predicted'];v=estimate(z);a1=estimate(z[:129]);a2=estimate(z[128:])
        step=max(abs(u-v) for u,v in zip(z,z[1:]))
        ok=min(a)>=.5*a[0] and max(a)<=2*a[0] and min(m)>.7 and step<.8*pi
        row.update(low=min(a)/a[0],high=max(a)/a[0],first=min(m),step=step,g=v,g1=a1,g2=a2,
            ratio=v/g,coherent=ok,compatible=ok and abs(v/g-1)<.1 and abs(a1-a2)/g<.1)
        print(row['top'],row['dressed'],row['e'],round(v/g,5),row['first_inversion'],round(min(m),4),round(min(a)/a[0],4),ok,row['compatible'])
    return rows
if __name__=='__main__':
    Path('results.json').write_text(json.dumps(solve_all(),indent=1,allow_nan=False)+'\n')
