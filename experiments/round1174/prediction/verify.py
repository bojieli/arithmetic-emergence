from controller import *
S,ref=process(['1159-rest','1148-rest'],0)
v=1/np.sqrt(5.)
o=h*np.floor(v*t/h+.5)
tags=['1174-axial','1174-heavy']
qs=[np.load('../../round1166/shared/'+n+'.npz')['q'] for n in tags]
E=np.mean([np.load('../../round1169/observer/'+n+'.npz')['e'] for n in tags],axis=0)
x,s=path(qs,o,E)
U,b=process(tags,v)
L,W=[PchipInterpolator(p,S,extrapolate=False)(q) for p,q in zip(ref,b)]
print('max speed, net speed, path age',abs(np.diff(x)).max(),x[-1]/8000,U[-1])
for i,j in [(2000,7986),(4000,7986),(6000,7986),(5526,6647)]:
 d=U[j]-U[i]
 print(i,j,'age',d,'ppm',*[(q[j]-q[i]-d)/d*1e6 for q in (L,W,U+W-L)])
