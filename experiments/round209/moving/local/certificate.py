from register import *
from fractions import Fraction as Q
def runs(ref):
    segments=[];orientation=0
    for i in range(len(ref['H'])-1):
        a,b=map(Q,ref['H'][i:i+2])
        if a==b:return []
        x,y=map(Q,ref['W'][i:i+2])
        s=1 if b>a else -1
        if s!=orientation:
            segments.append([])
            orientation=s
        segments[-1].append((min(a,b),max(a,b),x,y,a,b,i))
    return segments
def cert(segment_list,result):
    if 'start'not in result:return dict(error='no selected root')
    h=Q(result['H']);w=Q(result['W'])
    index=result['candidates'][0][1]
    groups=[i for i,run in enumerate(segment_list)if run[0][-1]<index<run[-1][-1]+1]
    if len(groups)!=1:return dict(error='end or flat')
    group=groups[0]
    run=segment_list[group]
    others=[q for i,row in enumerate(segment_list)if i!=group for q in row]
    eta=Q(1,10**10)
    def f(rec,H):
        l,r,x,y,a,b,_=rec
        return x+(y-x)*(H-a)/(b-a)
    def ok(e):
        if min(q[0]for q in run)>=h-e or max(q[1]for q in run)<=h+e:return False
        chosen=[q for q in run if q[0]<=h+e and q[1]>=h-e]
        challengers=[q for q in others if q[0]<=h+e and q[1]>=h-e]
        for a in chosen:
            for b in challengers:
                lo=max(a[0],b[0],h-e);hi=min(a[1],b[1],h+e)
                if lo>hi:continue
                vals=[]
                for t in (lo,hi):
                    A=f(a,t);B=f(b,t)
                    vals.extend([B-A,A+B-2*(w-e),A+B-2*(w+e)])
                if not (min(vals)>eta or max(vals)<-eta):return False
        return True
    value=next((10.**-k for k in range(2,8)if ok(Q(1,10**k))),None)
    return dict(run=group,total=len(segment_list),at_least=value)
def exercise(ref,record,h):
    z=diagnose(record,ref,h)
    z['certificate']=cert(runs(ref),z)
    return z
def batch(label):
    direct=label in ('active','direct')
    groups=([jobs(j)for j in range(4)]if label=='direct' else [small(4)]if label=='active' else [small(d)for d in (2,4,8)]+[jobs(4)])
    out={};refs={}
    for cases in groups:
        for n,c in cases.items():
            if not direct and c['gamma']:continue
            if direct and not Path(n+'.txt').exists():continue
            d=row_data(c,n,not direct)
            if not c['velocity']:
                refs[n]=library([d[j]for j in range(270,421)],c['h']);continue
            ref=refs[f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"]
            a=out[n]=[exercise(ref,[d[j]for j in range(start,394)],c['h']) for start in (294,304,314)]
            print(n,[z['certificate'].get('at_least')for z in a])
    return out
if __name__=='__main__':
    for k in sys.argv[1:]:
        Path('certificate'+k+'.json').write_text(json.dumps(batch(k),allow_nan=False,indent=1)+'\n')
