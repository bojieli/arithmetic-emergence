from cal import *
from scipy.interpolate import CubicSpline
from pathlib import Path
import subprocess
def evolve(w,h,dt,S,v,R,polarity):
 T=2*S+240
 src=np.load(f'native_{w}_4.npz');n=round((T+60)/h)
 V=CubicSpline(src['r'],np.stack([src['X']-1,src['P']],axis=1),axis=0)
 X=V((np.arange(n+1)*h).clip(max=src['r'][-1])).transpose(1,0,2,3)
 r=np.arange(n+1)*h;edge=src['r'][-1]
 mask=r>edge
 X[0,mask]=(src['X'][-1].mean()-1)*edge/r[mask,None,None]
 X[1,mask]=0.
 c=polarity*predict(w,R)[2]*v*v/np.sqrt(1-v*v)
 raw=subprocess.check_output(['./scalar',*map(str,(h,dt,S,c,R))],input=X.tobytes())
 return np.frombuffer(raw,dtype=float).reshape(-1,5)@np.exp(4j*np.pi*np.arange(5)/5)
if __name__=='__main__':
 for w in [.394591845,.407]:
    for S in [450]:
        for h,dt in [(1,.05),(.75,.025)]:
            out=Path(f'tail_scalar_{w}_{S}_{h}_{dt}.npz')
            if out.exists() and "positive_0.02_90" in np.load(out):continue
            trials=[(0,90),(.02,90),(.02/np.sqrt(2),90)]+([(.04,90),(.02,50)] if S==300 else [])
            data=dict(np.load(out)) if out.exists() else {f"{v}_{R}":evolve(w,h,dt,S,v,R,1) for v,R in trials}
            data.update({f"positive_{v}_{R}":evolve(w,h,dt,S,v,R,-1) for v,R in trials if v})
            np.savez_compressed(out,**data)
            print(out,flush=True)
