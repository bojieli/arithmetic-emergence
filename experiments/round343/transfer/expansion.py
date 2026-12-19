from theory import *
from collections import defaultdict
import sys
@lru_cache(None)
def eig(k):
    th,p,U=m.eig(abs(k)*step,n,1)
    return (th,p,U) if k>=0 else (-th,p.conjugate(),[v.conjugate() for v in U])
@lru_cache(None)
def sym(k):return m.symbols(k*step,n)
@lru_cache(None)
def kernel(k,l):
    a,b,c=sym(k),sym(l),sym(k+l)
    return a[2]*b[2]*c[2]*(a[0]+b[0]+c[0])
@lru_cache(None)
def rot(d):return cmath.exp(-1j*d)
@lru_cache(None)
def projectors(k):
    t,p,U=eig(k)
    def single(j):
        x,y=0j,0j
        for t,f in enumerate(m.f(1)):
            x,y=(2+.04*(f-sym(k)[0]))*x-y+.04*(t==j),x
        return (y-p.conjugate()*x)/(p-p.conjugate())
    return [single(j)*rot(-t) for j in range(4)]
def freeprofile(k,x,y):
    out=[]
    for f in m.f(1):
        out.append(x)
        x,y=(2+.04*(f-sym(k)[0]))*x-y,x
    return out
def structure(start,P):
    tones0=[k+d for k in tones(start) for d in (0,q)]
    sign=tones0+[-k for k in tones0]
    pairs=[];back=[]
    for i,r in enumerate(sign):
        for s in sign[i:]:
            z=r+s
            if z<0:continue
            tr,_,R=eig(r);ts,_,S=eig(s);d=tr+ts
            h=[];x=y=0j
            B=kernel(r,s)/ (2 if r==s else 1)
            for j,f in enumerate(m.f(1)):
                h.append(x)
                x,y=(2+.04*(f-sym(z)[0]))*x-y+.04*B*R[j]*S[j],x
            if z:
                tz,p,V=eig(z)
                cplus=(y-p.conjugate()*x)/(p-p.conjugate())
                cminus=x-cplus
                modes=[(d,h.copy())]
                end=[]
                for c,b,prof in [(cplus,tz,V),(cminus,-tz,[v.conjugate() for v in V])]:
                    end.append(c*rot((P-1)*b)*geom(d-b,P))
                    v=c/(-2j*math.sin((d-b)/2)*rot((d+b)/2))
                    modes.append((b,[-a*v for a in prof]))
                    for j in range(4):modes[0][1][j]+=v*prof[j]
                total=sum(end)
            else:
                a,b,c,d0=m.transfer(0,n,1)
                fx=(a-1)*x+b*y;fy=c*x+(d0-1)*y
                co=(P-1)*P/2
                total=x*P+co*fx
                end=[total,y*P+co*fy]
                v,w=freeprofile(0,x,y),freeprofile(0,fx,fy)
                integral=[P*H+co*V+co*(P-2)/3*W for H,V,W in zip(h,v,w)]
            pairs.append((r,s,z,*end,B,B*rot(d*P)))
            # Also include the conjugate response at -z.
            for sign_z in ((1,-1) if z else (1,)):
                for target in tones0:
                    a=target-z*sign_z
                    if a not in sign:continue
                    ta,_,A=eig(a);dt=ta-eig(target)[0]
                    if z:
                        integral=[0j]*4
                        for phase,coef in modes:
                            g=geom(dt+sign_z*phase,P)
                            for j in range(4):integral[j]+=g*(coef[j] if sign_z>0 else coef[j].conjugate())
                    else:assert dt==0
                    value=kernel(a,z*sign_z)*sum(c0*c1*c2 for c0,c1,c2 in zip(projectors(target),A,integral))
                    back.append((target,a,r*sign_z,s*sign_z,value))
    return pairs,back
def expansion(d,row,P,arrays):
    pairs,back=arrays
    amp={k:complex(x,y) for k,x,y,*_ in row}
    amp.update({-k:a.conjugate() for k,a in amp.items()})
    lower={x[0] for x in row[::2]};upper={x[0] for x in row[1::2]}
    g=d['gamma']
    v=defaultdict(complex);vm=defaultdict(complex);w=defaultdict(complex)
    F0=defaultdict(complex);F1=defaultdict(complex)
    for r,s,z,u,m0,B,B1 in pairs:
        c=g*amp[r]*amp[s]
        v[z]+=c*u;vm[z]+=c*m0
        F0[z]+=c*B;F1[z]+=c*B1
    for z,a,r,s,b in back:w[z]+=amp[r]*amp[s]*amp[a]*b*g*g
    a,b,c,f=m.transfer(0,n,1)
    scale=initial(row)
    result=dict(mean=-b*abs(v[0]-vm[0])**2/(8*(.2/n)**2),q=0.,otherlow=0.,lower=0.,upper=0.,otherhigh=0.,potential=-(v[0].conjugate()*F1[0]).real*n*n)
    for z in set(v).union(lower).union(upper):
        if z==0:continue
        name='q' if z==q else 'otherlow' if z<=8 else 'lower' if z in lower else 'upper' if z in upper else 'otherhigh'
        u=amp.get(z,0j)
        free=u*rot(eig(z)[0]*P)
        result[name]+=Q(z)*(abs(v[z])**2+abs(vm[z])**2+2*(v[z]*free.conjugate()+w[z]*u.conjugate()).real)
        result['potential']-=2*n*n*((free.conjugate()/3+v[z].conjugate()+vm[z].conjugate())*F1[z]-u.conjugate()*F0[z]/3).real
    result['high']=sum(result[k] for k in ('upper','lower','otherhigh'))
    result['total']=sum(result[k] for k in ('mean','q','otherlow','high','potential'))
    chk=energy(pred(d,row,P))/scale
    assert abs(result['q']/scale-chk)<1e-11
    return {k:a/scale for k,a in result.items()}
def run():
    plan=json.load(open('plan.json'));out={}
    for start in [128,1920]:
        P=32768;arr=structure(start,P)
        print(start,len(arr[0]),len(arr[1]),flush=True)
        for d in plan:
            if d['start']!=start:continue
            out.setdefault(d['case'],[])
            for j,row in enumerate(d['rows']):
                val=expansion(d,row,P,arr)
                out[d['case']].append(dict(batch=d['batch'],row=j,**val))
        for k,rows in out.items():
            if next(a for a in plan if a['case']==k)['start']!=start:continue
            print(k,{name:format(st.mean(r[name] for r in rows if r['row']==0),'.6g') for name in rows[0]},flush=True)
    json.dump(out,open('signed.json','w'),indent=1,allow_nan=False)
if __name__=='__main__':run()
