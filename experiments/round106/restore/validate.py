"""Recover the two observations of a linear, explicitly counter-resolved CPU evolution."""
from detector import *
from array import array
from pathlib import Path
from tempfile import TemporaryDirectory
import json,subprocess
X,Y=10,25
P=X*Y
clock=(35.193,-35.16,-84.74,-84.68,-35.24,35.25,84.759,84.787)
def idx(x,y):return x%X*Y+y%Y
def hop(z,k):
    return [sum((.05 if abs(r)==1 else .2)*(z[idx(x+r,y)]+z[idx(x,y+r)]*(exp(1j*tau*x*r/5) if k else 1.))
                for r in (-5,-1,1,5)) for x in range(X) for y in range(Y)]
def measure(z,k):
    if k:
        return sum(z[idx(x,5*y)].real*exp(-1j*tau*y/5) for x in range(-5,5) for y in range(-5,5))/200
    return sum(-c*(2-abs(x))*(2-abs(y))*z[idx(x+c,y)] for x in range(-1,2) for y in range(-1,2) for c in (-1,1))/16
def moments(z,k):
    out=[]
    for t in range(26):out.append(measure(z,k));z=hop(z,k)
    return out
def validate():
    with TemporaryDirectory() as d:
        path=d+'/direct'
        subprocess.run(['c++','-O3','-std=c++17','direct.cpp','-o',path],check=True)
        raw=array('d',subprocess.check_output([path]))
    loc=0;g=[];r=[];a=[];b=[]
    for j in range(26):
        g.append(raw[loc]);r.append(complex(*raw[loc+1:loc+3]));loc+=3
        if j>=3:continue
        plane=raw[loc:loc+5*P];loc+=5*P
        a.append([sum(plane[i:i+5])/5 for i in range(0,len(plane),5)])
        b.append([.4*sum(plane[i+l]*exp(-1j*tau*l/5) for l in range(5)) for i in range(0,len(plane),5)])
    assert len(raw)==loc
    e,f,gain=weights(clock,8,False)[2]
    d,beta=weights(clock,9,False)[1]
    late=[abs(v)<.0005 for v in b[0]]
    x=[v/(d if flag else e) for v,flag in zip(b[2],late)]
    for _ in range(18):
        early=[0j if flag else v for v,flag in zip(x,late)]
        tmp=[(beta if flag else f)*v+gain*w for v,w,flag in zip(x,hop(early,1),late)]
        x=[(v-w)/(d if flag else e) for v,w,flag in zip(b[2],hop(tmp,1),late)]
    y=[v if flag else 0j for v,flag in zip(x,late)]
    x=[v-w for v,w in zip(x,y)]
    predG=series(clock,8,moments(a[0],0),True)[8:]
    p1=series(clock,8,moments(x,1),False)[8:]
    p2=series(clock,9,moments(y,1),False)[8:]
    out=dict(early_sites=late.count(False),late_sites=late.count(True),inverse=max(abs(v-w) for v,w in zip(x,b[0])),
             gradient=max(abs(v-w) for v,w in zip(g,predG)),charge=max(abs(v-w-z) for v,w,z in zip(r,p1,p2)),
             contraction=max(f/e,beta/d)+gain/e)
    assert max(out[k] for k in ('inverse','gradient','charge'))<1e-10
    return out
if __name__=='__main__':
    out=validate();print(out)
    Path('validate.json').write_text(json.dumps(out,indent=1)+'\n')
