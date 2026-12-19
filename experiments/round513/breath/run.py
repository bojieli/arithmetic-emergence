from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np
def run(job):
    f,h,dt,R,T,eps=job
    y=np.frombuffer(subprocess.check_output(['./breath',f+'.bin',str(h),str(dt),'size',str(eps),str(R),str(T)]),float).reshape(-1,4,25,5)
    Z=np.fft.fft(y,axis=-1)[...,2]/5
    A,P,V,Q=Z.transpose(1,0,2)
    dot=lambda a,b:(a.conj()*b).sum(1)
    norm=dot(A,A).real
    a=dot(A,V).real/norm
    freq=dot(A,P).imag/norm
    df=(dot(V,P)+dot(A,Q)).imag/norm-2*a*freq
    name=f'{f}_{h}_{dt}_{R}_{T}_{eps}'
    np.savez_compressed(name+'.npz',a=a,d=df/freq,A=np.sqrt(norm),F=freq)
    print(name,a[0],df[0],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:list(p.map(run,[(f,1,.05,400,2400,0) for f in ['pure','mixed','weak']]))
