import subprocess,gzip,base64
from pathlib import Path
code=Path('remote.py').read_text().split('def sample')[0]+"""
f=next(Path('.').glob('1.25_0.5_0.125_1_1_4401.raw'))
a=np.memmap(f,dtype='<f8',mode='r',shape=(38401,5,388))
x=a[:2401,0,13:].reshape(-1,3,125)
g,b,gap,ok,rank=infer(x,.5)
print(gap,ok,rank,np.count_nonzero(g!=truth),abs(b-.95/4).max())
"""
cmd='cd /dev/shm/ae1751 && echo '+base64.b64encode(gzip.compress(code.encode())).decode()+'|base64 -d|gzip -dc|OPENBLAS_NUM_THREADS=1 python3'
subprocess.run(['mier-connect','ssh','cloudml','--',cmd])
