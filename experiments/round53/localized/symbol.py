"""Exploratory Bloch-symbol analysis of the spatial operator only."""
from pathlib import Path
import math,cmath,json
B=math.tau/5
def ground(kx,ky,kw):
    ex=cmath.exp(1j*kx)
    def op(z):
        return [(6-2*math.cos(kw)-2*math.cos(ky+B*j))*z[j]-ex*z[(j+1)%5]-ex.conjugate()*z[(j-1)%5] for j in range(5)]
    x=[1.]*5
    for _ in range(260):
        z=[12*t-u for t,u in zip(x,op(x))]
        n=math.sqrt(sum(abs(q)**2 for q in z))
        x=[q/n for q in z]
    y=op(x)
    lam=sum(q.conjugate()*u for q,u in zip(x,y)).real
    residual=max(abs(u-lam*q) for u,q in zip(y,x))
    assert residual<1e-12
    return lam
lam=ground(0,0,0)
assert abs(lam-1.0335520108566278)<1e-12
rows=[]
for k in (.01,.005,.0025):
    alpha=[]
    for axis in range(3):
        q=[0.]*3;q[axis]=k
        z=(ground(*q)+ground(*[-u for u in q])-2*lam)/(2*k*k)
        alpha.append(z)
    rows.append(dict(k=k,alpha=alpha))
    assert abs(alpha[0]-alpha[1])<1e-8 and abs(alpha[2]-4*math.sin(k/2)**2/k**2)<1e-8
coeff=[(4*v-w)/3 for v,w in zip(rows[-1]['alpha'],rows[-2]['alpha'])]
assert abs(coeff[2]-1)<1e-8
summary=[]
for H in (1,.8,.5,.25,.125):
    h=H/5
    neutral=1+.25*h*h
    c2=[1+.25*h*h*u for u in coeff]
    summary.append(dict(H=H,neutral=neutral,charged=c2,anisotropy=c2[-1]-c2[0]))
obj=dict(short_graph_ground=lam,gap_term=.25*lam,finite_differences=rows,estimated_coefficient=coeff,squared_gradient_coefficients=summary)
Path('symbol.json').write_text(json.dumps(obj,indent=2)+'\n')
print(obj)
