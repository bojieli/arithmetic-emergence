"""Blind peak search over spectra of independently launched waves."""
from pathlib import Path
import math,random,json,tempfile,subprocess
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
q=.8651534144943511; h=.6295882304218697
design=[((1,3,2),(1,-1,3)),((1,3,11),(1,-1,11)),((2,12,4),(-1,5,6)),
        ((1,8,10),(-1,2,9)),((1,4,5),(-2,0,2)),((3,5,1),(-1,3,-1))]
def gap(A,J):
    def w(a,j):
        D=(h*a)**2+(q*j)**2
        return math.sqrt(D+2.3-math.sqrt(5.29+4.8*D))
    a,b,c=A;i,j,k=J
    return [w(a,i)+w(b,j)-w(a+b,i+j),w(a+b,i+j)+w(c,k)-w(a+b+c,i+j+k)]
def decode(init,spectrum,port=None):
    # No internal inputs, intended sums or detunings supplied.
    mask={x for x,y in init.items() if y>1e-8}
    order=sorted([(y,x) for x,y in spectrum.items() if x not in mask and (port is None or x[1]==port)],reverse=True)
    return order
def trial(idx,tag,N=64,rate=16,T=640):
    A,J=design[idx]
    if tag=='fixed':J=(1,-1,3)
    if tag=='shuffle':J=design[(idx+1)%len(design)][1]
    rng=random.Random(3301+idx)
    phases=[rng.random()*math.tau for _ in A]
    used=A[:2]+(0,) if tag=='missing' else A
    inp=[N,rate,q,h,.03,T]+[z for pair in zip(used,J) for z in pair]+phases
    buf=subprocess.check_output([exe],input=' '.join(map(str,inp))+'\n',text=True)
    samples=[];aux=[]
    for line in buf.splitlines():
        spec,extra=line.split('|');aux.append(list(map(float,extra.split())))
        t,*s=spec.split()
        spectrum={(int(i),int(j)):float(m) for i,j,m in zip(s[::3],s[1::3],s[2::3])}
        if int(t)==0:
            init=spectrum
            assert len([v for v in init.values() if v>1e-8])==(5 if tag=='missing' else 7)
            continue
        global_peaks=decode(init,spectrum);port_peaks=decode(init,spectrum,sum(J))
        # Optional metadata-free axial read, largest three launch lines below the pump.
        inferred=sum(pos[1] for pos in sorted(init,key=init.get,reverse=True)[1:4])
        if tag!='missing':assert inferred==sum(J)
        # Truth enters only after blind ranking.
        truth=(sum(A),sum(J))
        def score(peaks):
            return dict(top=peaks[:3],rank=next((k+1 for k,(_,x) in enumerate(peaks) if x==truth),None),
                        internal_hit=bool(peaks and peaks[0][1][0]==truth[0]))
        samples.append(dict(time=int(t),magnitude=spectrum.get(truth,0),all=score(global_peaks),port=score(port_peaks)))
    de,dq=[max(abs(row[k]/aux[0][k]-1) for row in aux) for k in [0,1]]
    assert max(de,dq)<1e-6
    print(idx,tag,N,rate,[(r['time'],r['all']['rank'],r['port']['rank']) for r in samples],samples[-1]['port']['top'][:1],flush=True)
    return dict(idx=idx,tag=tag,N=N,rate=rate,A=A,J=J,phases=phases,detuning=gap(A,J),samples=samples,
                driftE=de,driftQ=dq,edge=max(row[2] for row in aux))
if __name__=='__main__':
    jobs=[(i,'selected') for i in range(len(design))]+[(i,'fixed') for i in range(1,len(design))]
    jobs+=[(i,t) for t in ('missing','shuffle') for i in range(6)]
    jobs+=[(2,'fixed',128,16),(1,'selected',128,16),(2,'selected',128,16),(1,'selected',64,32),(2,'selected',64,32)]
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'solver'
        subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'spectral.cpp'),'-o',exe],check=True)
        with ThreadPoolExecutor(max_workers=4) as pool:
            rows=list(pool.map(lambda cfg:trial(*cfg),jobs))
    for group in ['selected','fixed','missing','shuffle']:
        sample=[z['samples'][-1] for z in rows if z['N']==64 and z['rate']==16 and
                (z['tag']==group or (group=='fixed' and z['tag']=='selected' and z['idx']==0))]
        print(group, 'global',sum(t['all']['rank']==1 for t in sample),'port',sum(t['port']['rank']==1 for t in sample),
              'above_threshold',sum(bool(t['port']['top']) and t['port']['top'][0][0]>1e-5 for t in sample))
    (root/'results.json').write_text(json.dumps(rows,indent=1)+'\n')
