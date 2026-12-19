from ctrl import *
from spin import *
from contextlib import redirect_stdout
from io import StringIO
L=ablation()
P=np.column_stack([np.exp(1j*tau*x/5),np.exp(1j*tau*z/5)])
print('commuting spectrum error',max(abs(np.linalg.eigvalsh(L)-eig)))
print('commuting carriers error',max(abs((L@P-P*m2).ravel())))
import coupling
old=(coupling.M,coupling.F,coupling.proj)
coupling.M=L;coupling.F=P.T
d,G=np.linalg.eigh(L)
coupling.proj=[(ev,G[:,abs(d-ev)<1e-8]@G[:,abs(d-ev)<1e-8].T) for ev in modes]
print('commuting terms',[(j,e,z) for j,e,_,z in terms()])
assert sum(abs(z) for _,_,_,z in terms())<1e-12
coupling.M,coupling.F,coupling.proj=old
rows=[]
for k in ['gauss','ground']:
 for h in [.5,.25,.125]:
  p=propagated(k,h)
  a,b=coeff(k,h)
  rows.append(dict(kind=k,h=h,**{key:v.real for key,v in p.items()},split=sum(p.values()).real,self=a.real,opposite=b.real,ratio=(a-b).real/(2*abs(sum(p.values()).real))))
save('coefficients',rows)
rows=[]
for variant in ['native','commute']:
 for k in ['gauss','ground']:
  file=(root/f'{k}_0.5_4_3072.csv') if variant=='native' else Path(f'commute_{k}_0.5_4_3072.csv')
  z=np.genfromtxt(file,names=True,delimiter=',')
  for far in [False,True]:
   with redirect_stdout(StringIO()):t,d,y=obs(file,far)
   for mode,mass in zip('ab',m):
    s=('f' if far else '')+mode
    q=z[s+'r']-1j*z[s+'i']
    p=z['d'+s+'r']-1j*z['d'+s+'i']
    a=.5*(q+1j*p/mass);b=q-a
    u=abs(b)**2/(abs(a)**2+abs(b)**2)
    steps=-2*np.angle(q[1:]/q[:-1])
    rows.append(dict(variant=variant,kind=k,r=12 if far else .5,mode=mode,raw=u.max(),amp=min(abs(q/q[0])),minrate=min(steps),maxrate=max(steps),ordinary_smoothed=y.max(),ordinary_phase=d[-1]))
save('diagnostics',rows)
