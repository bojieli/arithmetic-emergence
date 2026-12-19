from ax import *
from pathlib import Path
def freshjob():
 for h in (2,1.5):
    for w in (.394591845,.407):
        for dt in ([.1,.05] if h==2 else [.1]):
            for v in (0,.04):yield w,v,h,dt,'long'
def launch(job):
 w,v,h,dt,method=job
 nr=round(240/h)+1;nz=2*round(260/h)+1
 z=(np.arange(nz)-nz//2)*h
 source=np.load('../../round466/native/native_%s_4.npz'%w)
 Y=CubicSpline(source['r'],np.stack([source['X']-1,source['P']],axis=1),axis=0)
 gamma=1/np.sqrt(1-v*v)
 X=np.zeros((2,nr,nz,5,5))
 for i in range(nr):
    fields=Y(np.hypot(i*h,z)).transpose(1,0,2,3)
    phase=np.exp(1j*w*gamma*v*z[:,None,None]*np.array([0,-2,1,-1,2]))
    X[:,i]=np.fft.ifft(np.fft.fft(fields,axis=-1)*phase,axis=-1).real
 raw=subprocess.check_output(['./longax',*map(str,(h,dt,nr,nz))],input=X.tobytes())
 x=np.frombuffer(raw,dtype=float).reshape(401,nz,5,5)
 W=x@np.exp(4j*np.pi*np.arange(5)/5)
 np.savez_compressed('axis_'+'_'.join(map(str,job))+'.npz',z=z,W=W)
 print(job,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(launch,freshjob()))
