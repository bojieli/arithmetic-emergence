from prepare import *
def predict(r,P):
    v=complex(*r['C'])*cmath.exp(1j*r['phi'])
    return 2*r['eps']**3*(v*sum(cmath.exp(-1j*r['delta']*j) for j in range(P))).real
def calculate():
    matrix=make()
    assert matrix==json.loads(Path('schedule.json').read_text())
    raw={}
    for line in Path('raw.txt').read_text().splitlines():
        i,sgn,p,q,z=line.split()
        key=int(i),int(sgn),int(p)
        assert key not in raw
        raw[key]=(float(q),float(z))
    assert len(raw)==len(matrix)*14
    ratios=[];summary=[]
    for r in matrix:
        i=r['i']
        history=[]
        Q=lambda s,p:raw[i,s,p][0]
        Z=lambda s,p:raw[i,s,p][1]
        scale=2*r['eps']**3*r['ref']*256
        assert Q(1,0)==Q(-1,0)
        for p in (1,4,16,64,128,256):
            a=Q(1,p)-Q(1,0)
            b=Q(-1,p)-Q(-1,0)
            odd=(a-b)/2
            even=(a+b)/2
            y=predict(r,p)
            history.append(dict(periods=p,plus=a,minus=b,paired=odd,even=even,predicted=y,
                        error=abs(odd-y)/scale,signal=odd/scale,relative=odd/Q(1,0),zero=max(Z(1,p),Z(-1,p))/Q(1,0)))
        last=history[-1]
        rec=dict(i=i,group=r['group'],d=r['d'],n=r['n'],N=r['N'],delta=r['delta'],eps=r['eps'],
             initial=Q(1,0),peak=max(x['error'] for x in history),
             enderror=abs((last['paired']-last['predicted'])/last['predicted']) if last['predicted'] else None,
             signs=last['plus']>0>last['minus'],endpoint=last['paired'],reference=scale,
             drift=max(max(abs(x['plus']),abs(x['minus']))/Q(1,0) for x in history),
             zero=max(x['zero'] for x in history),end_even=last['even']/scale,
             required=abs(complex(*r['C']))/(2*abs(math.sin(r['delta']/2))),history=history)
        if r['group']=='primary' and r['eps']==1e-5:ratios.append(rec['endpoint']/summary[-1]['endpoint'])
        summary.append(rec)
    return dict(rows=summary,ratios=ratios)
if __name__=='__main__':
    out=calculate()
    for r in out['rows']:
        print(r['i'],r['group'],r['d'],r['n'],r['N'],r['signs'],*[format(x or 0,'.4g') for x in (r['peak'],r['enderror'],r['drift'],r['zero'],r['end_even'],r['required'])])
    print('ratios',out['ratios'])
    Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
