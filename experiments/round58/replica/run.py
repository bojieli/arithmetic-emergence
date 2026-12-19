from pathlib import Path
from math import atan2,tau,remainder,cos
from cmath import exp
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
from subprocess import check_output,run
import json,hashlib
home=Path(__file__).resolve().parent
def worker(arg):
    return check_output([exe,*map(str,arg)],text=True)
def main():
    tasks=[(m,a) for m in range(4) for a in range(5)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        lines=list(pool.map(worker,tasks))
    d={}
    for text in lines:
        for line in text.splitlines():
            m,t,a,b,*data=map(float,line.split())
            d[int(m),int(t),int(a),int(b)]=data
    return d
def decode(z,fold=True,thr=1.e-12):
    if abs(z)<=thr:return None
    if fold:z=z*z
    return round(5*atan2(z.imag,z.real)/tau)*(3 if fold else 1)%5
def analyze(samples):
    path=home.parents[1]/'round57/slab/samples.txt'
    arch={}
    for l in path.read_text().splitlines():
        n,m,t,a,b,*data=map(float,l.split())
        if n==500:arch[int(m),int(t),int(a),int(b)]=data
    out=[];detail=[]
    for m in range(4):
        for t in (1,180,240,300,480,540,600):
            rows=[]
            for a in range(5):
                for b in range(5):
                    u=samples[m,t,a,b];c,x,P,off=u[:4]
                    energies=u[4::3];sig=[complex(r,i) for r,i in zip(u[5::3],u[6::3])]
                    z=sig[0]
                    ref=samples[m,t,a,0]
                    phase=exp(1j*tau*a*b/5)
                    target=a*b%5
                    valid=abs(z)>1e-12
                    blank=samples[1,t,a,b][4]
                    row=dict(a=a,b=b,N=N,mode=m,t=t,center=c,now=x,power=P,odd=off,
                           local=energies,sums=[[r.real,r.imag] for r in sig],coefficient=(z/phase).real,
                           decoded=[decode(r) for r in sig],fold_hits=[int(decode(r)==target) for r in sig],
                           plain_hit=int(decode(z,False)==target),shift_hit=int(decode(z*exp(-1j*tau/5))==target),
                           ymean_hit=int(decode(z if not b else 0.)==target),phase_error=abs(z-phase*complex(ref[5],ref[6])),
                           physical=valid and decode(z)==target and energies[0]>.5*P and energies[0]>max(blank,2*energies[1],2*energies[2]),
                           share=energies[0]/P if P else 0,minimum_margin=abs(z))
                    if m<3:
                        C,X,R,I,T,M,F,H=arch[m,t,a,b]
                        row.update(center_error=max(abs(C-c),abs(remainder(X-x,100))),sum_error=abs(z-complex(R,I)),
                                   power_error=max(abs(y-y0) for y,y0 in zip([P,*energies],[T,M,F,H])),
                                   flip=int(decode(z)!=decode(complex(R,I))),
                                   physical_flip=int(row['physical']!=(decode(complex(R,I))==target and M>.5*T and M>max(arch[1,t,a,b][5],2*F,2*H))))
                    if m==3: row['physical']=None
                    rows.append(row)
            detail+=rows
            valid=[r for r in rows if r['minimum_margin']>1e-12]
            summary=dict(mode=m,t=t,hits=[sum(r['fold_hits'][j] for r in rows) for j in range(3)],
                        normal=sum(r['plain_hit'] for r in rows),shift=sum(r['shift_hit'] for r in rows),ymean=sum(r['ymean_hit'] for r in rows),
                        physical=sum(r['physical'] for r in rows) if m<3 else None,nonzero=sum(r['physical'] and r['a']*r['b']!=0 for r in rows) if m<3 else None,
                        negative=sum(r['coefficient']<0 for r in valid),phase_error=max(r['phase_error'] for r in rows),
                        signs=[1 if r['coefficient']>1.e-12 else -1 if r['coefficient']< -1.e-12 else 0 for r in rows if r['b']==0],
                        min_magnitude=min(r['minimum_margin'] for r in valid),weak=sum(r['minimum_margin']<.01 for r in rows),
                        shares=[min(r['share'] for r in valid),max(r['share'] for r in valid)])
            if m<3:
                for k in ('sum_error','power_error','center_error'):summary[k]=max(r[k] for r in rows)
                for k in ('flip','physical_flip'):summary[k]=sum(r[k] for r in rows)
            out.append(summary)
            print(m,t,summary['hits'],summary['normal'],summary['physical'],summary.get('sum_error'),summary.get('power_error'),summary.get('physical_flip'))
    return dict(sha=hashlib.sha256(path.read_bytes()).hexdigest(),summary=out,details=detail)
if __name__=='__main__':
    N=500
    with TemporaryDirectory() as folder:
        exe=str(Path(folder)/'test')
        run(['c++','-std=c++17','-O3',str(home/'replica.cpp'),'-o',exe],check=True)
        samples=main()
    assert len(samples)==700
    result=analyze(samples)
    for row in result['summary']:
        assert not row.get('flip') and not row.get('physical_flip')
        assert row.get('power_error',0)<1e-9 and row.get('sum_error',0)<1e-9
        if row['mode']!=2: assert row['phase_error']<1e-11
    (home/'results.json').write_text(json.dumps(result,indent=1)+'\n')
