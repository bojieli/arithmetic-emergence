from pathlib import Path
import numpy as np
src=open('model.py').read().split('if __name__')[0]
src=src.replace('round(3/h)','round(4/h)').replace('return integrate(U)','''p,nm=paths
    a=np.arange(len(signal))*h
    b=np.array(raw)
    F=CubicSpline(np.r_[-a[:0:-1],a],np.vstack([b[:0:-1,1],b[:,0]]))
    assert np.max(abs(paths))<4
    return integrate(U),integrate(.5*(F(p)-F(nm)))''').replace('signal=[]','signal=[];raw=[]').replace('signal.append','raw.append(b);signal.append')
exec(src)
for tag in ['pure','mixed','weak']:
    k=kernel(tag)
    q=tag[0] if tag!='weak' else 'l'
    for n,name in [(969,'walk'),(990,'offset')]:
        fs=[Path(f'../../round{n}/{name}/{t}_{q}200_.04_720_2.txt') for t in ['plus','minus']]
        if all(p.is_file() for p in fs):
            paths=np.array([np.loadtxt(p).reshape(721,2,3,10)[:,0,1,3] for p in fs])
            A,B=evaluate(n,k)
            print(tag,n,'nominal,measured',sum(A),sum(B),B,flush=True)
