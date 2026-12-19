from pathlib import Path
import numpy as np,sys,subprocess
sys.path.insert(0,'../../round791/uniform')
from init import profile,data,c
def primitive(t,scale):
    t=155+(t-155)/scale
    H=np.zeros_like(t,dtype=float);F=H.copy()
    for t0,w,h in [(190,.6,70),(357,-1,50),(542,.4,90)]:
        for te,s in [(t0,-w),(t0+120,w)]:
            u=np.clip(.5+(t-te)/h,0,1)
            F+=s*u**3*(10+u*(-15+6*u))
            H+=s*(h*u**4*(2.5+u*(-3+u))+np.maximum(t-te-h/2,0))
    assert np.max(abs(H[t>=707]),initial=0)<1e-9
    H[t>=707]=0;F[t>=707]=0
    return H*scale,F
if __name__=='__main__':
    tag=sys.argv[1]
    src=Path('../../round946/impulse/high.py').read_text().split('q=subprocess')[0].replace('T+240','T*1.16+180')
    hold=tag
    if tag=='empty':sys.argv[1]='weak'
    exec(src)
    tag=hold
    if tag=='empty':f*=0
    scale=int(sys.argv[5]);wave=np.array(primitive(r,scale));wave[:,1:]/=(2*r[1:])
    assert np.max(abs(f[:,:,r>=155]))==0 and np.max(abs(wave[:,r<155]))==0
    print('shell',tag,h,dt,L,'mass',np.max(abs(wave[0])),np.max(abs(wave[1])))
    out={}
    for amp in map(float,sys.argv[6:]):
        g=f+amp*.0031655*wave[:,None,:]
        q=subprocess.check_output(['../../round858/memory/nonlinear',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+g.tobytes())
        a=np.frombuffer(q,'d').reshape(-1,65)[:,cl]
        assert np.isfinite(a).all()
        out[str(amp)]=a if tag!='empty' else a[:,0]
    np.savez_compressed(f'states_{scale}_{tag}_{h}_{dt}.npz',**out)
