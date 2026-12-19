import model as m,sys,numpy as np
sys.path[:0]=['../../round1004/body','../../round1003/screen']
from local import shift_cell
from init import profile
from screen import solve
def center():
    O,i=m.primitive(990)
    _,U=profile('pure')
    U-=U.mean((1,2),keepdims=True)
    b=shift_cell(U,(np.arange(len(O))-i)*.04,0,O,.04,2,m.c)
    print('offset RMS',np.mean(b*b)**.5,flush=True)
    return O-b,i
def static(n):
    j,h=m.cases[n]
    L=28125
    T=(((L-1)//2-4.5)*h-178)/1.45
    x=solve(m.a,h,T,origin=j)
    return x*h,L//2
original=m.primitive
k=m.kernel('pure')
s=center()
def emit(name,case,prm,k):
    m.primitive=lambda n:prm
    x=m.evaluate(case,k)
    print(name,case,*x,'net',sum(x),flush=True)
    m.primitive=original
emit('centered',990,s,k)
for n in [969,990]:
    y=static(n)
    emit('screened',n,y,k)
    emit('projected',n,(y[0]-y[0].mean(1,keepdims=True),y[1]),k)
for mode,dr,R in [('full',.04,96),('full',.08,160),('charged',.08,96),('neutral',.08,96)]:
    k=m.kernel('pure',dr,mode,R)
    for n in [969,990]:emit(mode,n,original(n),k)
