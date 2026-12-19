from math import sqrt,pi,isfinite,remainder,atan2,hypot
from pathlib import Path
import json,sys
cases=json.loads(Path('cases.json').read_text())

def score(i,c):
    rows=[];bad=None;theta=None
    for line in Path(f'packet{i}.txt').read_text().splitlines():
        if line.startswith('failed '):
            bad=line
            break
        v=list(map(float,line.split()))
        assert len(v)==26 and v[0]==i and v[1]==8*len(rows)
        if not all(map(isfinite,v)) or v[16]<=0:
            bad=f'nonfinite at {v[1]}';break
        M,M2,rad,inner,first,ax,circ,core,J,Jlocal=v[16:]
        if rows and M>rows[0]['M']*1e8:
            bad=f'runaway at {v[1]}';break
        if not rows:
            origin=v[3];x=0
        else:
            x+=remainder(v[3]-prev,.2*c['n'])
        prev=v[3]
        phase=atan2(v[5],v[4])
        theta=phase if theta is None else theta+remainder(phase-theta,2*pi)
        z=dict(t=.2*v[1],x=x,M=M,rad=sqrt(rad/M),ax=sqrt(ax/M),V=M*M/M2,
               inner=inner/M,J=J,Jlocal=Jlocal,core=core/M,first=first/M,circ=circ/M,E=v[8],E16=v[11],angle=theta,sig=hypot(v[4],v[5]))
        assert -1e-6<=z['first']<=1.000001
        rows.append(z)
    if bad is not None:return dict(i=i,bad=bad,passed=False)
    assert len(rows)==c['steps']//8+1
    start=rows[0];end=rows[-1]
    for row in rows:
        for k in ['M','rad','ax','V','sig','core']:row[k+'_rel']=row[k]/start[k]
    late=rows[len(rows)//2:]
    def bound(key,op=max):return op(x[key] for x in late)
    rad=bound('rad_rel');ax=bound('ax_rel');vol=bound('V_rel')
    share=bound('inner',min);first=bound('first',min)
    low=bound('M_rel',min);high=bound('M_rel')
    predicted=c['speed']*end['t']
    track=abs(end['x'])<1 if abs(predicted)<1 else end['x']/predicted>=.5
    ok=rad<=1.25 and ax<=1.25 and vol<2 and share>.7 and low>=.5 and high<=2 and first>=.7 and track
    return dict(i=i,bad=None,limits=ok,max_rad=rad,max_ax=ax,max_vol=vol,share=share,first=first,
        low=low,high=high,track=track,predicted=predicted,final=end['x'],
        widths=[end['rad_rel'],end['ax_rel']],largest=max(end['rad_rel'],end['ax_rel']),
        expected=c['predicted'],Emin=min(x['E'] for x in rows),Emax=max(x['E'] for x in rows),rows=rows)
def compare(a,b,flip=False):
    result={}
    for k in ('x','rad_rel','ax_rel','inner'):
        sign=-1 if k=='x' and flip else 1
        result[k]=max(abs(i[k]-sign*j[k]) for i,j in zip(a,b))
    return result
if __name__=='__main__':
    out=[]
    small={z['i']:z for z in json.loads(Path('small.json').read_text())}
    for i,c in enumerate(cases):
        if len(sys.argv)>1 and not Path(f'packet{i}.txt').exists():continue
        x=score(i,c)
        if x['bad']:print(i,x['bad'])
        else:
            key=c['reference']
            weak=next(z for z in out+[x] if cases[z['i']]['width']==c['width'])
            weak_ratio=x['largest']/weak['largest']
            first=compare(x['rows'],small[abs(key)]['rows'],key<0)
            near=max(first[k] for k in ('rad_rel','ax_rel','inner'))<=.02
            if key<0:
                other=next(z for z in out if cases[z['i']]['reference']==-key)
                x['mirror']=compare(x['rows'],other['rows'],True)
            late=x['rows'][len(x['rows'])//2:]
            core=min(y['core_rel'] for y in late)
            signal=min(y['sig_rel'] for y in late)
            x.update(weak_ratio=weak_ratio,passed=x['limits'] and weak_ratio<=.8 and near,first_comparison=first,
                min_core=core,min_sig=signal,core_passed=core>=.7 and x['max_vol']<2)
            print(i,key,c['amp'],*[round(x[k],6) for k in ['final','max_rad','max_ax','max_vol','share','first','low','high','weak_ratio','min_core','min_sig']],x['passed'],x['core_passed'])
        out.append(x)
    if len(sys.argv)==1:Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
