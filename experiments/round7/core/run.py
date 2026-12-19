"""Six-edge plateau oscillators. Python 3 standard library only."""
import math,json
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
# Exact constants. All norm bounds remain valid on the infinite lattice.
assert 6*(Q(1,12**2)+Q(1,24**2))/2 < Q('.162')**2
assert Q('17.5')/(18-Q(1,3))>Q('.990')
assert Q('17.75')/(18-Q(3,8))<Q('1.008')
assert Q('.015')**2+(Q('1.008')*Q('.162')/2)**2<Q('.084')**2
assert Q('.084')**2*Q(8,5)<Q('.107')**2
assert Q('1.008')/12+Q('.107')<Q('.192')
assert Q('.388')**2/(Q('.388')**2+Q('.192')**2)>Q('.80')
assert Q('.51')**2*Q(8,5)/5<Q('.30')**2

def run(a,b,c,p):
    L=(a,b,c,p)
    def idx(x,y,w,z):return ((x%a*b+y%b)*c+w%c)*p+z%p
    coords=list(product(range(a),range(b),range(c),range(p)))
    graph=[(idx(x+1,y,w,z),idx(x-1,y,w,z),idx(x,y+1,w,z+x),idx(x,y-1,w,z-x),idx(x,y,w+1,z),idx(x,y,w-1,z)) for x,y,w,z in coords]
    n=len(graph)
    def add(f,e):
        i,j,k,l,m,o=e
        return f[i]+f[j]+f[k]+f[l]+f[m]+f[o]
    # Mode calculation used only by the prepared launch.
    u=[0.]*n;u[0]=1
    for t in range(32):
        u=[-add(u,e)/18 for e in graph];u[0]=1
    V=18+add(u,graph[0])
    res=math.sqrt(sum(((-18+(V if i==0 else 0))*u[i]-add(u,e))**2 for i,e in enumerate(graph)))
    assert res<1e-12
    rows=[]
    for mode,B,D in [('prepared',17.625,.5),('point',17.625,.5),('point',17.5,.51),('point',17.75,.49),('blind',17.625,.5),('blind_matched_norm',17.625,.5)]:
        def force(x):
            r=abs(x)
            if r<=.30:return 0.
            if r<.36:v=.5*B*(r-.30)/.06
            elif r<=.64:v=.5*B
            elif r<.80:v=.5*B*(1+(r-.64)/.16)
            else:v=B
            return math.copysign(v,x)
        if mode=='prepared': q=[.5*B/V*v for v in u]
        else:
            q=[0.]*n
            for k in range(p if mode.startswith('blind') else 1):
                q[k]=D/(math.sqrt(p) if mode=='blind_matched_norm' else 1)
        old=q[:];init=sum(x*x for x in q)
        mnbase=mnsite=1;small=10;large=-10;off=deviation=0;avgbase=avgsite=0
        plane=[1.]*3;avgplane=[0.]*3;peak=0;uniform=0
        for t in range(2,123):
            nxt=[1.25*v-old[i]+.125*(add(q,graph[i])-force(v)) for i,v in enumerate(q)]
            old,q=q,nxt
            peak=max(peak,max(map(abs,q)))
            if mode=='prepared':
                factor=(-1 if t%3==2 else .5)*B/V
                deviation=max(deviation,max(abs(v-factor*x) for v,x in zip(q,u)))
            if mode.startswith('blind'):
                uniform=max(uniform,max(abs(v-q[i-i%p]) for i,v in enumerate(q)))
            if mode!='blind_matched_norm':
                off=max(off,max(map(abs,q[p if mode=='blind' else 1:])))
                small=min(small,q[0] if t%3!=2 else -q[0])
                large=max(large,abs(q[0]))
            mass=[v*v for v in q];tot=sum(mass);base=sum(mass[:p])/tot;site=mass[0]/tot
            mnbase=min(mnbase,base);mnsite=min(mnsite,site)
            if t>=99:
                avgbase+=base/24;avgsite+=site/24
            for j in range(3):
                inside=sum(m for m,pt in zip(mass,coords) if pt[j]==0)/tot
                plane[j]=min(plane[j],inside)
                if t>=99:avgplane[j]+=inside/24
        if mode.startswith('blind'):assert uniform<1e-10
        if mode=='blind_matched_norm':assert peak<.30
        else:assert mnbase>.80 and small>.388 and off<.192 and large<1.12
        if mode=='prepared':assert deviation<1e-11
        rows.append(dict(mode=mode,B=B,D=D if mode!='prepared' else None,initial_norm2=init,min_site=mnsite,min_base=mnbase,
            mean_last_site=avgsite,mean_last_base=avgbase,min_planes=plane,mean_last_planes=avgplane,
            max_amplitude=peak,max_off=off if mode!='blind_matched_norm' else None,mode_error=deviation if mode=='prepared' else None,
            max_z_difference=uniform if mode.startswith('blind') else None))
        print(L,mode,B,*(round(v,6) for v in (mnsite,mnbase,avgsite,avgbase,*plane,peak)))
    return dict(shape=L,V=V,residual=res,runs=rows)
results=[run(*shape) for shape in ((10,15,10,5),(9,9,9,9),(12,12,12,6))]
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
