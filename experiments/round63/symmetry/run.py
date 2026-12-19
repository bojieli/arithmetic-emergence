import json, tempfile, subprocess, cmath, math
from pathlib import Path
cwd=Path(__file__).resolve().parent
modes=['original','blank','flat','linear','no_ramp','A_plus_one','narrow_y','no_long_Y']
def decode(z,p,eps=1e-12):
    if abs(z)<=eps:return None
    return round(cmath.phase(z*z)*p/math.tau)*((p+1)//2)%p
def run():
    with tempfile.TemporaryDirectory() as folder:
        exe=str(Path(folder)/'cpu')
        subprocess.run(['c++','-O3','-std=c++17',str(cwd/'stencil.cpp'),'-o',exe],check=True)
        text=subprocess.check_output([exe],text=True)
    raw={}
    for line in text.splitlines():
        v=line.split()
        p,m,t,a,b=map(int,v[:5])
        raw.setdefault((p,m,t),{})[a,b]=[complex(float(x),float(y)) for x,y in zip(v[5::2],v[6::2])]
    out=[]
    for (p,m,t),rows in raw.items():
        assert len(rows)==p*p
        def count(j=0,eps=1e-12,shift=0):
            return sum(decode(z[j],p,eps)==(a*b+shift)%p for (a,b),z in rows.items())
        phase=lambda n:cmath.exp(1j*n*math.tau/p)
        magnitudes=[abs(z[0]) for z in rows.values()]
        result=dict(p=p,mode=modes[m],post_tick=t,hits=count(),nonzero_hits=sum(decode(z[0],p)==(a*b)%p and a*b%p!=0 for (a,b),z in rows.items()),
                    nonzero_total=sum(a*b%p!=0 for a,b in rows),abstain=sum(x<=1e-12 for x in magnitudes),
                    sensitivity={str(e):count(0,e) for e in (1e-10,1e-8,1e-6,1e-4)},
                    shifted_target=count(shift=1),offset=count(1),missing=count(2),pixel=count(3),
                    min_magnitude=min(magnitudes),max_magnitude=max(magnitudes),
                    error=max(abs(z[0]-phase(a*b)*rows[a,0][0].real) for (a,b),z in rows.items()),
                    signed=[rows[a,0][0].real for a in range(p)],
                    raw=[[a,b,*[[c.real,c.imag] for c in z]] for (a,b),z in rows.items()])
        if m==0 and t==1:
            q=.96
            q2=2*q-1+.04*(-1+.1*math.log(q*q))*q
            def gain(x):
                g=.02*(math.cos(math.tau*x/p)-1)
                return (2-.032+g)*(2-.032+.004*math.log(q*q)+g)-1
            result['quadratic']=[.0001*.008/q2*p/4*sum(gain(x)*math.cos(math.tau*a*x/p) for x in range(p)) for a in range(p)]
            result['leading_relative_error']=max(abs(v/u-1) for u,v in zip(result['quadratic'],result['signed']) if abs(u)>1e-16)
        if m in (0,1,7):assert result['error']<1e-10
        if t==0 and m!=6:assert max(magnitudes)<1e-12
        if t==20 and m==0:assert count()==p*p
        if t==20 and m==5:assert count(shift=1)==p*p
        out.append(result)
        if t in (1,20,60):
            print(p,modes[m],t,count(),count(1),count(2),count(3),result['abstain'],min(magnitudes),max(magnitudes),result['error'])
    return out
if __name__=='__main__':
    (cwd/'results.json').write_text(json.dumps(run(),indent=1)+'\n')
