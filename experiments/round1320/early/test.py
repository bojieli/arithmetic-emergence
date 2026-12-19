import numpy as np,subprocess,sys,base64
from pathlib import Path
sys.path.insert(0,'../../round1319/feedback')
from series import W,pairs,freq,launch,derivatives
def run(t,dt,i,a,b,f):
 return np.frombuffer(subprocess.check_output(['./radial',*map(str,(t,dt,i,a,b,f))]),dtype='<f8').reshape(-1,125)
def verify():
 for dt in [.03125,.015625]:
  for f in [1,.5]:
   X,V,proj=launch(3,8,1,f)
   target=proj(derivatives(X,V)[4])
   data=[]
   for a in np.arange(8)*np.pi/4:
    for b in np.arange(8)*np.pi/4:
     x=run(1,dt,3,a,b,f)
     y=run(1,-dt,3,a,b,f)
     data.append(((x-x[0])+(y-y[0]))/10)
   for i,t in [(2,.25),(1,.125)]:
    value=proj(np.array(data)[:,i])*12/t**4
    error=np.linalg.norm(value-target)/np.linalg.norm(target)
    print(dt,f,t,np.linalg.norm(value),error,flush=True)
    if i==1:
     assert error<.01
     if f==1:main=np.linalg.norm(value)
     else:
      ratio=main/np.linalg.norm(value)
      print('halving ratio',ratio,flush=True)
      assert abs(ratio-16)<.2
def power():
 code="""import numpy as np,base64
a=np.memmap('1_1_0.125_0_1_84.raw',dtype='<f8',mode='r',shape=(9601,5,388))
print(base64.b64encode(a[:961,0,5:9].tobytes()).decode())"""
 cmd='cd /dev/shm/ae1301 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | python3'
 out=subprocess.check_output(['mier-connect','ssh','cloudml4','--',cmd])
 ref=np.frombuffer(base64.b64decode(max(out.splitlines(),key=len)),dtype='<f8').reshape(961,4)
 powers={}
 for case in [0,3,5,6]:
  x=np.fromfile(f'case{case}.bin',dtype='<f8').reshape(961,2,125)
  if case==0:
   err=abs(x[:,0]@pairs[0].T/125-ref).max()
   print('R1301 disagreement',err)
   assert err<1e-8
  waves=x[:-1,1]@W.conj()/125
  win=np.hanning(len(waves))
  spec=np.fft.fft(waves*win[:,None],axis=0)
  mask=abs(abs(2*np.pi*np.fft.fftfreq(len(waves),.5))-sum(freq))<.02
  powers[case]=(abs(spec[mask])**2).sum()/(len(waves)*(win@win))
  print(case,'bins',mask.sum(),'band',powers[case],'unfiltered',(abs(waves)**2).sum(axis=1).mean())
 print('relative to 0, mean of 5 and 6',powers[3]/powers[0],2*powers[3]/(powers[5]+powers[6]))
if __name__=='__main__':
 if 'power' in sys.argv:power()
 else:verify()
