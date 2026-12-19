from phasecheck import *
from math import ceil,fsum
from random import Random
from hashlib import sha256
from functools import lru_cache

@lru_cache
def stencil(h):
    m=round(.2/h)
    points=[j*h for j in range(1,m+1)]
    a,b,c=[2*fsum(x**n for x in points)for n in (2,4,6)]
    weights=[(c*x-b*x**3)/(a*c-b*b)for x in points]
    assert abs(2*sum(x*w for x,w in zip(points,weights))-1)<1e-12
    assert abs(sum(x**3*w for x,w in zip(points,weights)))<1e-12
    return weights
def filtered(h,U,D):
    limit=round(3/h)
    grid=range(-limit,limit+1)
    w=stencil(h)
    G={i:sum(b*(U[i+j]-U[i-j])for j,b in enumerate(w,1))for i in grid}
    F={i:(D[i].conjugate()*G[i]).imag for i in grid}
    candidates=[]
    for i in grid:
        if F[i]==0:z=i
        elif i==limit or F[i]*F[i+1]>0 or F[i+1]==0:continue
        else:z=i+F[i]/(F[i]-F[i+1])
        u=linear(U,z);g=linear(G,z);d=linear(D,z)
        if abs(u)<.1*max(abs(q) for i,q in U.items() if abs(i*h)<=4.25)or abs(d)<1e-14:continue
        v=-c2*(g/d).real
        if abs(v)<=.6*speed:candidates.append((abs(u),-abs(z),z*h,v))
    if not candidates:return dict(fail='no derivative root')
    a,_,x,v=max(candidates)
    return dict(x=x,v=v,amp=a,choices=len(candidates))
def estimate_time(c,d,ref,smooth):
    scale=1.
    k=c['h'];s=filtered(k,*d[294][:2]) if smooth else estimate('complex',k,*d[294][:2])
    if 'fail'in s:return dict(error='local estimator')
    z=s['x'];v=s['v'];h=H(z,gain(d[294],scale),k)
    x=[z+v*i*.1 for i in range(100)]
    if max(map(abs,x))>4:return dict(error='aperture')
    signals=[scale*linear(d[294+i][0],point/k)for i,point in enumerate(x)]
    phi=[0.]
    for a,b in zip(signals,signals[1:]):phi.append(phi[-1]+remainder(phase(a)-phase(b),tau))
    step=[b-a for a,b in zip(phi,phi[1:])]
    cal=ref['phase']
    def infer(level):
        if level<cal[0]or level+phi[-1]>cal[-1]or min(step)<=0 or max(step)>=pi:return None
        age=[]
        for q in phi:
            t=level+q
            if t<cal[0]or t>cal[-1]:return None
            j=max(1,bisect_left(cal,t));age.append((j-1+(t-cal[j-1])/(cal[j]-cal[j-1]))*.1)
        f=sqrt(1-v*v/c2)
        err=[age[j]-age[0]-j*.1*f for j in range(100)]
        ratios=[(j*.1-age[j]+age[0])/(j*.1*(1-f))for j in range(1,100)]
        return dict(start=age[0]+27.,ratio=ratios[-1],accepted=sum(.95<=q<=1.05 for q in ratios),
           min=min(ratios),max=max(ratios),rms=sqrt(fmean(a*a for a in err)),relative=max(map(abs,err))/(9.9*f),
           pass_time=.95<=ratios[-1]<=1.05 and max(map(abs,err))<.099*f)
    guesses=cross(h,ref['H'])
    blind=infer(linear(dict(enumerate(cal)),10*(guesses[0][0]-27.)))if len(guesses)==1 else None
    return dict(blind=blind,speed=v,position=z,h=h,fixed=infer(cal[24]))
class Channels(dict):
    def __init__(self,U,s,rng):
        self.U=U;self.s=s;self.rng=rng
    def __missing__(self,k):
        self[k]=self.U[k]+self.s*complex(self.rng.gauss(0,1),self.rng.gauss(0,1))
        return self[k]
def draw(d,level,rng,h):
    su,sd=[level*max(abs(x)for j,x in a.items() if abs(j*h)<=4.25)/sqrt(2)for a in d[294][:2]]
    noisy={j:(Channels(d[j][0],su,rng),None,None)for j in range(295,394)}
    noisy[294]=tuple({i:v+s*complex(rng.gauss(0,1),rng.gauss(0,1))for i,v in a.items()}for a,s in zip(d[294][:2],(su,sd)))+(None,)
    return noisy
def summary(rows,base):
    successful=[a for a in rows if a.get('blind')]
    error=sorted(abs(a['speed']-base)for a in rows if 'speed'in a)
    return dict(n=len(rows),admitted=len(successful),centers=len(error),time=sum(a['blind']['pass_time']for a in successful),
         all99=sum(a['blind']['pass_time'] and a['blind']['accepted']==99 for a in successful),
         fixed=sum(bool(a.get('fixed'))and a['fixed']['pass_time']for a in rows),
         absolute_speed=[error[ceil(q*len(error))-1]for q in (.5,.95)]if error else None)
def experiment(n,c,d,ref):
    h=c['h'];flat=evaluate(c,d,ref)
    assert flat['blind']==estimate_time(c,d,ref,False)['blind']
    correct=estimate_time(c,d,ref,True)
    gains=[sqrt(130)/(12*h),sqrt(2*sum(x*x for x in stencil(h)))]
    e=dict(gain=gains,primary=flat['blind'],smooth=correct['blind'],speed=flat['speed'],alt=correct['speed'],samples={})
    for lvl in [1e-7,1e-6,1e-5,1e-4,1e-3]:
        records=[[],[]];hist=[0]*4
        for j in range(256):
            seed=sha256(f'R209 noise {n}.{j}.{lvl}'.encode()).digest()
            z=draw(d,lvl,Random(seed),h)
            mask=0
            for k in range(2):
                result=estimate_time(c,z,ref,k)
                records[k].append(result)
                if result.get('blind') and result['blind']['accepted']==99 and result['blind']['pass_time']:mask+=1<<k
            hist[mask]+=1
        e['samples'][str(lvl)]=dict(results=[summary(a,flat['speed'])for a in records],paired_all=hist)
        print(n,lvl,[(z['time'],z['all99']) for z in e['samples'][str(lvl)]['results']],hist,flush=True)
    return e
if __name__=='__main__':
    for label in sys.argv[1:]:
        free=label=='free'
        assert free or label=='active'
        trials=jobs(4)if free else {n:c for n,c in small(4).items()if c['gamma']}
        out={};ref=None
        for n,c in trials.items():
            d=row_data(c,n,free)
            if not c['velocity']:ref=prepare(c,d);continue
            out[n]=experiment(n,c,d,ref)
        Path('noise'+label+'.json').write_text(json.dumps(out,allow_nan=False,indent=1)+'\n')
