from pathlib import Path
import sys,numpy as np,subprocess
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
tag=sys.argv[1];h,dt=map(float,sys.argv[2:4]);T=int(sys.argv[4])
gate=int(sys.argv[5]) if len(sys.argv)>5 else 10000
margin=int(sys.argv[6]) if len(sys.argv)>6 else 145
idx=data('tour')[0]
L=int((T*.58+margin+140)/h)+10
_,U=profile(tag)
U=U.reshape(2,125,-1);U-=U.mean(1,keepdims=True)
r=np.arange(L)*h
d=np.clip((96-r*c)/16,0,1)
f=U[:,:,np.minimum(np.rint(r/.02).astype(int),20000)]*(d**3*(10+d*(-15+6*d)))
raw=subprocess.check_output(['./early',str(L),*map(str,[h,dt,T,gate,margin])],input=idx.astype('i').tobytes()+f.tobytes())
Z=np.frombuffer(raw,'d').reshape(T+1,2,125)
t=np.arange(T+1)
exec('def mode'+Path('../../round843/response/run.py').read_text().split('def mode')[1].split('R=np.array')[0])
R=age(Z[:,0],Z[:,1])*1e6
a,y=mode(Z[:,0]),mode(Z[:,1])
power=np.sqrt(np.sum(abs(a)**2,1))
impact=np.sqrt(np.sum(abs(y)**2,1))/power
phase=np.r_[0,np.cumsum(np.angle(np.sum(a[:-1].conj()*a[1:],1)))]
fn=f'early_{tag}_{h}_{dt}_{T}_{gate}_{margin}.npz'
np.savez_compressed(fn,R=R,power=power,impact=impact,phase=phase,A=Z[:,0],Y=Z[:,1])
print(fn,'RMS amplitude range',min(power),max(power),'worst relative impulse',max(impact))
for l in (540,720,900,1080,1800,2520,3240,3960):
 if T<l+180:break
 print(l,round(float(np.polyfit(t[l:l+181],R[l:l+181],1)[0]),5),R[l])
