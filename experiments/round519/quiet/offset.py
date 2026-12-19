from rest import *
from design import quiet,control
from cal import predict
for w in [.394591845,.407]:
 d=np.load(f'native_{w}_4.npz')
 x=np.stack([d['X']-1,d['P']],axis=0)[:,::4][:,:601]
 coeff=predict(w,90)[2]*.04**2/np.sqrt(1-.04**2)
 out={}
 for name,delay in [('rest',[]),('quiet',quiet),('control',control)]:
    raw=subprocess.check_output(['./offset','1','.05','1717.5',str(-coeff),'90','120','80','0','0','0',*map(str,delay)],input=x.tobytes())
    z=np.frombuffer(raw,dtype=float).reshape(-1,5)@np.exp(4j*np.pi*np.arange(5)/5)
    out[name]=z
 np.savez_compressed(f'offset{w}.npz',**out)
