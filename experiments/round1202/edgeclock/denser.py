from score import *
import subprocess
Path('dense.cpp').write_text(Path('clock.cpp').read_text().replace('l%lround(.25/dt)','l%lround(.0625/dt)'))
subprocess.run(['clang++','-std=c++17','-O3','-mcpu=native','-ffast-math','dense.cpp','-o','dense'],check=True)
def dense(j,m,b):
 q=np.frombuffer(subprocess.check_output(['./dense',str(2.**(-j)),'1',str(m),str(b),'8']),dtype=float)[:961*12].reshape(961,12)
 assert max(abs(phase(q)[::4]-phase(load(j,1,m,b,8))))<1e-11
 return q
rows=[]
for j in [3,4]:
 for b in [0,1]:
  q,z=[dense(j,m,b) for m in [0,1]]
  for skip in [1,2,4]:
   x=phase(q)[::skip];y=phase(z)[::skip];t=q[::skip,0];tau=t/g
   d=y-CubicSpline(t,x)(tau)
   ages=PchipInterpolator(x,t)(y)
   i,k=np.where(tau[None,:]-tau[:,None]>=20)
   w=((ages[k]-ages[i])/(tau[k]-tau[i])-1)*1e6;l=np.argmax(abs(w))
   rows.append(dict(h=2.**-j,mode=b,spacing=t[1],phase=max(abs(d)),whole=1e6*(ages[-1]/tau[-1]-1),peak=w[l],i=t[i[l]],j=t[k[l]]))
save('dense',rows)
