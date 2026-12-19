import os,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[2]/'round1174/prediction')
sys.path.insert(0,'.')
from controller import *
S,ref=process(['1159-rest','1148-rest'],0,True)
v=1/5**.5
o=h*np.floor(v*t/h+.5); x=v*t
U=np.r_[0,np.cumsum(np.sqrt(1-np.diff(x[:-14])**2))]
whole={}
for r in sys.argv[1:]:
 q=np.load('../../round1166/shared/'+r+'-axial.npz')['q']
 a=sample(q,x,o)[:-14]
 z=-np.unwrap(np.angle(a));z-=z[0]
 sig=min(abs(a[2000:]))/abs(a[0])
 print(r,'signal',sig,min(np.diff(z)),max(np.diff(z)))
 if sig<=.05 or min(np.diff(z))<=0 or max(np.diff(z))>=np.pi:continue
 L=PchipInterpolator(ref[0],S,extrapolate=False)(z)
 assert np.isfinite(L).all()
 whole[r]=1e6*((L[-1]-L[2000])/(U[-1]-U[2000])-1)
 print(r,'whole',whole[r],scan(L,U,1000))
if set(whole)==set(['1185','1182','1194','1195']):
 a=whole['1194']-whole['1185'];b=whole['1182']-whole['1195']
 print('remove advection contracted, wide, interaction',a,b,a-b)
