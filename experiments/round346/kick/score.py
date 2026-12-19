from pathlib import Path
import math as m,itertools,bisect,json,sys
def read(path):
 a=[list(map(float,x.split()))for x in open(path+'.tsv')]
 return list(zip(*a))
def phase(p):
 return [0]+list(itertools.accumulate(m.remainder(x-y,m.tau)for x,y in zip(p,p[1:])))
def interp(p,t,z):
 j=bisect.bisect_left(p,z);j=max(1,min(len(p)-1,j))
 return t[j-1]+(t[j]-t[j-1])*(z-p[j-1])/(p[j]-p[j-1])
def summary(name,ref,coast,arrival=22,end=None):
 t,x,p,amp,Q,q,r,M,E,P,beam,Ec,Pc=[u[:2*end+1] if end else u for u in read(name)]
 refdata=[u[:2*end+1] if end else u for u in read(ref)]
 a,b=phase(p),phase(refdata[2])
 assert min(y-z for z,y in zip(b,b[1:]))>0
 v=[(y-z)*2 for z,y in zip(x,x[1:])]
 if max(map(abs,v))>=1:raise ValueError('superluminal')
 tau=[0]+list(itertools.accumulate(.5*m.sqrt(1-w*w)for w in v))
 obs=[interp(b,t,h)for h in a]
 def interval(start,end):
    i=int(2*start);j=int(2*end)
    duration=end-start;expected=tau[j]-tau[i];observed=obs[j]-obs[i]
    err=[(obs[k]-obs[i])-(tau[k]-tau[i])for k in range(i,j+1)]
    return dict(start=start,end=end,expected=expected,observed=observed,delay=duration-expected,indicated=duration-observed,
       delayRatio=(duration-observed)/(duration-expected)if duration-expected>1e-6 else None,
       maxAge=max(map(abs,err))/expected,bias=observed-expected,velocity=(x[j]-x[i])/duration,minV=min(v[i:j]),maxV=max(v[i:j]))
 return dict(name=name,ref=ref,full=interval(0,t[-1]),coast=interval(coast,t[-1]),early=interval(0,coast),
        xEnd=x[-1],startVelocity=v[0],endVelocity=v[-1],minStep=min(y-z for z,y in zip(a,a[1:])),minAmp=min(amp),maxAmp=max(amp),
        qEnd=q[-1]/Q[0],qMin=min(q)/Q[0],qTotal=Q[-1]/Q[0],rmsEnd=r[-1],rmsMin=min(r),rmsMax=max(r),
        E=E[0],P=P[0],pulseEnergy=beam[0],restEnergy=E[0]-beam[0],coreP=Pc[-1],coreE=Ec[-1],coreSpeed=Pc[-1]/Ec[-1],
        earlyEdrift=max(abs(u/E[0]-1)for u in E[:int(2*max(10,arrival-3))]),earlyPdrift=max(abs(u-P[0])/E[0]for u in P[:int(2*max(10,arrival-3))]),
        coreVsAll=abs(x[-1]-M[-1]),nPhase=a[-1]/m.tau,referenceTimeExcess=max(0.,a[-1]-b[-1]),
        trace=[dict(t=t[i],x=x[i],v=v[min(i,len(v)-1)],tau=tau[i],age=obs[i],phase=a[i],q=q[i]/Q[0],r=r[i],coreP=Pc[i],energy=E[i],radiation=beam[i])for i in range(0,len(v)+1,10)])
def show(z):
 print(z['name'],*(round(z[k],6)for k in ['qMin','qEnd','xEnd','coreSpeed','minStep']),*[tuple(round(w[k],6)if w[k]!=None else None for k in ['velocity','delay','indicated','delayRatio','maxAge'])for w in (z['full'],z['coast'])])
if __name__=='__main__':
 from main import cases
 results=[]
 for name in cases:
    if not Path(name+'.tsv').exists():continue
    ref=name[:2]+'-a0' if name.startswith('d')else ('boxrest' if name.startswith('box')else 'd4-a0')
    z=summary(name,ref,60);show(z);results.append(z)
 json.dump(results,open('results.json','w'),indent=1)
