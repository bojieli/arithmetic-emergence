import numpy as np
from pathlib import Path
res={}
for name in ['main','medium','random']:
 f=Path(name+'.txt')
 if not f.exists():continue
 a=np.loadtxt(f,ndmin=2)
 assert a.shape[1]==22 and np.array_equal(a[:,0],np.arange(len(a))) and np.isfinite(a).all()
 path=Path('../../round682/charge' if name=='main' else '../../round687/charge')/f
 b=np.loadtxt(path)
 n=min(len(a),len(b));idx=np.delete(np.arange(21),8)
 assert np.allclose(a[:n,idx],b[:n,idx],atol=1.e-8,rtol=1.e-7)
 print(name,'shared',n,'T',a[-1,0])
 if len(a)!=40001:continue
 w=a[30000:]
 E,S,D,H,P,Q,J,A,U,L,neg,rr,B=np.trapezoid(w[:,9:],axis=0)/10000
 pre=(S+H-E+(w[-1,11]-w[0,11])/10000)/E
 res[name]=1e6*(pre-B/E)
 print('uncorrected ppm',1e6*pre,'correction ppm',1e6*B/E,'remaining ppm',res[name],'pass',abs(res[name])<10)
if {'main','medium'}<=res.keys():print('secondary',abs(res['medium'])<abs(res['main']))
