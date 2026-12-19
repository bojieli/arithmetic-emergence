from score import *
from tempfile import NamedTemporaryFile
from io import BytesIO
def repeat(k,w,l,h,path):
 tp,a=cases[l]
 arr=np.loadtxt(BytesIO(subprocess.check_output(['./common',*map(str,(k,w,tp,h,4,a,128,96,path))])))
 original=np.loadtxt(filename(k,w,l,h,4))
 np.testing.assert_array_equal(arr[:,6],original[:,6])
 np.testing.assert_array_equal(arr[:,-8:],original[:,6:])
 return arr[:,7],arr[:,8:-8:2]+1j*arr[:,9:-8:2]
def execute(w,l,h):
 refs=[np.loadtxt(filename(k,w,l,h,4)) for k in (1,2)]
 x1,x2=[r[:,6] for r in refs];mid=.5*(x1+x2)
 with NamedTemporaryFile() as tmp:
  np.savetxt(tmp.name,mid)
  (a1,q1),(a2,q2)=[repeat(k,w,l,h,tmp.name) for k in (1,2)]
 output={}
 origin=np.rint(mid/h);m=len(mid)
 for method,x in [('mid',mid),('light',x1),('heavy',x2),('local',.5*(a1+a2))]:
  y=x/h-origin+int(5/h)
  idx=np.floor(y).astype(int)-3
  assert min(idx)>=0 and max(idx)+7<q1.shape[1]
  z=np.zeros((m,2),complex)
  for r in range(8):
   ratio=np.prod([(y-idx-j)/(r-j) for j in range(8) if r!=j],axis=0)
   for b,q in enumerate((q1,q2)):z[:,b]+=ratio*q[np.arange(m),idx+r]
  output[method]=np.column_stack([x,z.real,z.imag])
 name=f'data/common{w}_{l}_{h}.npz'
 np.savez_compressed(name,**output)
 print(name,flush=True)
def score(w,l,h,method):
 data=np.load(f'data/common{w}_{l}_{h}.npz')[method][:833]
 x=data[:,0];v=np.diff(x)*4/c
 assert max(abs(v))<1
 T=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
 t=np.arange(833)/4
 A=[];amp=[];steps=[]
 for j in (1,2):
  r=np.loadtxt(filename(j,w,'rest',h,4))
  p=-np.unwrap(np.angle(r[:,7]+1j*r[:,8]))
  z=data[:,j]+1j*data[:,j+2]
  q=-np.unwrap(np.angle(z))
  y=PchipInterpolator(p-p[0],r[:,0],extrapolate=False)(q-q[0])
  assert np.isfinite(y).all()
  A.append(y)
  amp.append(min(abs(z))/abs(z[0]));steps+=list(np.diff(q))
 i,b=np.where((T[None,:]-T[:,None]>=32)&(t[:,None]>=128))
 def D(z):return z[b]-z[i]
 e1,e2=[1e6*(D(y)/D(T)-1) for y in A]
 gap=e2-e1
 ix=np.argmax(abs(gap))
 return dict(w=w,name=l,h=h,method=method,speed=np.polyfit(t[512:],x[512:],1)[0]/c,maxspeed=max(abs(v)),amp=min(amp),minstep=min(steps),maxstep=max(steps),n=len(i),peak1=top(e1),peak2=top(e2),gap=top(gap),start=t[i[ix]],end=t[b[ix]],bad=sum((abs(gap)>500)|(abs(e1)>500)|(abs(e2)>500)),driveAgeDiff=A[1][512]-A[0][512])
if __name__=='__main__':
 import sys
 allrows=[]
 for h in [.125,.0625]:
  for w in [12,24]:
   for l in ['rest','full','square']:
    if 'full' in sys.argv:execute(w,l,h)
    for method in ('mid','light','heavy','local'):
     row=score(w,l,h,method)
     print(' '.join(f'{v:.7g}' if isinstance(v,float) else str(v) for v in row.values()),flush=True)
     allrows.append(row)
 save('common',allrows)
