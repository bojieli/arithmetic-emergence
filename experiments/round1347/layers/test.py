import base64,subprocess,pathlib
s=pathlib.Path('estimator.py').read_text()+"""
h=1.
a=np.memmap('1.75_1_0.125_1_1_147.raw',dtype='<f8',mode='r',shape=(9601,5,388))
rng=np.random.default_rng([1340,147,3,10,12500])
perm=rng.permutation(125)
X=a[:,3,13:].reshape(-1,3,125)[:,:,perm]
for noise in [0,1e-6,1e-5]:
 y=X[:2401] if not noise else (X+rng.uniform(-noise,noise,X.shape))[:2401]
 g,B,r,ok,gap,rank=solve(y,h,1.)
 print(noise,ok,gap,rank,B.min(),B.max(),r.min(),r.max())
"""
print(subprocess.check_output(['mier-connect','ssh','cloudml2','--','cd /dev/shm/ae1340 && echo '+base64.b64encode(s.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3']).decode())
