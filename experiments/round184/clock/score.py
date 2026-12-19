from score_helpers import *
def test(name):
    prediction=json.load(open(name+'.json'))
    ref=prediction['rest']
    assert min(b-a for a,b in zip(ref,ref[1:]))>0
    rows=[]
    for key,record in prediction['data'].items():
        wave=float(key);x,a,b=raw(name,wave)
        assert len(a)==301
        T=age(a[-1],ref);observed=30-T;ideal=tau(x)
        z=dict(shape=name,k=wave,archived=wave in [.05,.1,.15,.2],phaseLag=ref[300]-a[-1],delay=observed,elapsed=T,idealDelay=30-ideal,
          nullError=abs(ideal-T)/abs(observed),methods={})
        for method,ang in record['phi'].items():
            pos=record['x'][method]
            value=age(ang[-1],ref)
            delayError=abs(T-value) if value!=None else None
            z['methods'][method]=dict(delay=30-value if value!=None else None,delayError=delayError/abs(observed)if delayError!=None else None,
              elapsedError=delayError/T if value!=None else None,maxPhase=diff(ang,a),endPhase=ang[-1]-a[-1],maxPosition=diff(pos,x),
              spectralPhaseError=diff(ang,b)if not z['archived'] else None,idealAge=tau(pos))
        print(name,key,round(observed,7),round(z['nullError'],4),*[round(u['delayError'],6) if u['delayError']!=None else 'invalid' for u in z['methods'].values()])
        rows.append(z)
    return rows
out=test('focal')+test('broad')
for name in ('focal','broad'):
 for method in ('exact','continuous','2','4','6','8'):
    for limit in (.15,.2,.275):
        a=[z['methods'][method]for z in out if z['shape']==name and 0<z['k']<=limit]
        print(name,method,limit,*[max(w[k]if w[k]!=None else 999 for w in a)for k in ('delayError','elapsedError','maxPhase','maxPosition')])
json.dump(out,open('results.json','w'),indent=1)
