from pathlib import Path
import subprocess,base64
code=Path('fit.py').read_text()+'''
import glob
for f in sorted(glob.glob('1.25_*_84.raw')):
 a=np.memmap(f,dtype='<f8',mode='r',shape=(9601,5,388))
 h=float(f.split('_')[1])
 for i in (0,4):
  x=a[:2401,i,9:384].reshape(-1,3,125)
  for noise in (0,1e-6,1e-5):
   print(f,i,noise,fit(x+np.random.default_rng(1314).uniform(-noise,noise,x.shape),h))
'''
cmd='cd /dev/shm/ae1301 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
print(subprocess.check_output(['mier-connect','ssh','cloudml4','--',cmd]).decode())
