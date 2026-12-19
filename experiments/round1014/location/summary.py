"""Matched site and timestep comparisons supplementing the original R1014 pair test."""
import sys, io, contextlib
import numpy as np
sys.path.insert(0,'../../round1000/time')
from evaluate import run
sys.path.insert(0,'../../round1030/moving')
import apply as a
sys.path.insert(0,'../../round1045/phase')
import remove
a.folders.update({1046:'mixed',1025:'time'})
remove.folders.update(a.folders)
np.set_printoptions(linewidth=180,suppress=True,precision=7)
master=np.load('walk.npz')
def site(n,q):
    path=f'../../round{n}/{a.folders[n]}'
    fine=n in (1014,985)
    j={1014:224500,985:65000,969:32500,1000:32500}.get(n,65000)
    L,R=(56104,66105) if fine else (28054,33055)
    U=224500 if j==32500 else j
    word=np.load(path+'/walk.npz')
    for k in ['ids','T']:np.testing.assert_array_equal(master[k],word[k])
    np.testing.assert_array_equal(master['v'][U-L:U+R],word['v'][j-L:j+R])
    with contextlib.redirect_stdout(io.StringIO()):
        odd,even=run(path,q,'.02' if fine else '.04')
    v,m=odd[0]+even[0],even[0]-odd[0]
    pred=.5e6*(np.sqrt(1-v*v)+np.sqrt(1-m*m)-2)
    old=a.beta.copy()
    try:
        f=a.score(n,q)
        a.beta[:]=0
        a.beta[:,2]=-.046
        g=a.score(n,q)
    finally:a.beta[:]=old
    np.testing.assert_allclose(f[:,3]+f[:,5],[odd[5],even[5]],atol=1.e-6)
    return np.r_[odd[0],odd[2],even[2]-pred,even[2],odd[4],even[4],odd[5],even[5],f[:,4],g[:,4]]
print('R36 velocity, odd raw overlap, even overlap residual (relative), even raw overlap, lab residual odd/even for overlap, projected cubic, R1027 and .046')
for q in 'lmp':
    values={}
    for key,n in [('Ac',969),('Af',1014),('Bf',985),('Bc',1046 if q=='m' else 990),('At',1000),('Bt',1025)]:
        if (key=='Bc' and q=='l') or (key.endswith('t') and q!='p'):continue
        values[key]=site(n,q)
        print(q,key,n,values[key])
    for x,y in [('Af','Ac'),('Bf','Bc'),('Bf','Af'),('Bc','Ac'),('Af','At'),('Bf','Bt'),('Bt','At')]:
        if x in values and y in values:print(q,x+'-'+y,values[x]-values[y])
for n in [969,1014,985,1046,990]:
    for q in ('m' if n==1046 else 'p' if n==990 else 'lmp'):remove.study(n,q)
print('Free + rigid predictions vs projected odd lab residuals, ppm')
fc={(int(w[0]),w[1]):float(w[-1]) for row in open('forecast-replay.log') if (w:=row.split())[0]!='test'}
for q,tag in zip('lmp',['weak','mixed','pure']):
    for n,off in [(969,-1.431930),(1046 if q=='m' else 990,-1.221367),(1014,.295083),(985,.468231)]:
        if n==990 and q=='l':continue
        p=fc[990 if n==1046 else n,tag]+off
        z=site(n,q)[6]
        print(n,q,'prediction observed difference',np.array([p,z,z-p]))
