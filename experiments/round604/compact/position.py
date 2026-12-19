"""Test the unrounded launch on public inputs. Capture the outer source one at a time on a smaller box."""
import json,numpy as np
from pathlib import Path
from scipy.interpolate import CubicSpline
def testmodule(file):
 code=Path(file).read_text()
 code=code[:code.index("payload=Path")]+code[code.index('def run(job)'):]
 code=code[:code.index(' buf=check_output')]+' return z,X'
 code=code.replace(',1100',',0').replace('in objects:', 'in objects[side:side+1]:')
 env={}
 exec(code,env)
 return env
a,b=map(testmodule,["run.py","../../round596/compact/angular.py"])
S,q=a['profiles']['b']
qs=a['profiles']['a'][1]+q/2
assert S.x[0]==0.
print('radius range and spacing',S.x[[0,1,-1]],'peak derivative at origin',abs(S(0.,1)).max())
r=S.x
half=CubicSpline(r[::2],S(r[::2]))
print('subsample error half spacing withheld knots <60',abs((S(r[1:240:2])-half(r[1:240:2]))).max())
def init(m,D,side):
 m.update(secret={'cases':[dict(left=[.3,.1],right=[.3,.1],distance=D)]},side=side)
 return m['run']((0,'case') if m is a else 0)
def placement(D):
 z,X=init(a,D,2)
 assert np.array_equal(X,init(b,D,2)[1])
 assert np.array_equal(X,init(a,D,1)[1][:,:,:,::-1])
 scale=1-qs/D
 sel=abs(z-D)<12
 x=z[sel]-D
 arr=X[:,:,0,sel].transpose(2,0,1).reshape(len(x),2,5,5)
 target=S(abs(x)*scale)*np.array([scale,scale**2])[None,:,None,None]
 assert np.array_equal(arr,target[:,:,:,[0,4,3,2,1]])
 pw=np.sum(abs(arr[:,0]@np.exp(4j*np.pi*np.arange(5)/5))**2,axis=1)
 k=np.argmax(pw)
 assert abs(x[k])<=1
 def err(n):
    i=np.argsort(abs(x))[:n]
    p=np.polynomial.Polynomial.fit(x[i],pw[i],n-1)
    root=min(p.deriv().roots(),key=abs)
    assert abs(root.imag)<1e-8 and p.deriv(2)(root.real)<0
    return root.real
 return x[k],err(3),err(6),err(8)
print('D, nearest-grid offset, 3, 6, 8-point axial peak reconstruction errors')
for D in [264,265,265.25,275,280.5,285,286]:
 print(D,*placement(D))
if Path('sealed.json').exists():
 for p in json.load(open('sealed.json'))['cases']:
    print(p['distance'],*placement(p['distance']))
