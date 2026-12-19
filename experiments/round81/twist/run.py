"""Primary R81 score replay from raw 64-bit observations."""
from metrics import *
import cmath,json,hashlib
from launch import jobs
def decode(Z):
    return 3*round(cmath.phase(Z)*5/math.tau)%5
def expected(q,a,b):
    if min(a,b)<0:return None
    if q==0:return None if a else 0
    return a*b*pow(q,-1,5)%5
def signals(x,start):
    for t in range(2,256):
        r=start+t*61*7
        z=sum(complex(x[i],x[i+1])**2 for i in range(r,r+7*61,7))/61
        yield t,math.sqrt(abs(z)),decode(z),cmath.phase(z)
def ratio_pair(A,B,off):
    return [(A[j]-B[j])*.25 for j in range(off+2,off+256*61*7,7)]
def diagnostic(A,off,t0,t1):
    obs=[]
    for t in range(t0,t1):
        for r in range(61):
            k=off+7*(61*t+r)
            V,M,L,E,F=A[k+2:k+7]
            assert min(M,L,E)>=0
            obs.append((V*V,((V-A[k-61*7+2])/.2)**2,M,L,E,F))
    v,p,m,l,e=(math.fsum(o[i] for o in obs)/len(obs) for i in range(5))
    return dict(field=m,velocity=l,edges=e,fraction=(m+l+e)/(m+l+e+v+p),feed_rms=rms(o[5] for o in obs))
def classify(q,rows,sign,threshold):
    out={}
    for scope,test in (('read',lambda t:t==21),('late',lambda t:t>=216),('all',lambda t:True)):
        d=dict(predicted=0,hit=0,wrong=0,abstain=0,zero_expected=0,zero_false=0,control=0,false=0,
               ordinary_hits=0,active=0,angle_peak=0,weakest=1e99,strongest_control=0)
        for a,b in allpairs:
            target=expected(q,a,b)
            for t,mag,pred,phase in rows[a,b,sign]:
                if not test(t):continue
                if min(a,b)<0:
                    d['control']+=1;d['false']+=mag>threshold;d['strongest_control']=max(mag,d['strongest_control']);continue
                d['active']+=1;d['ordinary_hits']+=mag>threshold and pred==a*b%5
                if target is None:
                    d['zero_expected']+=1;d['zero_false']+=mag>threshold;continue
                d['predicted']+=1
                d['weakest']=min(mag,d['weakest'])
                if mag<=threshold:d['abstain']+=1;continue
                d['hit' if pred==target else 'wrong']+=1
                d['angle_peak']=max(d['angle_peak'],abs(math.remainder(phase-2*math.tau*target/5,math.tau)))
        out[scope]=d
    return out
def group(q,A,B):
    H={};R={};S={};trials=[];err=[]
    for p,(a,b) in enumerate(allpairs):
        off=p*256*61*7
        u=ratio_pair(A,B,off)
        R[a,b]=ratios(u,216,256);S[a,b]=ratios(u,21,22)
        E=norm([v-1 for v in R[a,b]])
        if min(a,b)>=0:err.append(E)
        trial=dict(a=a,b=b,ratios=R[a,b],scheduled_signal=S[a,b],error=E)
        for sign,x in ((1,A),(-1,B)):
            H[a,b,sign]=list(signals(x,off))
            trial[str(sign)]=dict(read=H[a,b,sign][19],late=diagnostic(x,off,216,256),early=diagnostic(x,off,21,22))
        trials.append(trial)
    score={f'{threshold:g}':{str(s):classify(q,H,s,threshold) for s in (1,-1)} for threshold in (1e-9,2e-10)}
    return R,S,dict(q=q,score=score,rms=max(z['rms'] for z in err),worst=max(z['max'] for z in err),
                    profiles_pass=sum(z['rms']<.01 and z['max']<.02 for z in err),axial=axial(R),trials=trials)
def summary(groups,L,T):
    return dict(late=compare(L),scheduled=compare(T),groups=groups)
if __name__=='__main__':
    for row in Path('protocol.sha256').read_text().splitlines():
        sha,f=row.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha
    L={};T={};groups=[]
    for q in (1,2,0,4):
        A,B=(read(f'q{q}{s:+d}.bin',36*256*61*7) for s in (1,-1))
        L[q],T[q],g=group(q,A,B);groups.append(g)
        s=g['score']['1e-09']['1']['read']
        print(q,g['rms'],g['worst'],s)
    z=summary(groups,L,T)
    for k in ('0','2'):print(k,z['late'][k])
    print('twin',z['late']['symmetry']['active'])
    Path('results.json').write_text(json.dumps(z,indent=1,allow_nan=False)+'\n')
