import sys,io,subprocess,runpy
import numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'../../round1249/exact')
import exact
wave=runpy.run_path('../blind/wave.py')
field=wave['field']
h,T,c=.25,3072,np.sqrt(.95)
r=np.arange(1,int(np.ceil((c*T+100)/h))+1)*h
sol=exact.equilibrium(X=44,scale=1.)
w=exact.freq(sol)
a,b,u=exact.evaluate(sol,r)
def run(key):
 buf=io.BytesIO()
 np.savetxt(buf,[w])
 np.savetxt(buf,np.c_[1-u,a,b,.5*c*field(r/c,key,True),.5*c*field(r/c,key)])
 output=subprocess.check_output(['./cut',str(h),'4',str(T)],input=buf.getvalue())
 q=np.loadtxt(output.splitlines())
 t=q[:,0]
 e=.02*(q[:,[3,7]]-field(t,key,True)[:,None])
 assert np.all(t==np.arange(6145)*.5) and e.shape==(6145,2)
 assert np.isfinite(e).all() and np.max(abs(q[:,[5,9]]*.02))<1e-8
 np.savez_compressed(key+'.npz',t=t,e=e)
 print(key,'charge',np.max(abs(q[:,[5,9]]*.02)),'RMS',np.sqrt(np.mean(e[t>=1200]**2,axis=0)),flush=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(run,wave['cases']))
