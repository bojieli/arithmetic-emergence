from pathlib import Path
import base64,subprocess
code=Path('estimator.py').read_text()+Path('measure.py').read_text()+Path('analyze.py').read_text().split('import sys\n')[1].split('digest,rows=run(')[0]+'''
a=np.memmap('/dev/shm/ae1301/1.25_1_0.125_0_1_84.raw',dtype='<f8',mode='r',shape=(9601,5,388))
for i in (0,4):
 x=a[:,i,9:384].reshape(-1,3,125)
 rng=np.random.default_rng(1313)
 perm=rng.permutation(125)
 r=observe(x[:,:,perm]+rng.uniform(-1e-6,1e-6,x.shape),1,1)
 if i==0:assert r is None
 else:
  g,b,m,z,gap=r
  assert np.array_equal(g,truth[np.ix_(perm,perm)])
  print('full strength test',m,min(b),max(b),gap)
'''
cmd='cd /dev/shm/ae1301 && echo '+base64.b64encode(code.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
print(subprocess.check_output(['mier-connect','ssh','cloudml4','--',cmd]).decode())
