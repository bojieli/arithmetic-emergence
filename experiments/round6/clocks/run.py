"""Stationary clocks and variable-coefficient wave packets. Standard Python 3.9+."""
import math,json
from pathlib import Path
if not __debug__: raise ValueError("Enable assertions")
pi=math.pi
def n(x):
    return 1-.36*math.sin(pi*(x-.25))**4 if .25<x<1.25 else 1.
def b(x):
    return 1+.22*math.sin(pi*(x-.25))**4 if .25<x<1.25 else 1.
def dtau(x,mode):
    return 2/(n(x) if mode=='metric' else n(x)**.5 if mode=='split' else 1)
def simpson(x,mode,k=4096):
    h=x/k
    return h/3*sum((1 if j in (0,k) else 4 if j%2 else 2)*dtau(h*j,mode) for j in range(k+1))
stations=[j/4 for j in range(1,7)]
def pulse(x):
    if abs(x)>=.20:return 0.
    return math.cos(x*pi/.40)**8
def wave(k,mode):
    h=1/k; dt=.75*h; g=list(range(-k,5*k//2+1))
    x=[i*h for i in g]; d=len(g)
    # W = 1/c, K=c for each medium.
    courant=[dt*dt/h**2/dtau(v,mode) for v in x]
    edges=[1/dtau(v+.5*h,mode) for v in x]
    assert 2*max(courant)*max(edges)<1
    last=[pulse(v+.5*dt) for v in x];now=[pulse(v) for v in x];new=[0.]*d
    probes=[[now[k+round(a*k)]] for a in stations]
    for j in range(math.ceil(4.1/dt)):
        left=edges[0]*(now[1]-now[0])
        for i in range(1,d-1):
            right=edges[i]*(now[i+1]-now[i])
            new[i]=2*now[i]-last[i]+courant[i]*(right-left)
            left=right
        for a,trace in zip(stations,probes):trace.append(new[k+round(a*k)])
        last,now,new=now,new,last
    peaks=[]
    for a,trace in zip(stations,probes):
        i=max(range(len(trace)),key=trace.__getitem__)
        assert 0<i<len(trace)-1
        l,m,r=trace[i-1:i+2]
        peaks.append((i+.5*(l-r)/(l-2*m+r))*dt)
    return peaks
def rates(k):
    # Störmer-Verlet oscillator. Interpolate successive positive zero crossings.
    dt=.75/k
    def read(x,split):
        w=2*pi*(5 if split else 3)*n(x)*(b(x) if split==2 else 1)
        prev=math.cos(w*dt);u=1.;times=[]
        for i in range(math.ceil(4/dt)):
            v=(2-(dt*w)**2)*u-prev
            if u<=0<v:times.append((i-u/(v-u))*dt)
            prev,u=u,v
        return (len(times)-1)/(times[-1]-times[0])
    channels=[]
    for s in range(3):
        ref=read(0,s)
        channels.append([read(x,s)/ref for x in stations])
    dense=[read(j/k,0)/read(0,0) for j in range(3*k//2+1)]
    predicted=[(1/dense[0]+1/dense[i]+2*sum(1/q for q in dense[1:i]))/k for i in range(k//4,3*k//2+1,k//4)]
    return channels,predicted
def main():
    out=dict(stations=stations,N=list(map(n,stations)),other_clock=[n(x)*b(x) for x in stations])
    out['wave']={}
    for mode in ['metric','split','flat']:
        ref=[simpson(a,mode) for a in stations]
        assert max(abs(simpson(a,mode,2048)-t) for a,t in zip(stations,ref))<1e-10
        rows=[]
        for k in (100,200,400):
            peaks=wave(k,mode)
            rows.append(dict(k=k,observed=peaks,max_error=max(abs(t-p) for t,p in zip(ref,peaks))))
        assert rows[-1]['max_error']<.002 and rows[-1]['max_error']<rows[0]['max_error']/8
        out['wave'][mode]=dict(target=ref,rows=rows)
        print(mode,ref,rows[-1]['observed'],[r['max_error'] for r in rows])
    out['clocks']=[]
    for k in (100,200,400):
        measured,predicted=rates(k)
        err=[max(abs(a-b) for a,b in zip(meas,target)) for meas,target in zip(measured,(out['N'],out['N'],out['other_clock']))]
        residual={mode:max(abs(x-y) for x,y in zip(predicted,w['rows'][len(out['clocks'])]['observed'])) for mode,w in out['wave'].items()}
        out['clocks'].append(dict(k=k,observed=measured,errors=err,predicted=predicted,residual=residual))
        print(k,err,measured)
    assert max(err)<.0001
    assert residual['metric']<.002 and residual['split']>.19 and residual['flat']>.36
    Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
